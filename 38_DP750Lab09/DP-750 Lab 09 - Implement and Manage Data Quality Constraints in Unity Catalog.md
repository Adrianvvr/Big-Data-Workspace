# **DP-750 LAB 09** <img src="./imagenes/media/image22.png"
style="width:0.97664in;height:0.949in" />

## Importing the Setup Notebook

Se importa desde URL el notebook `09-implement-manage-data-quality-constraints-unity-catalog.ipynb` dentro de la carpeta `Lab09/` del Workspace.

<img src="./imagenes/media/image4.png"
style="width:4.83854in;height:2.85329in" />

Se selecciona el entorno de cómputo **Serverless** en la barra superior del notebook.

<img src="./imagenes/media/image27.png"
style="width:4.71875in;height:0.9375in" />

---

## Exercise 1: Set up the ClearCover Insurance Data Platform

Ejecución secuencial de las celdas de preparación del entorno en Unity Catalog. En primer lugar se crea el catálogo **`insurance_lab`** en la ruta de almacenamiento gestionada del workspace.

<img src="./imagenes/media/image7.png"
style="width:3.23438in;height:2.37489in" />

Se crean los esquemas **`bronze`**, **`silver`** y **`gold`** dentro de `insurance_lab`, junto con el volumen **`insurance_lab.bronze.raw_files`**.

<img src="./imagenes/media/image13.png"
style="width:5.44058in;height:2.90104in" />

Se genera y guarda el archivo CSV crudo `insurance_claims_raw.csv` (20 registros) en `/Volumes/insurance_lab/bronze/raw_files`.

<img src="./imagenes/media/image26.png"
style="width:5.20108in;height:5.07148in" />

Se lee el CSV con esquema explícito (`claim_date` y `claim_amount` como `STRING`) y se persiste la tabla Delta **`insurance_lab.bronze.claims_raw`** con 20 filas.

<img src="./imagenes/media/image3.png"
style="width:5.51456in;height:5.49479in" />

Consulta inicial de verificación sobre `insurance_lab.bronze.claims_raw` donde ya se observan registros con valores nulos, fechas inválidas e importes erróneos.

<img src="./imagenes/media/image28.png"
style="width:4.97396in;height:4.99875in" />

Comprobación del esquema inicial mediante `DESCRIBE TABLE insurance_lab.bronze.claims_raw`.

<img src="./imagenes/media/image20.png"
style="width:5.06771in;height:3.5777in" />

Verificación en **Catalog Explorer** de la creación del catálogo `insurance_lab` y sus esquemas `bronze`, `silver` y `gold`.

<img src="./imagenes/media/image19.png"
style="width:2.42188in;height:2.63021in" />

---

## Exercise 2: Explore Data Quality Issues

### Task 2.1: Revisión de la calidad de los datos raw

Consulta sobre `insurance_lab.bronze.claims_raw` (`ORDER BY claim_id NULLS LAST`) para localizar IDs nulos, fechas malformadas (`not-a-date`, `invalid-date`), importes inválidos (`N/A`) o negativos (`-500.00`, `-900.00`) y estados fuera de catálogo.

<img src="./imagenes/media/image10.png"
style="width:4.56475in;height:3.81407in" />

### Task 2.2: Inspección del esquema

Confirmación mediante `DESCRIBE TABLE insurance_lab.bronze.claims_raw;` de que `claim_date` y `claim_amount` están almacenados como tipo `string` en la capa Bronze.

<img src="./imagenes/media/image11.png"
style="width:5.14063in;height:3.59502in" />

---

## Exercise 3: Nullability and Status Validation

### Task 3.0: Importación del archivo y creación de la pipeline

Importación desde URL del archivo fuente `09-implement-manage-data-quality-constraints.py` dentro de `Lab09/`.

<img src="./imagenes/media/image12.png"
style="width:5.25521in;height:3.21201in" />

Acceso a **Jobs & Pipelines** en el menú lateral para crear la pipeline declarativa.

<img src="./imagenes/media/image6.png"
style="width:2.11458in;height:0.89583in" />

Creación de la **ETL pipeline** en Lakeflow Spark Declarative Pipelines.

<img src="./imagenes/media/image5.png"
style="width:4.76042in;height:1.84375in" />

Configuración de la pipeline: nombre **`ClearCover Claims Quality Pipeline`**, modo **Triggered**, catálogo **`insurance_lab`**, esquema **`silver`** y cómputo **Serverless**.

<img src="./imagenes/media/image2.png"
style="width:3.64309in;height:6.92188in" />

Selección de **Import** en el explorador de activos para vincular el script Python importado a la pipeline.

<img src="./imagenes/media/image17.png"
style="width:4.53125in;height:2.78125in" />

Apertura de `09-implement-manage-data-quality-constraints.py` en el editor de la pipeline.

<img src="./imagenes/media/image23.png"
style="width:6.26772in;height:2.81944in" />

### Task 3.1: Expectativas de nulabilidad y validación de estado

Se añaden a `claims_validated()` las reglas `valid_claim_id` y `valid_customer_id` (`@dp.expect_or_drop`), `valid_status` (`@dp.expect`) y `valid_coverage` (`@dp.expect_or_fail`).

<img src="./imagenes/media/image15.png"
style="width:2.51754in;height:4.76563in" />

---

## Exercise 4: Data Type Checks

### Task 4.1: Apply `col().cast()` inside `claims_validated()`

Se añaden dos transformaciones `withColumn` en `claims_validated()` para convertir `claim_date` a `DATE` y `claim_amount` a `DECIMAL(12,2)` mediante `col().cast()`.

<img src="./imagenes/media/image25.png"
style="width:2.57813in;height:4.42708in" />

### Task 4.2 & 4.3: Drop records with unparseable dates or missing amounts

Se agregan las expectativas `@dp.expect_or_drop` (`valid_claim_date` y `valid_claim_amount` con `IS NOT NULL`) para descartar las filas cuyo casteo devolvió `NULL`.

<img src="./imagenes/media/image24.png"
style="width:3.54167in;height:4.86458in" />

### Task 4.4: Drop records with negative claim amounts

Se incorpora `@dp.expect_or_drop('non_negative_amount', 'claim_amount >= 0')` para filtrar reclamaciones con importes negativos.

<img src="./imagenes/media/image18.png"
style="width:2.91678in;height:3.76563in" />

---

## Exercise 5: Handle Schema Drift with Rescued Data

### Task 5.1: Implement Auto Loader with rescue schema evolution mode

Se implementa `claims_rescued()` con Auto Loader (`cloudFiles`, formato `csv`) leyendo desde `/Volumes/insurance_lab/bronze/raw_files/` en modo `rescue` con la columna `_rescued_data`.

<img src="./imagenes/media/image16.png"
style="width:2.88844in;height:6.07813in" />

---

## Exercise 6: Run and Monitor the Pipeline

### Task 6.2: Run the pipeline

Se inicia la ejecución completa pulsando **Run pipeline**.

<img src="./imagenes/media/image14.png"
style="width:2.60417in;height:0.92708in" />

Seguimiento de la ejecución en la pestaña **Tables** (`claims_summary`, `claims_rescued` y `claims_validated` con 6 expectativas definidas).

<img src="./imagenes/media/image21.png"
style="width:4.95313in;height:1.71961in" />

Vista del **DAG** completado: `claims_validated` procesa 13 filas válidas (7 descartadas), `claims_summary` genera 9 filas y `claims_rescued` ingiere las 20 filas del volumen.

<img src="./imagenes/media/image8.png"
style="width:6.26772in;height:1.90278in" />

### Task 6.3: Monitor data quality metrics

Resumen de métricas de calidad sobre `claims_validated` (`Output: 13`, `Expectations: 1 met | 5 unmet`).

<img src="./imagenes/media/image29.png"
style="width:6.26772in;height:0.86111in" />

Explicación generada con Genie Code comparando las 20 filas de `bronze.claims_raw` frente a las 13 válidas en `silver.claims_validated` (7 descartadas por las reglas de calidad).

<img src="./imagenes/media/image1.png"
style="width:3.25in;height:1.34375in" />

---

## Clean Up (Optional)

Eliminación de los recursos creados en el laboratorio mediante `DROP CATALOG IF EXISTS insurance_lab CASCADE;`.

<img src="./imagenes/media/image9.png"
style="width:5.79167in;height:2.15625in" />
