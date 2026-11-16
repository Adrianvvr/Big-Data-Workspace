# **DP-750 LAB 10** <img src="./imagenes/media/image29.png"
style="width:0.97664in;height:0.949in" />

## Part 1: Notebook exercises (medallion architecture + error handling + parameters)

### Import the notebook

Creación de la carpeta `Lab10` en el Workspace de Databricks.

<img src="./imagenes/media/image3.png"
style="width:2.82292in;height:0.29167in" />

Importación desde URL del notebook `10-design-implement-data-pipelines.ipynb` en `Lab10/`.

<img src="./imagenes/media/image22.png"
style="width:5.84375in;height:3.48958in" />

Selección del cómputo **Serverless** en el notebook importado.

<img src="./imagenes/media/image19.png"
style="width:4.30208in;height:1.375in" />

### Ejercicios ejecutados y hechos

Obtención de la ruta de almacenamiento gestionado (`storage_root`) del catálogo por defecto en Unity Catalog.

<img src="./imagenes/media/image2.png"
style="width:6.23958in;height:3.69792in" />

Creación del catálogo **`hospitality_lab`** junto con los esquemas **`bronze`**, **`silver`** y **`gold`**.

<img src="./imagenes/media/image18.png"
style="width:6.04167in;height:3.63542in" />

Definición del esquema `StructType` y generación del dataset sintético `raw_df` (16 reservas con duplicados, nulos, fechas invertidas y tarifas negativas).

<img src="./imagenes/media/image11.png"
style="width:6.26772in;height:6.05556in" />

Previsualización tabular de los registros crudos en `raw_df`.

<img src="./imagenes/media/image21.png"
style="width:6.26772in;height:3.98611in" />

**Exercise 1 (Bronze):** Ingesta de los 16 registros crudos en la tabla **`hospitality_lab.bronze.bookings_bronze`**.

<img src="./imagenes/media/image17.png"
style="width:6.26772in;height:5.875in" />

**Exercise 2 (Silver):** Limpieza de datos (deduplicación por `booking_id`, filtrado de `room_type` nulo, validación de fechas y `rate_per_night > 0`), guardando 11 registros válidos en **`hospitality_lab.silver.bookings_silver`**.

<img src="./imagenes/media/image14.png"
style="width:6.26772in;height:5.75in" />

**Exercise 3a (Gold — Property performance):** Creación de **`hospitality_lab.gold.property_performance`** con reservas confirmadas, noches e ingresos totales por hotel.

<img src="./imagenes/media/image20.png"
style="width:6.26772in;height:5.05556in" />

Resultado de la tabla `property_performance` ordenada por `total_revenue DESC`.

<img src="./imagenes/media/image26.png"
style="width:5.59375in;height:1.15625in" />

**Exercise 3b (Gold — Channel performance):** Creación y salida de **`hospitality_lab.gold.channel_performance`** agregando métricas por canal (`ota`, `corporate`, `direct`).

<img src="./imagenes/media/image9.png"
style="width:4.98404in;height:4.29688in" />

**Exercise 4a (Error handling):** Implementación de `safe_read_table()` con `try/except PySparkException` para capturar el error `TABLE_OR_VIEW_NOT_FOUND`.

<img src="./imagenes/media/image8.png"
style="width:6.26772in;height:4.19444in" />

**Exercise 4b (Notebook exit):** Definición de `report_pipeline_outcome()` utilizando `dbutils.notebook.exit()` para notificar el estado al Job.

<img src="./imagenes/media/image27.png"
style="width:6.26772in;height:2.08333in" />

**Exercise 5a (Widgets):** Parametrización con `dbutils.widgets.text("booking_status", "confirmed")` y filtrado de `bookings_silver` (10 filas confirmadas).

<img src="./imagenes/media/image12.png"
style="width:6.26772in;height:4.36111in" />

**Exercise 5b (Task values):** Publicación de `silver_record_count` (`11`) y `properties_processed` para tareas posteriores mediante `dbutils.jobs.taskValues.set()`.

<img src="./imagenes/media/image28.png"
style="width:6.26772in;height:2.41667in" />

---

## Part 2: Orchestrate with Lakeflow Jobs (UI exercises)

### Creación de Job

Acceso a **Jobs & Pipelines** para crear un nuevo **Job**.

<img src="./imagenes/media/image6.png"
style="width:3.29167in;height:1.09375in" />

Se asigna al Job el nombre **`GlobStay Booking Pipeline`**.

<img src="./imagenes/media/image15.png"
style="width:4.5625in;height:0.6875in" />

### Task bronze

Configuración de la primera tarea **`ingest_bronze`** (tipo `Notebook`, ruta `/Workspace/Lab10/10-design-implement-data-pipelines`, cómputo **Serverless**).

<img src="./imagenes/media/image4.png"
style="width:4.44792in;height:6.42708in" />

### Task silver

Configuración de la segunda tarea **`clean_silver`** dependiente de `ingest_bronze`.

<img src="./imagenes/media/image23.png"
style="width:4.45833in;height:3.45833in" />

### Parámetros y retries silver

Se añade el parámetro `layer = silver` y se configura la política de reintentos (**Retries:** 3 intentos con intervalo de 1 minuto).

<img src="./imagenes/media/image16.png"
style="width:4.32292in;height:2.71875in" />

### Aggregate gold

Configuración de la tercera tarea **`aggregate_gold`** dependiente de `clean_silver`.

<img src="./imagenes/media/image13.png"
style="width:4.26042in;height:3.59375in" />

Se añade el parámetro `layer = gold` a la tarea `aggregate_gold`.

<img src="./imagenes/media/image1.png"
style="width:4.35417in;height:1.375in" />

### DAG View

Verificación del flujo secuencial en el grafo de tareas: `ingest_bronze → clean_silver → aggregate_gold`.

<img src="./imagenes/media/image5.png"
style="width:4.61458in;height:3.375in" />

### Job notifications

Configuración de notificaciones por correo (`adrian.vivar@tajamar365.com`) ante eventos de fallo (**Failure**).

<img src="./imagenes/media/image24.png"
style="width:6.26772in;height:1.5in" />

### Run job

Ejecución manual del Job (**Run now**) y seguimiento de las tareas en la pestaña **Runs**.

<img src="./imagenes/media/image30.png"
style="width:5.73438in;height:4.04835in" />

### Exercise: Add a conditional task flow for data quality routing

Creación de la tarea **`check_quality`** (tipo `Notebook`) dependiente de `clean_silver`.

<img src="./imagenes/media/image7.png"
style="width:4.82292in;height:3.64583in" />

Configuración de la tarea condicional **`quality_gate`** (`If/else condition`) dependiente de `check_quality` con la condición `> 5`.

<img src="./imagenes/media/image10.png"
style="width:5.14583in;height:3.625in" />

Vista actualizada del **DAG** mostrando la bifurcación tras `clean_silver` hacia `check_quality → quality_gate` (`True` / `False`).

<img src="./imagenes/media/image25.png"
style="width:6.26772in;height:1.59722in" />
