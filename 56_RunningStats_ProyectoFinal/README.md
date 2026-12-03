# 🏃‍♂️ Running Analytics - Arquitectura Medallion Políglota en Microsoft Fabric

Este proyecto implementa un pipeline de datos *end-to-end* en **Microsoft Fabric**, aplicando la **Arquitectura Medallion** (Bronze, Silver, Gold) sobre **OneLake** y **Delta Lake**. A través de un enfoque políglota (PySpark, Scala y Spark SQL), procesamos telemetría de corredores y entrenamientos, orquestando todo el flujo hacia una **Fabric App** final con reportes interactivos en Power BI.

## 🏗️ Entorno y Arquitectura en Fabric

El proyecto abandona el paradigma *Serverless* por defecto para asegurar un control transaccional estricto mediante un **Clúster Spark Personalizado** y un **Lakehouse** estructurado.

### 1. Configuración del Clúster (Spark Compute)

Se ha configurado un entorno `cluster_polyglot` desactivando la asignación dinámica (*autoscale*) para garantizar un paralelismo exacto con **1 Driver y 2 Workers** (4 vCores / 56GB por nodo). Esto asegura que el procesamiento distribuido emule un entorno de producción real.

### 2. Estructura del Lakehouse (`RunningStats_lh`)

El almacenamiento en OneLake está dividido en dos grandes bloques:

* **Files/landing_json**: Actúa como *Landing Zone* para los ficheros crudos.

* **Tables/dbo**: Aloja todas las tablas administradas en formato Delta para las diferentes capas (Bronze, Silver y Gold).

## 📊 Origen de los Datos (Landing Zone)

Los datos de origen simulan un entorno transaccional real sin validación, inyectando anomalías matemáticas deterministas. Se componen de dos ficheros JSON semiestructurados generados mediante Python:

1. `raw_runners.json` **(167 registros)**: Contiene información de los atletas. Incluye intencionadamente edades negativas (-10) e imposibles (999), correos sin '@', IDs nulos (corredores fantasma) y registros duplicados.

2. `raw_workouts.json` **(853 registros)**: Telemetría de sesiones. Incluye distancias y calorías negativas, valores nulos, estados con espacios, y entrenamientos "huérfanos" que apuntan a corredores inexistentes.

## ⚙️ Pipeline Medallion Políglota

El corazón del proyecto es un Notebook centralizado que transforma el caos de la *Landing Zone* en Datamarts listos para el consumo.

### 🥉 Capa Bronze (PySpark) - *Ingesta Inmutable*

Se realiza la lectura pura de los JSON añadiendo metadatos de trazabilidad (`_ingestion_timestamp`, `_source_file`). Mediante `.repartition(4)`, distribuimos la carga equitativamente entre los 2 *Workers* y lo persistimos como tablas Delta (`bronze_runners` y `bronze_workouts`).

### 🥈 Capa Silver (Scala) - *Limpieza y Única Fuente de la Verdad*

Usando la API de DataFrames en **Scala** (para sortear los bugs de *Encoders* en la instanciación de clases en Fabric), aplicamos reglas de negocio estrictas:

* Limpieza de nulos, corrección de anomalías (edades imposibles, métricas negativas).

* Imputación de distancias reales nulas tomando como base la planificada.

* Normalización de strings (mayúsculas/minúsculas, *trim*).

* **Integridad Referencial**: Un `.join` estricto que elimina entrenamientos huérfanos.

**Resultado**: Pasamos de 167 a **127 corredores limpios** y de 853 a **626 entrenamientos válidos**.

### 🥇 Capa Gold (PySpark + Spark SQL) - *Datamarts Dimensionales*

Con los datos curados, construimos 3 Datamarts agregados enfocados en las necesidades de la dirección, optimizados físicamente en disco mediante `OPTIMIZE` y `ZORDER BY` (Spark SQL):

1. `gold_dm_performance`: Rendimiento general por ciudad, nivel y marca de zapatillas.

2. `gold_dm_compliance_sla`: Cumplimiento de planificación y métricas de lesiones/abandonos.

3. `gold_dm_runner_360_rfm`: LTV (Lifetime Value) del corredor y segmentación RFM (*Champion*, *Loyal*, *Regular*, *At Risk*).

## 📱 Fabric App y Consumo en Power BI

Todo el ecosistema (Notebook, Lakehouse, Modelo Semántico y Reportes) se ha empaquetado en una **Aplicación de Fabric**, permitiendo a los usuarios de negocio consumir los datos actualizados al momento sin interactuar con el código subyacente.

![Fabric App](imagenes/fabric-app.png)

### 📈 Diseño del Reporte

El modelo semántico en modo *DirectLake/Import* alimenta un informe con un menú de navegación claro segmentado en las 3 grandes áreas de negocio:

#### 1. Rendimiento y Equipamiento

Análisis visual de los kilómetros totales por marca, la carga de trabajo mensual y el rendimiento comparado por ciudades.

![Rendimiento y Equipamiento](imagenes/Pag1-reporte.png)

#### 2. Cumplimiento SLA y Operaciones

Análisis del cumplimiento sobre la distancia planificada y seguimiento de la tasa de lesiones y abandonos según zapatillas y tipo de entreno.

![Cumplimiento SLA y Operaciones](imagenes/Pag2-reporte.png)

#### 3. Runner 360 y Fidelización

Visión integral del corredor, recuento de atletas por *tier* (segmentación RFM), métricas de SLA de cumplimiento, distancias acumuladas y riesgo de abandono.

![Runner 360 y Fidelización](imagenes/Pag3-reporte.png)

---
