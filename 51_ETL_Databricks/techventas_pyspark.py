# Databricks notebook source
# MAGIC %md
# MAGIC # TechVentas S.L. · Pipeline ETL Medallion en PySpark
# MAGIC Traducción a Python de los notebooks Scala (Fases 4 a 8).
# MAGIC Se puede importar en Databricks (Workspace → Import) o copiar celda a celda
# MAGIC en notebooks separados: `generar_datos`, `etl_bronze`, `etl_silver`, `etl_gold`, `delta_avanzado`.
# MAGIC Cada bloque `# COMMAND ----------` es una celda.

# COMMAND ----------

# MAGIC %md
# MAGIC ## FASE 4 · Generación de datos sintéticos (`generar_datos`)

# COMMAND ----------

# Celda 1 — Verificar entorno
import sys
print(f"Spark version:  {spark.version}")
print(f"Python version: {sys.version.split()[0]}")
print("Delta Lake:     disponible de forma nativa en Runtime 16.4 LTS")

# COMMAND ----------

# Celda 2 — Definir rutas base
catalog = spark.sql("SELECT current_catalog()").first()[0]
print(f"Catálogo de trabajo: {catalog}")
assert catalog not in ("hive_metastore", "spark_catalog"), \
    "Tu workspace no tiene Unity Catalog activado. Avisa al profesor antes de continuar."

schema = "default"
volumen = "techventas"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.{volumen}")

ruta_base = f"/Volumes/{catalog}/{schema}/{volumen}"

for carpeta in ["raw/ventas", "raw/clientes", "raw/productos", "bronze", "silver", "gold"]:
    dbutils.fs.mkdirs(f"{ruta_base}/{carpeta}")

print(f"ruta_base = {ruta_base}")
display(dbutils.fs.ls(ruta_base))

# COMMAND ----------

# Celda 3 — Generar CLIENTES
import random

rnd = random.Random(42)  # semilla fija → resultados reproducibles

nombres_lista = [
    "Ana García", "Carlos López", "María Martínez", "José Rodríguez",
    "Laura Sánchez", "Miguel González", "Carmen Pérez", "Antonio Fernández",
    "Isabel Jiménez", "Francisco Álvarez", "Elena Díaz", "Manuel Moreno",
    "Pilar Ruiz", "David Herrera", "Rosa Romero", "Javier Navarro",
    "Lucia Torres", "Pablo Domínguez", "Marta Vázquez", "Sergio Ramos",
]
ciudades_lista = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao",
                  "Zaragoza", "Málaga", "Murcia", "Alicante", "Valladolid"]
segmentos_lista = ["Premium", "Estándar", "Básico"]

clientes = []
for cid in range(1, 101):
    mes = rnd.randint(1, 12)
    dia = rnd.randint(1, 28)
    clientes.append((
        cid,
        rnd.choice(nombres_lista),
        rnd.choice(ciudades_lista),
        rnd.choice(segmentos_lista),
        20 + rnd.randint(0, 49),
        f"2023-{mes:02d}-{dia:02d}",
        rnd.random() > 0.1,
    ))

df_clientes = spark.createDataFrame(
    clientes,
    ["cliente_id", "nombre", "ciudad", "segmento", "edad", "fecha_registro", "activo"],
)
(df_clientes.coalesce(1).write.mode("overwrite")
    .option("header", "true").csv(f"{ruta_base}/raw/clientes"))

print(f"✅ {len(clientes)} clientes generados")
display(df_clientes)

# COMMAND ----------

# Celda 4 — Definir Producto (equivalente a la case class de Scala)
from dataclasses import dataclass, asdict

@dataclass
class Producto:
    producto_id: int
    nombre: str
    categoria: str
    precio_base: float
    stock: int
    proveedor: str

# COMMAND ----------

# Celda 5 — Generar PRODUCTOS
catalogo = {
    "Electrónica": [
        ("Smartphone Samsung Galaxy A54", 349.99),
        ("Auriculares Sony WH-1000XM5", 279.99),
        ("Tablet iPad Air", 699.99),
        ("Smartwatch Garmin Venu 2", 299.99),
        ("Portátil Lenovo IdeaPad", 549.99),
    ],
    "Hogar": [
        ("Robot aspirador iRobot Roomba", 299.99),
        ("Cafetera DeLonghi Magnifica", 449.99),
        ("Freidora de Aire Philips", 89.99),
        ("Purificador de Aire Dyson", 499.99),
        ("Robot de Cocina Thermomix TM6", 1299.99),
    ],
    "Deportes": [
        ("Bicicleta Estática Domyos", 299.99),
        ("Mancuernas Ajustables 20kg", 79.99),
        ("Esterilla de Yoga Premium", 39.99),
        ("Zapatillas Running Nike", 119.99),
        ("Casco Ciclismo Scott Supra", 89.99),
    ],
    "Moda": [
        ("Chaqueta The North Face", 179.99),
        ("Mochila Samsonite Guardit", 89.99),
        ("Gafas Ray-Ban Aviator", 149.99),
        ("Reloj Casio G-Shock", 109.99),
        ("Bolso Loewe Puzzle Mini", 1450.00),
    ],
}

productos = []
id_prod = 1
for cat in sorted(catalogo.keys()):
    for nombre, precio in catalogo[cat]:
        productos.append(Producto(
            id_prod, nombre, cat, precio,
            10 + rnd.randint(0, 489), f"Proveedor_{rnd.randint(1, 10)}",
        ))
        id_prod += 1

df_productos = spark.createDataFrame([asdict(p) for p in productos]).select(
    "producto_id", "nombre", "categoria", "precio_base", "stock", "proveedor"
)
(df_productos.coalesce(1).write.mode("overwrite")
    .option("header", "true").csv(f"{ruta_base}/raw/productos"))

print(f"✅ {len(productos)} productos generados")
display(df_productos)

# COMMAND ----------

# Celda 6 — Esquema de VentaRaw (todo String para admitir datos sucios)
from pyspark.sql.types import StructType, StructField, StringType

esquema_venta_raw = StructType([
    StructField(c, StringType(), True) for c in
    ["venta_id", "fecha", "cliente_id", "producto_id", "cantidad",
     "precio_unitario", "descuento", "canal", "estado"]
])

# COMMAND ----------

# Celda 7 — Generar VENTAS con datos sucios
# ~5% fechas dd/MM/yyyy · ~3% cliente_id "NULL" · ~2% cantidades negativas
# ~2% precios negativos · ~2% IDs de venta duplicados
canales = ["Web", "App Móvil", "Tienda Física", "Teléfono"]
estados = ["Completado", "Completado", "Completado", "Devuelto", "Pendiente"]

ventas = []
for i in range(1, 2001):
    mes = rnd.randint(1, 12)
    dia = rnd.randint(1, 28)
    if rnd.random() < 0.05:
        fecha = f"{dia:02d}/{mes:02d}/2024"      # ← error de formato
    else:
        fecha = f"2024-{mes:02d}-{dia:02d}"

    cliente_id = "NULL" if rnd.random() < 0.03 else str(rnd.randint(1, 100))
    cantidad = "-1" if rnd.random() < 0.02 else str(rnd.randint(1, 5))
    precio = "-99.99" if rnd.random() < 0.02 else f"{10.0 + rnd.random() * 1290.0:.2f}"
    venta_id = f"V{i-1}" if rnd.random() < 0.02 else f"V{i}"   # ← duplicado

    ventas.append((
        venta_id, fecha, cliente_id, str(rnd.randint(1, 20)),
        cantidad, precio, f"{rnd.randint(0, 30):.2f}",
        rnd.choice(canales), rnd.choice(estados),
    ))

df_ventas = spark.createDataFrame(ventas, esquema_venta_raw)
(df_ventas.coalesce(1).write.mode("overwrite")
    .option("header", "true").csv(f"{ruta_base}/raw/ventas"))

print(f"✅ {len(ventas)} ventas generadas (con ~10% datos sucios)")
print("\n📊 Distribución de estados:")
df_ventas.groupBy("estado").count().orderBy("estado").show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## FASE 5 · Capa BRONZE (`etl_bronze`)

# COMMAND ----------

# Celda 1
from datetime import datetime
from pyspark.sql import functions as F

catalog = spark.sql("SELECT current_catalog()").first()[0]
ruta_base = f"/Volumes/{catalog}/default/techventas"
print(f"=== BRONZE: {datetime.now()} ===")
print(f"ruta_base = {ruta_base}")

# COMMAND ----------

# Celda 2 — Ingestar VENTAS (todo String, solo metadatos de auditoría)
df_ventas_bronze = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "false")
    .csv(f"{ruta_base}/raw/ventas")
    .withColumn("_ingesta_ts", F.current_timestamp())
    .withColumn("_ingesta_fecha", F.current_date())
    .withColumn("_fuente", F.lit("erp_ventas_v2"))
    .withColumn("_pipeline", F.lit("batch_diario"))
)

(df_ventas_bronze.write.format("delta").mode("overwrite")
    .save(f"{ruta_base}/bronze/ventas"))

print(f"✅ Bronze/ventas: {df_ventas_bronze.count()} registros")
df_ventas_bronze.printSchema()

# COMMAND ----------

# Celda 3 — Ingestar CLIENTES y PRODUCTOS
(spark.read.option("header", "true").option("inferSchema", "false")
    .csv(f"{ruta_base}/raw/clientes")
    .withColumn("_ingesta_ts", F.current_timestamp())
    .withColumn("_fuente", F.lit("crm_sistema"))
    .write.format("delta").mode("overwrite").save(f"{ruta_base}/bronze/clientes"))
print("✅ Bronze/clientes guardado")

(spark.read.option("header", "true").option("inferSchema", "false")
    .csv(f"{ruta_base}/raw/productos")
    .withColumn("_ingesta_ts", F.current_timestamp())
    .withColumn("_fuente", F.lit("erp_sistema"))
    .write.format("delta").mode("overwrite").save(f"{ruta_base}/bronze/productos"))
print("✅ Bronze/productos guardado")

# COMMAND ----------

# Celda 4 — Registrar en Unity Catalog como tablas managed
bronze_schema = "bronze"
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{bronze_schema}")

for tabla in ["ventas", "clientes", "productos"]:
    (spark.read.format("delta").load(f"{ruta_base}/bronze/{tabla}")
        .write.format("delta").mode("overwrite")
        .saveAsTable(f"{catalog}.{bronze_schema}.{tabla}"))

print("Tablas Bronze registradas en Unity Catalog:")
spark.sql(f"SHOW TABLES IN {catalog}.{bronze_schema}").show()

spark.sql(f"""
  SELECT estado, COUNT(*) AS total
  FROM {catalog}.{bronze_schema}.ventas
  GROUP BY estado ORDER BY total DESC
""").show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## FASE 6 · Capa SILVER (`etl_silver`)

# COMMAND ----------

# Celda 1
from pyspark.sql import functions as F
from pyspark.sql.types import IntegerType, DoubleType, BooleanType

catalog = spark.sql("SELECT current_catalog()").first()[0]
ruta_base = f"/Volumes/{catalog}/default/techventas"
print("=== SILVER: Limpieza y estandarización ===")

# COMMAND ----------

# Celda 2 — Leer Bronze
bronze_schema = "bronze"
df_ventas_bronze = spark.table(f"{catalog}.{bronze_schema}.ventas")
df_clientes_bronze = spark.table(f"{catalog}.{bronze_schema}.clientes")
df_productos_bronze = spark.table(f"{catalog}.{bronze_schema}.productos")

print(f"Bronze Ventas: {df_ventas_bronze.count()}")
print(f"Bronze Clientes: {df_clientes_bronze.count()}")
print(f"Bronze Productos: {df_productos_bronze.count()}")

# COMMAND ----------

# Celda 3 — Silver CLIENTES
df_clientes_silver = (
    df_clientes_bronze
    .withColumn("cliente_id", F.col("cliente_id").cast(IntegerType()))
    .withColumn("edad", F.col("edad").cast(IntegerType()))
    .withColumn("activo", F.col("activo").cast(BooleanType()))
    .withColumn("fecha_registro", F.to_date(F.col("fecha_registro"), "yyyy-MM-dd"))
    .withColumn("ciudad", F.trim(F.col("ciudad")))
    .withColumn("segmento", F.trim(F.col("segmento")))
    .drop("_ingesta_ts", "_fuente")
    .filter(F.col("cliente_id").isNotNull() & F.col("edad").between(18, 100))
)

print(f"Silver Clientes: {df_clientes_silver.count()}")
display(df_clientes_silver.limit(5))

# COMMAND ----------

# Celda 4 — Silver PRODUCTOS
df_productos_silver = (
    df_productos_bronze
    .withColumn("producto_id", F.col("producto_id").cast(IntegerType()))
    .withColumn("precio_base", F.col("precio_base").cast(DoubleType()))
    .withColumn("stock", F.col("stock").cast(IntegerType()))
    .withColumn("nombre", F.trim(F.col("nombre")))
    .withColumn("categoria", F.trim(F.col("categoria")))
    .drop("_ingesta_ts", "_fuente")
    .filter(F.col("producto_id").isNotNull() & (F.col("precio_base") > 0))
)

print(f"Silver Productos: {df_productos_silver.count()}")
display(df_productos_silver)

# COMMAND ----------

# Celda 5 — Silver VENTAS: filtrar inválidos
df_filtradas = (
    df_ventas_bronze
    .filter(F.col("cliente_id") != "NULL")
    .filter(F.col("cantidad").cast(IntegerType()) > 0)
    .filter(F.col("precio_unitario").cast(DoubleType()) > 0)
    .dropDuplicates(["venta_id"])
)

print(f"Tras filtrar: {df_filtradas.count()} (de {df_ventas_bronze.count()})")

# COMMAND ----------

# Celda 6 — Silver VENTAS: normalizar fechas
df_fechas = (
    df_filtradas
    .withColumn(
        "fecha_ok",
        F.when(F.col("fecha").contains("/"), F.to_date(F.col("fecha"), "dd/MM/yyyy"))
         .otherwise(F.to_date(F.col("fecha"), "yyyy-MM-dd")),
    )
    .filter(F.col("fecha_ok").isNotNull())
)

print(f"Con fecha válida: {df_fechas.count()}")

# COMMAND ----------

# Celda 7 — Silver VENTAS: calcular importes
df_ventas_silver = (
    df_fechas
    .withColumn("cliente_id", F.col("cliente_id").cast(IntegerType()))
    .withColumn("producto_id", F.col("producto_id").cast(IntegerType()))
    .withColumn("cantidad", F.col("cantidad").cast(IntegerType()))
    .withColumn("precio_unitario", F.col("precio_unitario").cast(DoubleType()))
    .withColumn("descuento_pct", F.col("descuento").cast(DoubleType()))
    .withColumn("importe_bruto", F.round(F.col("cantidad") * F.col("precio_unitario"), 2))
    .withColumn("importe_descuento", F.round(F.col("importe_bruto") * F.col("descuento_pct") / 100.0, 2))
    .withColumn("importe_neto", F.round(F.col("importe_bruto") - F.col("importe_descuento"), 2))
    .withColumn("anyo", F.year("fecha_ok"))
    .withColumn("mes", F.month("fecha_ok"))
    .withColumn("trimestre", F.quarter("fecha_ok"))
    .withColumn("dia_semana", F.dayofweek("fecha_ok"))
    .select(
        "venta_id",
        F.col("fecha_ok").alias("fecha"),
        "anyo", "mes", "trimestre", "dia_semana",
        "cliente_id", "producto_id",
        "cantidad", "precio_unitario", "descuento_pct",
        "importe_bruto", "importe_descuento", "importe_neto",
        "canal", "estado",
        "_ingesta_fecha",
    )
)

print(f"Silver Ventas: {df_ventas_silver.count()} registros")
display(df_ventas_silver.limit(10))

# COMMAND ----------

# Celda 8 — Guardar Silver en Unity Catalog
silver_schema = "silver"
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{silver_schema}")

df_ventas_silver.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.{silver_schema}.ventas")
df_clientes_silver.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.{silver_schema}.clientes")
df_productos_silver.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.{silver_schema}.productos")

print("Tablas Silver en Unity Catalog:")
spark.sql(f"SHOW TABLES IN {catalog}.{silver_schema}").show()

# COMMAND ----------

# Celda 9 — Informe de calidad de datos
bronze_total = df_ventas_bronze.count()
silver_total = df_ventas_silver.count()
eliminados = bronze_total - silver_total

print("=" * 55)
print("INFORME DE CALIDAD — VENTAS")
print("=" * 55)
print(f"  Bronze (entrada): {bronze_total:6d}  (100.0%)")
print(f"  Silver (salida):  {silver_total:6d}  ({silver_total * 100.0 / bronze_total:.1f}%)")
print(f"  Eliminados:       {eliminados:6d}  ({eliminados * 100.0 / bronze_total:.1f}%)")
print("=" * 55)

spark.sql(f"""
  SELECT mes, COUNT(*) AS ventas, ROUND(SUM(importe_neto), 2) AS facturacion
  FROM {catalog}.silver.ventas
  GROUP BY mes ORDER BY mes
""").show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## FASE 7 · Capa GOLD (`etl_gold`)

# COMMAND ----------

# Celda 1
from pyspark.sql import functions as F
from pyspark.sql.window import Window

catalog = spark.sql("SELECT current_catalog()").first()[0]
ruta_base = f"/Volumes/{catalog}/default/techventas"
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.gold")
print("=== GOLD: KPIs de negocio ===")

# COMMAND ----------

# Celda 2 — JOIN enriquecido
df_v = spark.table(f"{catalog}.silver.ventas")
df_c = spark.table(f"{catalog}.silver.clientes")
df_p = spark.table(f"{catalog}.silver.productos")

df_completo = (
    df_v
    .join(df_c, "cliente_id")
    .join(df_p, "producto_id")
    .select(
        df_v["venta_id"], df_v["fecha"],
        df_v["anyo"], df_v["mes"], df_v["trimestre"],
        df_c["nombre"].alias("cliente"),
        df_c["ciudad"], df_c["segmento"],
        df_p["nombre"].alias("producto"),
        df_p["categoria"],
        df_v["cantidad"], df_v["importe_bruto"],
        df_v["importe_neto"], df_v["canal"], df_v["estado"],
    )
    .cache()
)

print(f"Dataset enriquecido: {df_completo.count()} registros")
display(df_completo.limit(5))

# COMMAND ----------

# Celda 3 — Gold 1: Ventas por Mes y Categoría
gold_mensual = (
    df_completo
    .filter(F.col("estado") == "Completado")
    .groupBy("anyo", "mes", "trimestre", "categoria")
    .agg(
        F.count("venta_id").alias("num_ventas"),
        F.sum("cantidad").alias("unidades"),
        F.round(F.sum("importe_neto"), 2).alias("facturacion_neta"),
        F.round(F.avg("importe_neto"), 2).alias("ticket_medio"),
        F.round(F.sum("importe_bruto") - F.sum("importe_neto"), 2).alias("descuentos"),
    )
    .orderBy("anyo", "mes", "categoria")
)

gold_mensual.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.ventas_mensual_categoria")

print("Gold 1: Ventas mensual por categoría")
display(gold_mensual)

# COMMAND ----------

# Celda 4 — Gold 2: KPIs por Segmento
gold_segmento = (
    df_completo
    .filter(F.col("estado") == "Completado")
    .groupBy("segmento", "ciudad")
    .agg(
        F.countDistinct("venta_id").alias("transacciones"),
        F.countDistinct("cliente").alias("clientes_activos"),
        F.round(F.sum("importe_neto"), 2).alias("revenue_total"),
        F.round(F.avg("importe_neto"), 2).alias("pedido_medio"),
        F.round(F.sum("importe_neto") / F.countDistinct("cliente"), 2).alias("clv_medio"),
    )
    .orderBy(F.col("revenue_total").desc())
)

gold_segmento.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.kpi_segmento")

print("Gold 2: KPIs por segmento")
display(gold_segmento)

# COMMAND ----------

# Celda 5 — Gold 3: Ranking de Productos
gold_ranking = (
    df_completo
    .filter(F.col("estado") == "Completado")
    .groupBy("producto", "categoria")
    .agg(
        F.sum("cantidad").alias("unidades_vendidas"),
        F.count("venta_id").alias("pedidos"),
        F.round(F.sum("importe_neto"), 2).alias("revenue"),
        F.round(F.avg("importe_neto"), 2).alias("precio_medio"),
    )
    .withColumn("ranking", F.rank().over(Window.partitionBy("categoria").orderBy(F.col("revenue").desc())))
    .orderBy("categoria", "ranking")
)

gold_ranking.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.ranking_productos")

print("Gold 3: Ranking de productos")
display(gold_ranking)

# COMMAND ----------

# Celda 6 — Gold 4: Ventas por Canal
gold_canal = (
    df_completo
    .filter(F.col("estado") == "Completado")
    .groupBy("canal", "mes")
    .agg(
        F.count("venta_id").alias("ventas"),
        F.round(F.sum("importe_neto"), 2).alias("facturacion"),
        F.round(F.avg("importe_neto"), 2).alias("ticket_medio"),
    )
    .orderBy("canal", "mes")
)

gold_canal.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.ventas_canal")

print("Gold 4: Ventas por canal")
display(gold_canal)

# COMMAND ----------

# Celda 7 — Resumen ejecutivo
total_fact = spark.sql(
    f"SELECT ROUND(SUM(facturacion_neta), 2) FROM {catalog}.gold.ventas_mensual_categoria"
).collect()[0][0]

top_cat = spark.sql(f"""
  SELECT categoria FROM (
    SELECT categoria, SUM(facturacion_neta) t
    FROM {catalog}.gold.ventas_mensual_categoria
    GROUP BY categoria ORDER BY t DESC LIMIT 1)
""").collect()[0][0]

top_canal = spark.sql(f"""
  SELECT canal FROM (
    SELECT canal, SUM(facturacion) t
    FROM {catalog}.gold.ventas_canal
    GROUP BY canal ORDER BY t DESC LIMIT 1)
""").collect()[0][0]

print("=" * 55)
print("RESUMEN EJECUTIVO — TechVentas S.L. 2024")
print("=" * 55)
print(f"  Facturación total:    EUR {total_fact:,.2f}")
print(f"  Categoría top:        {top_cat}")
print(f"  Canal principal:      {top_canal}")
print("=" * 55)

spark.sql(f"SHOW TABLES IN {catalog}.gold").show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## FASE 8 · Delta Lake avanzado (`delta_avanzado`)

# COMMAND ----------

# Celda 1 — Time Travel: historial
from pyspark.sql import functions as F

catalog = spark.sql("SELECT current_catalog()").first()[0]

(spark.sql(f"DESCRIBE HISTORY {catalog}.silver.ventas")
    .select("version", "timestamp", "operation")
    .show(10, truncate=False))

# COMMAND ----------

# Celda 2 — Leer versión anterior
df_v0 = (spark.read.format("delta")
         .option("versionAsOf", 0)
         .table(f"{catalog}.silver.ventas"))
df_actual = spark.table(f"{catalog}.silver.ventas")

print(f"Versión 0: {df_v0.count()} registros")
print(f"Versión actual: {df_actual.count()} registros")

# COMMAND ----------

# Celda 3 — MERGE
from delta.tables import DeltaTable

actualizaciones = spark.createDataFrame(
    [("V5", "Completado"), ("V12", "Completado"), ("V23", "Devuelto")],
    ["venta_id", "nuevo_estado"],
)

delta_tabla = DeltaTable.forName(spark, f"{catalog}.silver.ventas")

(delta_tabla.alias("origen")
    .merge(actualizaciones.alias("upd"), "origen.venta_id = upd.venta_id")
    .whenMatchedUpdate(set={"estado": "upd.nuevo_estado"})
    .execute())

print("MERGE ejecutado")
(spark.table(f"{catalog}.silver.ventas")
    .filter(F.col("venta_id").isin("V5", "V12", "V23"))
    .select("venta_id", "estado")
    .show())

# COMMAND ----------

# Celda 4 — OPTIMIZE: compactar ficheros pequeños
spark.sql(f"OPTIMIZE {catalog}.silver.ventas")
print("OPTIMIZE ejecutado")
(spark.sql(f"DESCRIBE DETAIL {catalog}.silver.ventas")
    .select("format", "numFiles", "sizeInBytes")
    .show(truncate=False))

# COMMAND ----------

# Celda 5 — Inventario completo del Delta Lake
print("=" * 65)
print("INVENTARIO COMPLETO DEL DELTA LAKE — TechVentas S.L.")
print("=" * 65)

tablas = [
    ("Bronze", "ventas", f"{catalog}.bronze.ventas"),
    ("Bronze", "clientes", f"{catalog}.bronze.clientes"),
    ("Bronze", "productos", f"{catalog}.bronze.productos"),
    ("Silver", "ventas", f"{catalog}.silver.ventas"),
    ("Silver", "clientes", f"{catalog}.silver.clientes"),
    ("Silver", "productos", f"{catalog}.silver.productos"),
    ("Gold", "ventas_mensual_cat", f"{catalog}.gold.ventas_mensual_categoria"),
    ("Gold", "kpi_segmento", f"{catalog}.gold.kpi_segmento"),
    ("Gold", "ranking_productos", f"{catalog}.gold.ranking_productos"),
    ("Gold", "ventas_canal", f"{catalog}.gold.ventas_canal"),
]

for capa, nombre, tabla in tablas:
    n = spark.table(tabla).count()
    print(f"  [{capa:<6}] {nombre:<24}  → {n:6d} registros")
print("=" * 65)
