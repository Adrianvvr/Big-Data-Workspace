# Ejercicio 3: Ingesta EL de Archivos Históricos desde Azure Blob Storage hacia ADLS Gen2 mediante Azure Data Factory

## Introducción y Arquitectura de la Solución

En esta memoria técnica se detalla la implementación de un flujo de ingesta **Extract-Load (EL)** en Microsoft Azure orientado a la migración de ficheros históricos de ventas en formato CSV (`ventas_2020.csv`, `ventas_2021.csv` y `ventas_2022.csv`). La arquitectura conecta una cuenta estándar de **Azure Blob Storage** (`stblobpractica33`) como origen con la capa `raw` de **Azure Data Lake Storage Gen2** (`stadlspractica33`) mediante **Azure Data Factory V2** (`adf-practica3`), empleando datasets de tipo **`Binary`**, filtrado por comodín (`ventas_*.csv`) y particionamiento dinámico por fecha de carga y ejecución para garantizar una copia exacta a nivel de bytes sin alterar la estructura original de los archivos.

---

## 1. Creación del Grupo de Recursos y Azure Blob Storage de Origen

### 1.1. Creación del Grupo de Recursos

Bajo la suscripción **Azure for Students**, se aprovisiona el grupo de recursos **`rg-practica3`** en la región **`Germany West Central`**, donde se centralizarán todos los servicios del ejercicio.

<img src="./imagenes/media/image46.png"
style="width:5.40104in;height:2.04558in" />

### 1.2. Aprovisionamiento de la Cuenta de Almacenamiento de Objetos (Blob Storage)

Desde la vista **Storage center | Blob Storage** de Azure Portal se inicia la creación de la cuenta de almacenamiento de origen mediante **`+ Create`**.

<img src="./imagenes/media/image31.png"
style="width:4.8125in;height:1.85417in" />

En la pestaña **Basics** del asistente se definen los parámetros base de la cuenta de origen:

- **Grupo de recursos:** `rg-practica3`
- **Nombre de la cuenta:** `stblobpractica33`
- **Región:** `(Europe) Germany West Central`
- **Servicio primario:** `Azure Blob Storage or Azure Data Lake Storage`
- **Rendimiento:** `Standard` (general-purpose v2)

<img src="./imagenes/media/image66.png"
style="width:4.41146in;height:4.31619in" />

Se selecciona **`Locally redundant storage (LRS)`** como redundancia y, en la pestaña **Advanced**, se verifica que la opción **`Enable hierarchical namespace`** permanece **desmarcada**, asegurando que `stblobpractica33` opere como almacenamiento de objetos plano (*Azure Blob Storage*) y no como Data Lake jerárquico.

<img src="./imagenes/media/image17.png"
style="width:6.26772in;height:0.625in" /><img src="./imagenes/media/image28.png"
style="width:3.70833in;height:1.53125in" />

En la pestaña **Networking**, se habilita el acceso de red público desde todas las redes (**`Enable from all networks`**) para permitir la carga y lectura durante el laboratorio. Completado el despliegue (`stblobpractica33_1794818840441`), el recurso **`stblobpractica33`** figura operativo con estado `OK`.

<img src="./imagenes/media/image72.png"
style="width:5.11979in;height:2.90008in" /><img src="./imagenes/media/image10.png"
style="width:5.22396in;height:4.51239in" />

### 1.3. Creación del Contenedor y Carga de Archivos CSV Históricos

Dentro de `stblobpractica33`, se navega a **Data storage → Containers** y se crea el contenedor **`historico`** con nivel de acceso privado (**`Private (no anonymous access)`**).

<img src="./imagenes/media/image21.png"
style="width:2.82292in;height:0.64583in" /><img src="./imagenes/media/image14.png"
style="width:3.53646in;height:1.56262in" />

En el interior de `historico`, se crea la carpeta virtual **`ventas`** (`Add virtual directory`), se seleccionan los tres archivos CSV locales (**`ventas_2020.csv`**, **`ventas_2021.csv`** y **`ventas_2022.csv`**, de `15 KB` cada uno) y se suben mediante **Upload blob**, verificando su almacenamiento en `historico > ventas` como *Block blobs* en nivel `Hot`.

<img src="./imagenes/media/image39.png"
style="width:4.43229in;height:1.67131in" /><img src="./imagenes/media/image68.png"
style="width:6.26772in;height:1.13889in" /><img src="./imagenes/media/image77.png"
style="width:4.07813in;height:1.69214in" /><img src="./imagenes/media/image48.png"
style="width:4.94271in;height:2.24146in" />

---

## 2. Despliegue y Estructura de Azure Data Lake Storage Gen2 como Destino

### 2.1. Creación de la Cuenta ADLS Gen2

Para el repositorio analítico destino se inicia la creación de una segunda cuenta de almacenamiento configurando sus propiedades en la pestaña **Basics**:

- **Grupo de recursos:** `rg-practica3`
- **Nombre de la cuenta:** `stadlspractica33`
- **Región:** `(Europe) Germany West Central`
- **Rendimiento y redundancia:** `Standard` y `Locally redundant storage (LRS)`

<img src="./imagenes/media/image71.png"
style="width:5.32813in;height:5.05375in" />

Se selecciona `Azure Blob Storage or Azure Data Lake Storage` como servicio primario y, en la pestaña **Advanced**, se habilita la casilla **`Enable hierarchical namespace`**, dotando a `stadlspractica33` de capacidades nativas de **ADLS Gen2** para trabajar con jerarquías reales de directorios.

<img src="./imagenes/media/image26.png"
style="width:3.51563in;height:0.73125in" /><img src="./imagenes/media/image35.png"
style="width:3.43229in;height:1.6741in" />

En la pestaña **Networking** se permite el acceso público desde todas las redes (`Enable from all networks`) para simplificar la conectividad del laboratorio.

<img src="./imagenes/media/image65.png"
style="width:4.55729in;height:2.46033in" />

Tras validar la configuración, el despliegue (`stadlspractica33_1794819105350`) concluye con éxito y deja disponible la cuenta **`stadlspractica33`**.

<img src="./imagenes/media/image55.png"
style="width:4.44271in;height:3.2569in" />

### 2.2. Creación del File System y Jerarquía Inicial

Dentro de `stadlspractica33` (**Data storage → Containers**), se crea el contenedor o *file system* **`datalake`** con acceso privado (**`Private (no anonymous access)`**).

<img src="./imagenes/media/image42.png"
style="width:4.66667in;height:2.5in" />

A continuación, se genera manualmente la estructura de directorios base para el dominio de ventas históricas: **`datalake > raw > ventas > historico`** (`Successfully added directory 'historico'`), sobre la cual el pipeline creará dinámicamente las subcarpetas de fecha y ejecución.

<img src="./imagenes/media/image6.png"
style="width:5.47396in;height:1.88224in" />

---

## 3. Despliegue de Azure Data Factory y Autorización RBAC

### 3.1. Creación de la Factoría de Datos

Desde el servicio **Data factories** de Azure Portal se inicia la creación del orquestador mediante **`+ Create`**, configurándolo con los siguientes datos:

- **Grupo de recursos:** `rg-practica3`
- **Nombre:** `adf-practica3`
- **Región:** `(Europe) Germany West Central`
- **Versión:** `V2`

<img src="./imagenes/media/image76.png"
style="width:3.00521in;height:2.63688in" /><img src="./imagenes/media/image23.png"
style="width:4.29688in;height:2.87189in" />

Finalizado el despliegue (`CreateDataFactory-20261116095420`) de **`adf-practica3`**, se accede en el grupo de recursos a la cuenta de origen **`stblobpractica33`** para configurar los permisos RBAC de lectura para la identidad administrada de Data Factory.

<img src="./imagenes/media/image51.png"
style="width:4.60088in;height:3.51563in" /><img src="./imagenes/media/image24.png"
style="width:5.45313in;height:0.45686in" />

### 3.2. Asignación de Permisos de Lectura en Origen (Blob Storage)

En **`stblobpractica33 | Access Control (IAM)`**, se pulsa **`+ Add → Add role assignment`** para conceder acceso de solo lectura al almacenamiento de origen.

<img src="./imagenes/media/image9.png"
style="width:4.88021in;height:2.61118in" />

En el catálogo de roles integrados (*BuiltInRole*), se busca y selecciona el rol **`Storage Blob Data Reader`**.

<img src="./imagenes/media/image82.png"
style="width:5.59896in;height:2.31585in" />

En la pestaña **Members**, se selecciona **Assign access to: `Managed identity`** y se vincula la identidad administrada de la factoría **`adf-practica3`** (`Data factory (V2)`).

<img src="./imagenes/media/image43.png"
style="width:5.45313in;height:3.9585in" />

La notificación de Azure Portal confirma la asignación: **`adf-practica3`** dispone del rol **`Storage Blob Data Reader`** sobre **`stblobpractica33`**.

<img src="./imagenes/media/image78.png"
style="width:3.54167in;height:0.72917in" />

### 3.3. Asignación de Permisos de Escritura en Destino (ADLS Gen2)

Seguidamente se abre la cuenta de almacenamiento de destino **`stadlspractica33`** y se accede a su panel **Access Control (IAM)**.

<img src="./imagenes/media/image83.png"
style="width:5.85417in;height:0.4375in" /><img src="./imagenes/media/image64.png"
style="width:4.85938in;height:2.48793in" />

Para habilitar la escritura y creación de subdirectorios en el Data Lake, se selecciona el rol **`Storage Blob Data Contributor`**.

<img src="./imagenes/media/image53.png"
style="width:6.26772in;height:0.84722in" />

Asignando nuevamente el acceso a la identidad administrada de **`adf-practica3`**, se confirma mediante la notificación **`Added Role assignment`** que la factoría cuenta con permisos de escritura (`Storage Blob Data Contributor`) sobre **`stadlspractica33`**.

<img src="./imagenes/media/image79.png"
style="width:4.82813in;height:3.4246in" /><img src="./imagenes/media/image22.png"
style="width:3.47917in;height:0.70833in" />

---

## 4. Configuración de Servicios Vinculados (Linked Services)

### 4.1. Linked Service de Azure Blob Storage (Origen)

Dentro de **Azure Data Factory Studio**, se accede al apartado **Manage → Connections → Linked services** y se pulsa **`+ New`**.

<img src="./imagenes/media/image59.png"
style="width:6.26772in;height:2.13889in" />

En el catálogo de almacenes de datos (*Data store*) se busca y selecciona el conector **`Azure Blob Storage`**.

<img src="./imagenes/media/image1.png"
style="width:1.92583in;height:2.97396in" />

Se configura el servicio vinculado **`ls_blob_historico_practica3`** conectado a la cuenta **`stblobpractica33`** (`AutoResolveIntegrationRuntime`, suscripción `Azure for Students`, autenticación mediante `Account key`, prueba **To linked service** con resultado **`Connection successful`**). Una vez creado y listado en *Linked services*, se inicia el segundo conector buscando **`Azure Data Lake Storage Gen2`**.

<img src="./imagenes/media/image41.png"
style="width:5.58723in;height:7.61979in" /><img src="./imagenes/media/image38.png"
style="width:2.25521in;height:2.22065in" /><img src="./imagenes/media/image81.png"
style="width:2.5in;height:3.75in" />

### 4.2. Linked Service de ADLS Gen2 (Destino)

El servicio vinculado de destino se configura bajo el nombre **`ls_adls_practica3`** apuntando a **`stadlspractica33`** (`AutoResolveIntegrationRuntime`, suscripción `Azure for Students`, autenticación `Account key` y modo de prueba *To linked service*).

<img src="./imagenes/media/image37.png"
style="width:3.81771in;height:5.48332in" />

Ambos *Linked Services* (**`ls_adls_practica3`** y **`ls_blob_historico_practica3`**) figuran registrados en **Manage → Linked services**, pasando a continuación a la pestaña **Author** para crear los datasets (**Datasets → New dataset**).

<img src="./imagenes/media/image80.png"
style="width:2.45833in;height:2.97917in" /><img src="./imagenes/media/image2.png"
style="width:5.02083in;height:0.95833in" />

---

## 5. Creación de Datasets en Formato Binary (Origen y Destino)

### 5.1. Dataset Binary de Origen (Azure Blob Storage)

Para el conjunto de datos de entrada se selecciona el almacén **`Azure Blob Storage`**.

<img src="./imagenes/media/image52.png"
style="width:2.52083in;height:4.05208in" />

En la pantalla **Select format**, se elige **`Binary`**. Este formato instruye a Data Factory para copiar el flujo exacto de bytes de los ficheros sin interpretarlos, parsearlos ni alterar cabeceras o delimitadores.

<img src="./imagenes/media/image70.png"
style="width:2.96354in;height:1.90669in" />

En **Set properties**, se define el dataset con los siguientes parámetros:

- **Name:** `ds_blob_historico_ventas_bin`
- **Linked service:** `ls_blob_historico_practica3`
- **Container:** `historico`
- **Directory:** `ventas`
- **File name:** *(vacío para permitir el filtrado posterior por comodín)*

<img src="./imagenes/media/image47.png"
style="width:5.78646in;height:2.33573in" />

Utilizando el botón **Browse** (`Root folder > historico > ventas`), se comprueba que el dataset accede correctamente a los tres ficheros históricos: `ventas_2020.csv`, `ventas_2021.csv` y `ventas_2022.csv`.

<img src="./imagenes/media/image3.png"
style="width:5.90104in;height:2.40159in" />

Al validar y publicar (**Validate all → Publish all**), Data Factory confirma que no existen errores (`Your factory has been validated. No errors were found.`) y completa la publicación (`Successfully published`).

<img src="./imagenes/media/image13.png"
style="width:3.03125in;height:2.11458in" /><img src="./imagenes/media/image15.png"
style="width:1.89583in;height:0.41667in" />

### 5.2. Dataset Binary de Destino Parametrizado (ADLS Gen2)

En **Author → Datasets**, se selecciona **`New dataset`** para definir el conjunto de datos de destino.

<img src="./imagenes/media/image36.png"
style="width:4.59375in;height:0.65625in" />

Se elige el conector **`Azure Data Lake Storage Gen2`** y nuevamente el formato **`Binary`** para mantener la coherencia de copia binaria sin transformación.

<img src="./imagenes/media/image27.png"
style="width:2.41541in;height:3.3319in" /><img src="./imagenes/media/image19.png"
style="width:3.46354in;height:2.193in" />

En **Set properties**, se nombra el dataset como **`ds_adls_raw_ventas_bin`**, asociado al servicio vinculado **`ls_adls_practica3`** y al *file system* **`datalake`**, dejando inicialmente vacíos directorio y nombre de archivo.

<img src="./imagenes/media/image44.png"
style="width:5.76563in;height:2.32732in" />

En la pestaña **Parameters**, se crea el parámetro **`pDirectorio`** de tipo **`String`** con valor por defecto `raw/ventas/historico`, el cual recibirá desde el pipeline la ruta particionada de cada ejecución.

<img src="./imagenes/media/image7.png"
style="width:4.91146in;height:1.48636in" />

Desde la pestaña **Connection**, se abre el constructor de expresiones para asignar **`@dataset().pDirectorio`** al campo *Directory* dentro del contenedor `datalake`, manteniendo vacío el campo *File name* para que ADF conserve el nombre original de cada archivo (`ventas_2020.csv`, `ventas_2021.csv`, `ventas_2022.csv`) y sin compresión (`No compression`).

<img src="./imagenes/media/image20.png"
style="width:2.86458in;height:1.02083in" /><img src="./imagenes/media/image25.png"
style="width:3.11979in;height:1.36153in" />

Se validan y publican los cambios del dataset de destino (**`Publishing completed / Successfully published`**).

<img src="./imagenes/media/image62.png"
style="width:1.83333in;height:0.48958in" />

---

## 6. Construcción del Pipeline y Configuración de Copia Binaria

### 6.1. Creación del Pipeline y Actividad Copy Data

En **Author → Pipelines**, se abre el menú contextual para crear un nuevo pipeline (**`New pipeline`**).

<img src="./imagenes/media/image45.png"
style="width:5in;height:0.97917in" />

Se asigna al pipeline el nombre **`pl_blob_historico_to_adls_raw`** y se incorpora al lienzo una actividad **Copy data** renombrada como **`cp_ventas_historicas_to_raw`**.

<img src="./imagenes/media/image29.png"
style="width:2.98958in;height:1.41667in" /><img src="./imagenes/media/image61.png"
style="width:2.89583in;height:1.32292in" />

### 6.2. Configuración de Origen con Wildcard

En la pestaña **Source** de `cp_ventas_historicas_to_raw`, se selecciona **`ds_blob_historico_ventas_bin`** y el método de ruta **`Wildcard file path`**. Se observa además que la pestaña **Mapping** aparece deshabilitada, confirmando que en modo `Binary` no se aplica ningún mapeo ni transformación de columnas.

<img src="./imagenes/media/image69.png"
style="width:6.26772in;height:1.08333in" />

Para filtrar exclusivamente los ficheros históricos de ventas dentro de `historico/ventas/`, se deja vacío el campo *Wildcard folder path* (ya definido en el dataset) y se especifica **`ventas_*.csv`** en *Wildcard file name*.

<img src="./imagenes/media/image58.png"
style="width:4.69792in;height:0.30208in" />

Se verifica que las opciones **`Recursively`** y **`Delete files after completion`** permanecen desmarcadas para evitar borrados en el origen o recorridos recursivos innecesarios.

<img src="./imagenes/media/image18.png"
style="width:4.58333in;height:0.86458in" />

### 6.3. Configuración de Destino Particionado y Comportamiento de Copia

En la pestaña **Sink**, se selecciona el dataset **`ds_adls_raw_ventas_bin`**.

<img src="./imagenes/media/image73.png"
style="width:5.36458in;height:1.11458in" />

Mediante el **Pipeline expression builder** (*Add dynamic content*), se define la expresión dinámica para el parámetro **`pDirectorio`**, estructurando los ficheros por fecha de carga y marca de tiempo de ejecución en UTC:

```text
@concat(
  'raw/ventas/historico/fecha_carga=',
  formatDateTime(utcNow(),'yyyy-MM-dd'),
  '/ejecucion=',
  formatDateTime(utcNow(),'yyyyMMdd_HHmmss')
)
```

<img src="./imagenes/media/image11.png"
style="width:6.26772in;height:4.36111in" />

En la sección **Dataset properties** de **Sink**, queda reflejada la asignación dinámica del parámetro `pDirectorio`.

<img src="./imagenes/media/image4.png"
style="width:4.21875in;height:1.57292in" />

En el desplegable **Copy behavior**, se selecciona **`Preserve hierarchy`** para conservar en destino los nombres y la estructura relativa de los archivos seleccionados por el patrón comodín.

<img src="./imagenes/media/image63.png"
style="width:2.96875in;height:0.53125in" />

En la pestaña **Settings**, la opción **`Enable staging`** aparece activada (`✓`), lo que provoca que Data Factory utilice un almacenamiento intermedio temporal durante la transferencia antes de depositar los ficheros en la ruta definitiva del Data Lake.

<img src="./imagenes/media/image8.png"
style="width:2.73958in;height:0.44792in" />

---

## 7. Validación, Ejecución en Modo Debug y Publicación

Al ejecutar **Validate**, Data Factory confirma que la definición completa del pipeline carece de errores (`Your pipeline has been validated. No errors were found.`).

<img src="./imagenes/media/image60.png"
style="width:2.25216in;height:1.78646in" />

A continuación se lanza una prueba en modo **Debug** (`Pipeline run ID: 238d644b-e750-429f-b91e-284178a42029`), completándose la actividad `cp_ventas_historicas_to_raw` con estado **`Succeeded`** en la pestaña **Output**.

<img src="./imagenes/media/image67.png"
style="width:4.43229in;height:5.91515in" />

Al consultar el JSON de salida (**Output**) de la copia binaria en modo Debug, se verifica la coincidencia exacta de bytes y archivos transferidos (`dataRead: 43444`, `dataWritten: 43444`, `filesRead: 3`, `filesWritten: 3`, `copyDuration: 27`, `throughput: 6.206`, `usedDataIntegrationUnits: 4`). Tal como corresponde a un dataset `Binary`, no se muestran contadores de filas (`rowsRead`), ya que ADF no interpreta el contenido tabular:

```json
{
    "dataRead": 43444,
    "dataWritten": 43444,
    "filesRead": 3,
    "filesWritten": 3,
    "sourcePeakConnections": 3,
    "sinkPeakConnections": 3,
    "copyDuration": 27,
    "throughput": 6.206,
    "errors": [],
    "effectiveIntegrationRuntime": "AutoResolveIntegrationRuntime (Germany West Central);AutoResolveIntegrationRuntime (Germany West Central)",
    "usedDataIntegrationUnits": 4
}
```

<img src="./imagenes/media/image40.png"
style="width:6.26772in;height:2.36111in" />

Validada la ejecución de prueba, se ejecuta **Publish all** para desplegar la versión definitiva del pipeline en el servicio (**`Publishing completed / Successfully published`**).

<img src="./imagenes/media/image50.png"
style="width:2.04167in;height:0.54167in" />

---

## 8. Verificación y Auditoría de los Archivos Históricos en ADLS Gen2

Para auditar los ficheros depositados en destino, se accede al recurso **`stadlspractica33`** en Azure Portal.

<img src="./imagenes/media/image30.png"
style="width:2.64583in;height:0.47917in" />

En **Storage browser → Blob containers**, además de `$logs` y el contenedor **`datalake`**, se aprecia el contenedor temporal `adfstagedcopytemp...` generado por la configuración de *staging* durante la ejecución.

<img src="./imagenes/media/image12.png"
style="width:5.27604in;height:3.68972in" />

Navegando por la ruta particionada **`datalake > raw > ventas > historico > fecha_carga=2026-11-16 > ejecucion=20261116_092658`**, se confirma la existencia de los tres ficheros históricos con sus nombres y tamaños intactos:

- **`ventas_2020.csv`** (`14.07 KiB`)
- **`ventas_2021.csv`** (`14.14 KiB`)
- **`ventas_2022.csv`** (`14.21 KiB`)

<img src="./imagenes/media/image16.png"
style="width:5.77604in;height:2.58099in" />

Se descarga el archivo **`ventas_2022.csv`** (`14,2 KB`) desde la barra de acciones del blob en Azure Portal para realizar una inspección local.

<img src="./imagenes/media/image32.png"
style="width:6.26772in;height:0.625in" />

Al abrir `ventas_2022.csv` en Excel (primeras 33 filas), se comprueba que la fila de cabecera (`venta_id,numero_factura,linea_factura,fecha_venta,cliente_id,nombre_cliente,...`) y las fechas del año `2022` (`2022-01-05T11:20:00` en adelante) se han preservado sin añadir ni eliminar columnas.

<img src="./imagenes/media/image49.png"
style="width:5.39063in;height:2.29236in" />

Desplazándose al tramo final del archivo (filas `54` a `61`, terminando en `V2022-0060,F-2022-0030,2`), se confirma que el CSV contiene exactamente **1 fila de cabecera y 60 registros de datos**.

<img src="./imagenes/media/image74.png"
style="width:1.96875in;height:1.70833in" />

---

## 9. Ejecución de Carga Histórica Puntual y Monitorización

### 9.1. Disparo Manual mediante Trigger Now

Al tratarse de una carga histórica puntual de ficheros estáticos, no es necesario programar un *trigger* diario. Desde el pipeline publicado `pl_blob_historico_to_adls_raw`, se lanza la ejecución bajo demanda mediante **`Add trigger → Trigger now`**.

<img src="./imagenes/media/image75.png"
style="width:3.09375in;height:1.36458in" />

La notificación de Data Factory Studio muestra inicialmente el estado **`Running`** (`Successfully running pl_blob_historico_to_adls_raw (Pipeline)`).

<img src="./imagenes/media/image57.png"
style="width:3.47917in;height:0.65625in" />

Tras completarse el movimiento de datos, la notificación actualiza su estado a **`Run Succeeded`** (`Successfully ran pl_blob_historico_to_adls_raw (Pipeline)`).

<img src="./imagenes/media/image56.png"
style="width:3.69792in;height:0.88542in" />

### 9.2. Seguimiento en Monitor y Análisis de Métricas

En **Monitor → Pipeline runs**, la pestaña **Triggered** registra la ejecución lanzada mediante *Trigger now* (`Manual trigger`) de `pl_blob_historico_to_adls_raw`, iniciada el `11/16/2026, 10:33:19 AM` y completada en `54s`.

<img src="./imagenes/media/image5.png"
style="width:6.26772in;height:2in" />

Por su parte, la pestaña **Debug** mantiene separado el registro histórico de la ejecución de prueba anterior (`52s`, estado **`Succeeded`**).

<img src="./imagenes/media/image33.png"
style="width:5.67188in;height:2.40254in" />

Al abrir la vista **Details** de la actividad `cp_ventas_historicas_to_raw` (`Activity run id: 1d6b0187-3d44-420e-bc63-cbdfc7574837`), se observa la arquitectura de transferencia (incluyendo el paso por staging intermedio en ADLS Gen2) y sus métricas:

- **Origen (`Azure Blob Storage`, `Germany West Central`):** `Data read: 43,444 KB` (`43.444 bytes`), `Files read: 3`, `Peak connections: 3`
- **Destino (`Azure Data Lake Storage Gen2`, `Germany West Central`):** Estado `Succeeded`
- **Rendimiento:** `Copy duration: 00:00:29`, `Throughput: 7,241 KB/s`, `Used DIUs: 4`, `Used parallel copies: 3` (desglose de primera etapa: `Queue: 00:00:09` y `Transfer: 00:00:03`)

<img src="./imagenes/media/image34.png"
style="width:5.10938in;height:5.63559in" />

Finalmente, el documento JSON de **Output** de la ejecución en **Monitor** ratifica la integridad completa de la ingesta (`dataRead: 43444`, `dataWritten: 43444`, `filesRead: 3`, `filesWritten: 3`, `copyDuration: 29`, `throughput: 7.241`, `usedParallelCopies: 3` y `totalBillableDuration: 0.2 DIUHours`):

```json
{
    "dataRead": 43444,
    "dataWritten": 43444,
    "filesRead": 3,
    "filesWritten": 3,
    "sourcePeakConnections": 3,
    "sinkPeakConnections": 3,
    "copyDuration": 29,
    "throughput": 7.241,
    "errors": [],
    "effectiveIntegrationRuntime": "AutoResolveIntegrationRuntime (Germany West Central);AutoResolveIntegrationRuntime (Germany West Central)",
    "usedDataIntegrationUnits": 4,
    "billingReference": {
        "activityType": "DataMovement",
        "billableDuration": [
            {
                "meterType": "AzureIR",
                "duration": 0.06666666666666667,
                "unit": "DIUHours"
            },
            {
                "meterType": "AzureIR",
                "duration": 0.06666666666666667,
                "unit": "DIUHours"
            },
            {
                "meterType": "AzureIR",
                "duration": 0.06666666666666667,
                "unit": "DIUHours"
            }
        ],
        "totalBillableDuration": [
            {
                "meterType": "AzureIR",
                "duration": 0.2,
                "unit": "DIUHours"
            }
        ]
    },
    "usedParallelCopies": 3
}
```

<img src="./imagenes/media/image54.png"
style="width:5.83854in;height:6.02281in" />
