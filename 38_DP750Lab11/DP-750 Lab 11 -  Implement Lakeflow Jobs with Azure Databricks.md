# **DP-750 LAB 11** <img src="./imagenes/media/image11.png" style="width:0.97664in;height:0.949in" />

## Part 1: Run the pipeline notebook

### Import notebook

Importación desde URL del notebook `11-implement-lakeflow-jobs.ipynb` en la carpeta `Lab11/` del Workspace.

<img src="./imagenes/media/image6.png"
style="width:5.6875in;height:3.36458in" />

### Run the notebook

Ejecución de la celda inicial con cómputo **Serverless** para registrar el widget `processing_date` (`2026-11-16`).

<img src="./imagenes/media/image5.png"
style="width:6.26772in;height:1.69444in" />

Obtención del `storage_root` y ejecución de las celdas que crean el catálogo **`telconnect_lab`** (`bronze`, `silver`, `gold`), el volumen `raw_uploads` y las tablas del pipeline CDR.

<img src="./imagenes/media/image4.png"
style="width:5.13021in;height:2.37762in" />

---

## Part 2: Orchestrate with Lakeflow Jobs (UI exercises)

### Creación de job

Creación de un nuevo Lakeflow Job en **Jobs & Pipelines** denominado **`TelConnect CDR Pipeline`**.

<img src="./imagenes/media/image12.png"
style="width:3.94792in;height:0.91667in" />

### First task

Configuración de la primera tarea **`process_cdrs`** (tipo `Notebook`, ruta `/Workspace/Lab11/11-implement-lakeflow-jobs` y cómputo **Serverless**).

<img src="./imagenes/media/image10.png"
style="width:4.01347in;height:5.04688in" />

### Añadimos parámetro

Configuración del parámetro de Job **`processing_date`** en el panel derecho de detalles.

<img src="./imagenes/media/image7.png"
style="width:6.26772in;height:1.38889in" />

### Consulta SQL para tarea downstream (`summarize_gold`)

Creación y guardado en el **SQL Editor** de la consulta sobre `telconnect_lab.gold.network_summary` ordenada por `drop_rate_pct DESC`.

<img src="./imagenes/media/image2.png"
style="width:3.5in;height:0.61458in" /><img src="./imagenes/media/image13.png"
style="width:3.40625in;height:0.36458in" />

### Schedules & Triggers

Acceso a la sección **Schedules & Triggers → Add trigger** en el panel de detalles del Job.

<img src="./imagenes/media/image1.png"
style="width:1.94792in;height:1.125in" />

Configuración del disparador de tipo **`File arrival`** monitorizando el volumen `/Volumes/telconnect_lab/bronze/raw_uploads/`.

<img src="./imagenes/media/image8.png"
style="width:5.5in;height:4.30208in" />

Sustitución por un disparador programado (**`Scheduled`**, ejecución diaria a las **`02:00`**).

<img src="./imagenes/media/image9.png"
style="width:5.58333in;height:3.75in" />

### Failure notifications

Configuración de notificaciones por correo (`adrian.vivar@tajamar365.com`) ante fallos (**Failure**) en la ejecución del Job.

<img src="./imagenes/media/image3.png"
style="width:6.26772in;height:2.875in" />
