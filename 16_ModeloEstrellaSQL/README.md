# Proyecto Data Warehouse en SQL Server

Este proyecto consiste en la construcción de un Data Warehouse desde cero en SQL Server integrando datos de dos sistemas origen (un **CRM** y un **ERP**) entregados en ficheros CSV.

## Arquitectura del Proyecto

El proyecto sigue la **Arquitectura Medallón** dividida en tres capas:

1. **Bronze (Datos en bruto):** Ingesta directa de los ficheros CSV mediante `BULK INSERT` manteniendo el formato original sin modificaciones.
2. **Silver (Limpieza y estandarización):** Limpieza de datos, eliminación de duplicados, tratamiento de valores nulos, normalización de textos y conversión de tipos de datos.
3. **Gold (Modelo de negocio):** Reorganización de los datos mediante vistas en un **Modelo en Estrella** (`dim_customers`, `dim_products` y `fact_sales`) listo para análisis y herramientas de BI.

## Estructura del Repositorio

```text
dwh_project/
├── datasets/                       # Ficheros CSV de origen (CRM y ERP)
├── docs/                           # Documentación, diagramas y catálogo de datos
├── scripts/
│   ├── init_database.sql           # Creación de la BD y esquemas (bronze, silver, gold)
│   ├── bronze/
│   │   ├── ddl_bronze.sql          # Creación de tablas Bronze
│   │   └── proc_load_bronze.sql    # Procedimiento almacenado de carga Bronze
│   ├── silver/
│   │   ├── ddl_silver.sql          # Creación de tablas Silver
│   │   └── proc_load_silver.sql    # Procedimiento almacenado de transformación Silver
│   └── gold/
│       └── ddl_gold.sql            # Creación de vistas del modelo en estrella
├── tests/
│   ├── quality_checks_silver.sql   # Validaciones de calidad en capa Silver
│   └── quality_checks_gold.sql     # Validaciones de integridad en capa Gold
└── README.md
```

## Cómo ejecutar el proyecto

1. **Preparar los datos:** Ubica los ficheros CSV en la ruta local `C:\sql\dwh_project\datasets\` (o actualiza la ruta en `proc_load_bronze.sql`).
2. **Inicializar la base de datos:** Ejecuta `scripts/init_database.sql` para crear la base de datos `DataWarehouse` y los esquemas.
3. **Capa Bronze:**
   - Ejecuta `scripts/bronze/ddl_bronze.sql` para crear las tablas.
   - Ejecuta `scripts/bronze/proc_load_bronze.sql` y lanza `EXEC bronze.load_bronze;`.
4. **Capa Silver:**
   - Ejecuta `scripts/silver/ddl_silver.sql` para crear las tablas.
   - Ejecuta `scripts/silver/proc_load_silver.sql` y lanza `EXEC silver.load_silver;`.
5. **Capa Gold:**
   - Ejecuta `scripts/gold/ddl_gold.sql` para generar las vistas de dimensiones y hechos.
6. **Validación:** Ejecuta los scripts de la carpeta `tests/` para comprobar la calidad e integridad de los datos.