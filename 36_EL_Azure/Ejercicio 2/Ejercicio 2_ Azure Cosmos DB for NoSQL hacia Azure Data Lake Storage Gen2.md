# Ejercicio 2: Ingesta de Datos Semiestructurados desde Azure Cosmos DB for NoSQL hacia ADLS Gen2

## Introducción y Arquitectura de la Solución

En esta memoria técnica se documenta la implementación de un flujo de ingesta **Extract-Load (EL)** en Microsoft Azure orientado a datos semiestructurados en formato JSON. La solución extrae eventos de navegación web desde **Azure Cosmos DB for NoSQL** (`cosmos-practica22`, base de datos `db-eventos`, contenedor `eventos`) mediante **Azure Data Factory V2** (`adf-practica22`) y los deposita en la capa `raw` de **Azure Data Lake Storage Gen2** (`storagepractica22`). Al utilizar el patrón `Set of objects` (*JSON Lines* / NDJSON) sin mapeo rígido de esquema y rutas parametrizadas por fecha de carga, la arquitectura conserva la heterogeneidad documental y garantiza una ingesta diaria automatizada mediante *triggers*.

---

## 1. Aprovisionamiento y Configuración de Azure Cosmos DB for NoSQL

### 1.1. Creación del Grupo de Recursos y Selección de API

Para encapsular todos los servicios de la práctica bajo la suscripción **Azure for Students**, se aprovisiona el grupo de recursos **`rg-practica2`** en la región **`(Europe) Germany West Central`**.

<img src="./imagenes/media/image27.png"
style="width:5.78646in;height:2.72021in" />

Desde el catálogo de recursos de Azure Portal se accede al servicio **Azure Cosmos DB** para iniciar la creación de una nueva cuenta mediante **`+ Create`**.

<img src="./imagenes/media/image52.png"
style="width:2.29167in;height:1.42708in" />

Entre las APIs multimodelo disponibles, se selecciona **`Azure Cosmos DB for NoSQL`**, la API nativa documental basada en JSON que habilita consultas mediante sintaxis SQL sobre documentos sin esquema fijo.

<img src="./imagenes/media/image66.png"
style="width:4.40625in;height:2.27083in" />

### 1.2. Configuración de la Cuenta Cosmos DB y Despliegue

En la pestaña **Basics** del asistente se definen los parámetros principales de la cuenta documental:

- **Workload Type:** `Learning`
- **Grupo de recursos:** `rg-practica2`
- **Nombre de la cuenta:** `cosmos-practica22`
- **Ubicación:** `(Europe) Germany West Central`
- **Availability Zones:** `Disable`
- **Capacity mode:** `Provisioned throughput` con **`Apply Free Tier Discount`** (`Apply`) y límite de rendimiento total activado (`Limit total account throughput`)

<img src="./imagenes/media/image3.png"
style="width:6.15104in;height:4.80692in" />

En la pestaña **Global distribution**, se mantienen desactivadas tanto la redundancia geográfica (**`Geo-Redundancy: Disable`**) como las escrituras multirregión (**`Multi-region Writes: Disable`**) al tratarse de un entorno de laboratorio.

<img src="./imagenes/media/image25.png"
style="width:6.26772in;height:1.375in" />

En el apartado **Networking**, se habilita la conectividad pública desde **`All networks`** para permitir tanto la gestión desde el navegador como la lectura desde Azure Data Factory, manteniendo **`TLS 1.2`** como protocolo mínimo de seguridad en tránsito.

<img src="./imagenes/media/image75.png"
style="width:6.26772in;height:1.81944in" />

En **Backup Policy**, se configura la política de copias de seguridad en modo **`Periodic`** con un intervalo de `240` minutos, retención de `8` horas (`2` copias retenidas) y redundancia local (**`Locally-redundant backup storage`**).

<img src="./imagenes/media/image69.png"
style="width:5.03646in;height:3.44688in" />

En la pestaña **Security**, se deja habilitada la autenticación basada en claves (**`Key-based Authentication: Enable`**) —necesaria para el acceso posterior desde el *Linked Service*— junto con cifrado en reposo gestionado por el servicio (**`Service-managed key`**).

<img src="./imagenes/media/image17.png"
style="width:5.04688in;height:3.29064in" />

Completada la revisión, se ejecuta el despliegue (`Microsoft.Azure.CosmosDB-20261115160431`) en `rg-practica2`, quedando aprovisionada la cuenta **`cosmos-practica22`** con estado `OK`.

<img src="./imagenes/media/image54.png"
style="width:5.70313in;height:2.32104in" />

---

## 2. Diseño del Contenedor, Ingesta de Documentos JSON y Consultas NoSQL

### 2.1. Creación de la Base de Datos y Contenedor

Dentro del recurso **`cosmos-practica22`**, se accede al **Data Explorer** y se abre el menú de creación **`+ New Container`**.

<img src="./imagenes/media/image55.png"
style="width:5.45313in;height:2.30988in" />

En el panel **New Container** se crea simultáneamente la base de datos lógica y la colección documental de eventos:

- **Database id:** `db-eventos` (*Crear nuevo*)
- **Container id:** `eventos`
- **Partition key:** `/usuario_id`
- **Container throughput:** `Manual` fijado en **`400 RU/s`**

<img src="./imagenes/media/image19.png"
style="width:3.67473in;height:6.38021in" />

En el árbol de exploración izquierdo del **Data Explorer** se verifica la jerarquía creada: base de datos **`db-eventos`** conteniendo el contenedor **`eventos`**.

<img src="./imagenes/media/image37.png"
style="width:5.72396in;height:1.94919in" />

### 2.2. Carga de Eventos Web Semiestructurados

Mediante la utilidad **Upload Items** del contenedor `eventos`, se importa el fichero fuente **`eventos_web.json`** con la colección de eventos de navegación de usuarios.

<img src="./imagenes/media/image76.png"
style="width:3.69792in;height:1.5in" />

Al inspeccionar la pestaña **Items** (`SELECT * FROM c`), se listan los documentos indexados junto con su clave de partición `usuario_id` (`u001`, `u002`, etc.). En el panel derecho se observa la estructura del documento **`evt-0001`** junto con los metadatos internos generados automáticamente por Cosmos DB (`_rid`, `_self`, `_etag`, `_attachments` y `_ts`):

```json
{
    "id": "evt-0001",
    "usuario_id": "u001",
    "evento": "page_view",
    "pagina": "/inicio",
    "fecha": "2024-01-10T09:58:12Z",
    "dispositivo": "desktop",
    "navegador": "Edge",
    "canal": "organico",
    "_rid": "Yv5MANRXTAsBAAAAAAAAAA==",
    "_self": "dbs/Yv5MAA==/colls/Yv5MANRXTAs=/docs/Yv5MAN...",
    "_etag": "\"130063b8-0000-1500-0000-6af9ccd20000\"",
    "_attachments": "attachments/",
    "_ts": 1794755794
}
```

<img src="./imagenes/media/image50.png"
style="width:5.01255in;height:4.76275in" />

### 2.3. Consultas de Exploración y Validación en Data Explorer

Para confirmar el volumen total de documentos cargados antes de diseñar la ingesta, se ejecuta una consulta de agregación escalar en **Data Explorer**:

```sql
SELECT VALUE COUNT(1)
FROM c
```

El resultado devuelve exactamente **`30` documentos** en el contenedor `eventos`.

<img src="./imagenes/media/image73.png"
style="width:2.90104in;height:2.1804in" />

Al ejecutar `SELECT * FROM c` (`1 - 30`), se aprecia la naturaleza semiestructurada de la colección: mientras `evt-0001` (`page_view`) registra únicamente atributos básicos de sesión, `evt-0002` (`click`) incorpora propiedades específicas como `"producto_id": "101"` y `"elemento": "boton_ver_detalle"`.

<img src="./imagenes/media/image49.png"
style="width:5.60938in;height:4.8919in" />

Para validar el rendimiento y el filtrado sobre la clave de partición `/usuario_id`, se consulta el recorrido completo del usuario `u001`:

```sql
SELECT *
FROM c
WHERE c.usuario_id = "u001"
```

La consulta retorna `4` documentos (`evt-0001` y `evt-0002` visibles en la parte superior del resultado).

<img src="./imagenes/media/image77.png"
style="width:5.74332in;height:5.04688in" />

En la continuación de los resultados para `u001` se observan `evt-0003` (`add_to_cart`, que añade `"producto_id": "101"` y `"cantidad": 1`) y `evt-0004` (`purchase` en `/checkout/confirmacion`, que introduce campos transaccionales propios de compra: `"pedido_id": "p-9001"`, `"importe": 79.9` y `"moneda": "EUR"`).

<img src="./imagenes/media/image34.png"
style="width:5.44271in;height:4.6923in" />

Seguidamente se valida una proyección selectiva de atributos (`id`, `usuario_id`, `pagina`, `fecha`, `producto_id`), recuperando los `6` eventos vinculados a interacción directa con ficha de producto (`evt-0002`, `evt-0007`, `evt-0013`, `evt-0016`, `evt-0020`, etc.).

<img src="./imagenes/media/image72.png"
style="width:3.36464in;height:4.00521in" />

A continuación se audita la distribución de tipos de eventos mediante agrupación:

```sql
SELECT
    c.evento,
    COUNT(1) AS numero_eventos
FROM c
GROUP BY c.evento
```

La consulta identifica `12` categorías distintas de eventos (`add_to_cart`: `3`, `chat_close`: `1`, `chat_open`: `1`, `click`: `6`, `error`: `1`, `login`: `3`, `logout`: `1`, `page_view`, etc.).

<img src="./imagenes/media/image78.png"
style="width:2.84476in;height:5.40104in" />

Para identificar documentos con atributos opcionales o estructuras anidadas heterogéneas, se emplea la función `IS_DEFINED()`:

```sql
SELECT
    c.id,
    c.evento,
    c.campania,
    c.error,
    c.contexto,
    c.importe
FROM c
WHERE
    IS_DEFINED(c.campania)
    OR IS_DEFINED(c.error)
    OR IS_DEFINED(c.contexto)
    OR IS_DEFINED(c.importe)
```

Se obtienen `7` documentos con esquema extendido, destacando `evt-0014` (`error`) que contiene el subdocumento JSON `"error": { "codigo": "JS-500", "mensaje": "No se pudo cargar la recomendacion" }`, o `evt-0005` y `evt-0015` con el atributo `campania`.

<img src="./imagenes/media/image74.png"
style="width:4.75325in;height:6.25521in" />

Finalmente, se ordenan todas las marcas temporales para comprobar el rango histórico completo de la muestra:

```sql
SELECT VALUE c.fecha
FROM c
WHERE IS_DEFINED(c.fecha)
ORDER BY c.fecha ASC
```

Los `30` registros cubren el intervalo comprendido entre `2024-01-10T09:58:12Z` y `2024-01-12T20:11:02Z`.

<img src="./imagenes/media/image38.png"
style="width:3.92621in;height:6.54688in" />

---

## 3. Aprovisionamiento y Estructura de Azure Data Lake Storage Gen2

### 3.1. Creación de la Cuenta de Almacenamiento

Desde **Storage center | Blob Storage** en Azure Portal se inicia la creación de la cuenta de almacenamiento destino (`+ Create`).

<img src="./imagenes/media/image79.png"
style="width:4.79167in;height:2.30208in" />

En la pestaña **Basics** se configuran los parámetros base de la cuenta:

- **Grupo de recursos:** `rg-practica2`
- **Nombre de la cuenta:** `storagepractica22`
- **Región:** `(Europe) Germany West Central`
- **Servicio primario:** `Azure Blob Storage or Azure Data Lake Storage`
- **Rendimiento y redundancia:** `Standard` y `Locally redundant storage (LRS)`

<img src="./imagenes/media/image18.png"
style="width:4.90702in;height:5.64063in" />

En la pestaña **Advanced**, se activa **`Enable hierarchical namespace`** dentro de *Azure Blob Storage*, habilitando la gestión jerárquica de directorios propia de **ADLS Gen2**.

<img src="./imagenes/media/image28.png"
style="width:3.875in;height:1.60417in" />

Finalizado el despliegue (`storagepractica22_1794756900509`) con estado `OK`, la cuenta queda lista para configurar su estructura interna.

<img src="./imagenes/media/image51.png"
style="width:5.47396in;height:3.30074in" />

### 3.2. Creación del Contenedor y Directorios de Aterrizaje

Dentro de **`storagepractica22 | Storage browser`**, se selecciona **Blob containers** y se pulsa **`+ Add container`**.

<img src="./imagenes/media/image16.png"
style="width:6.26772in;height:1.63889in" />

Se define el contenedor **`datalake`** con nivel de acceso privado (**`Private (no anonymous access)`**).

<img src="./imagenes/media/image30.png"
style="width:4.21354in;height:3.20617in" />

Una vez creado, el contenedor **`datalake`** aparece disponible en el listado del Storage browser.

<img src="./imagenes/media/image1.png"
style="width:1.57292in;height:0.36458in" />

Mediante **Add Directory**, se crea de forma jerárquica el directorio raíz de la capa cruda **`raw`** y, dentro de este, el subdirectorio de dominio **`eventos`**.

<img src="./imagenes/media/image46.png"
style="width:2.65104in;height:1.19471in" /><img src="./imagenes/media/image24.png"
style="width:2.66333in;height:1.20313in" />

La barra de ruta confirma la estructura base generada: `Blob containers > datalake > raw > eventos`.

<img src="./imagenes/media/image41.png"
style="width:4.01042in;height:0.38542in" />

---

## 4. Aprovisionamiento de Azure Data Factory y Control de Acceso (IAM)

### 4.1. Creación de la Factoría de Datos

Desde el panel de **Data factories** en Azure Portal se inicia la creación del servicio de orquestación (`+ Create`).

<img src="./imagenes/media/image68.png"
style="width:4.05208in;height:3.22917in" />

En la pestaña **Basics** se establecen los parámetros de la factoría:

- **Grupo de recursos:** `rg-practica2`
- **Nombre:** `adf-practica22`
- **Región:** `(Europe) Germany West Central` (misma región que Cosmos DB y ADLS Gen2)
- **Versión:** `V2`

<img src="./imagenes/media/image2.png"
style="width:5.38021in;height:3.36933in" />

El despliegue (`CreateDataFactory-20261115164136`) finaliza con estado `OK`, quedando disponible el recurso **`adf-practica22`**.

<img src="./imagenes/media/image23.png"
style="width:5.40104in;height:2.26987in" /><img src="./imagenes/media/image44.png"
style="width:1.59375in;height:0.33854in" />

### 4.2. Lanzamiento de ADF Studio y Asignación de Rol RBAC en ADLS Gen2

Desde el recurso de Data Factory se inicia **Azure Data Factory Studio** mediante **`Launch studio`**, y paralelamente en Azure Portal se accede al panel **Access Control (IAM)** de la cuenta **`storagepractica22`**.

<img src="./imagenes/media/image7.png"
style="width:2.96354in;height:1.59351in" /><img src="./imagenes/media/image61.png"
style="width:5.64063in;height:0.72752in" />

En el asistente **Add role assignment**, se busca y selecciona el rol integrado **`Storage Blob Data Contributor`**, necesario para habilitar operaciones de lectura, escritura y borrado sobre contenedores y archivos del Data Lake.

<img src="./imagenes/media/image64.png"
style="width:6.02604in;height:1.09109in" />

En la pestaña **Members**, se selecciona **Assign access to: `Managed identity`** y se vincula la identidad administrada de la factoría **`adf-practica22`** (`Data factory (V2)`).

<img src="./imagenes/media/image53.png"
style="width:6.26772in;height:2.30556in" />

La notificación del portal confirma que **`adf-practica22`** ha recibido el rol **`Storage Blob Data Contributor`** sobre **`storagepractica22`**.

<img src="./imagenes/media/image59.png"
style="width:3.57292in;height:0.8125in" />

---

## 5. Configuración de Servicios Vinculados (Linked Services)

### 5.1. Linked Service de Origen (Azure Cosmos DB for NoSQL)

En **Azure Data Factory Studio**, dentro de **Manage → Connections → Linked services**, se abre el panel **New linked service** y se selecciona el conector **`Azure Cosmos DB for NoSQL`**.

<img src="./imagenes/media/image63.png"
style="width:5.55729in;height:2.74172in" />

En Azure Portal se verifica el apartado **Settings → Keys** de **`cosmos-practica22`** (`URI: https://cosmos-practica22.documents.azure.com:443/`), donde se encuentran disponibles las claves y cadenas de conexión de lectura/escritura (**Read-write Keys**).

<img src="./imagenes/media/image71.png"
style="width:5.53646in;height:3.67871in" />

Se configura el servicio vinculado **`CosmosDbNoSql1`** con los siguientes parámetros:

- **Integration runtime:** `AutoResolveIntegrationRuntime`
- **Authentication type:** `Account key` (mediante `Connection string`)
- **Account selection method:** `From Azure subscription` (`Azure for Students`)
- **Azure Cosmos DB account name:** `cosmos-practica22`
- **Database name:** `db-eventos`

La prueba de conectividad devuelve **`Connection successful`**.

<img src="./imagenes/media/image29.png"
style="width:5.03378in;height:7.28646in" />

Tras crear el conector, **`CosmosDbNoSql1`** queda registrado en el listado de *Linked services*.

<img src="./imagenes/media/image10.png"
style="width:3.0625in;height:0.70833in" />

### 5.2. Linked Service de Destino (ADLS Gen2) y Validación

A continuación se selecciona el conector **`Azure Data Lake Storage Gen2`** y se configura el servicio vinculado **`ls_adls_practica2`** apuntando a la cuenta **`storagepractica22`** mediante `AutoResolveIntegrationRuntime` y autenticación `Account key` (validación en modo **To linked service** con resultado **`Connection successful`**).

<img src="./imagenes/media/image36.png"
style="width:1.77028in;height:2.44271in" /><img src="./imagenes/media/image11.png"
style="width:4.07074in;height:5.59896in" />

Al ejecutar **Validate all** en la barra superior de Data Factory Studio (instancia `adf-practica2` / `adf-practica22`), se confirma que la factoría carece de errores de validación (**`Your factory has been validated. No errors were found.`**).

<img src="./imagenes/media/image31.png"
style="width:3.04167in;height:2.01042in" />

---

## 6. Creación y Parametrización de Datasets (Cosmos DB y ADLS Gen2)

### 6.1. Dataset de Origen NoSQL

En el espacio de trabajo **Author → Factory Resources → Datasets**, se inicia la creación de un nuevo dataset seleccionando el almacén **`Azure Cosmos DB for NoSQL`**.

<img src="./imagenes/media/image45.png"
style="width:5.75521in;height:2.24663in" />

En la ventana **Set properties**, se nombra el dataset como **`CosmosDbNoSqlContainer1`**, asociado al servicio vinculado **`CosmosDbNoSql1`** y al contenedor **`eventos`**, seleccionando **`Import schema: None`** para no imponer un esquema rígido sobre documentos JSON polimórficos.

<img src="./imagenes/media/image42.png"
style="width:5.83854in;height:2.89987in" />

Mediante la opción **Preview data**, se verifica la lectura directa de los documentos JSON desde el contenedor `eventos` (`evt-0001`, `evt-0002`, etc., junto con las propiedades del sistema de Cosmos DB).

<img src="./imagenes/media/image14.png"
style="width:5.43229in;height:4.62016in" />

En la pestaña **Connection** del dataset se comprueba nuevamente la conectividad exitosa (**`Connection successful`**) y se publican los cambios pendientes (**`Publishing completed / Successfully published`**).

<img src="./imagenes/media/image39.png"
style="width:3.80802in;height:4.83854in" /><img src="./imagenes/media/image21.png"
style="width:2.10417in;height:0.69792in" />

### 6.2. Dataset de Destino JSON Parametrizado

Para modelar el destino en ADLS Gen2, se añade un segundo dataset eligiendo el conector **`Azure Data Lake Storage Gen2`**.

<img src="./imagenes/media/image57.png"
style="width:5.31771in;height:1.48272in" />

En la pantalla **Select format**, se elige **`JSON`** para preservar íntegramente la estructura documental y los subobjetos anidados del origen NoSQL.

<img src="./imagenes/media/image40.png"
style="width:5.44333in;height:5.92565in" />

En **Set properties**, se nombra el dataset como **`ds_adls_raw_eventos_json`**, vinculado a **`ls_adls_practica2`** y al contenedor **`datalake`**, dejando inicialmente vacíos el directorio y el nombre de archivo.

<img src="./imagenes/media/image12.png"
style="width:5.57813in;height:2.6686in" />

En la pestaña **Parameters** del dataset se definen dos parámetros de tipo `String` para construir dinámicamente la ruta de almacenamiento desde el pipeline:

- **`pDirectorio`** (`String`)
- **`pArchivo`** (`String`)

<img src="./imagenes/media/image13.png"
style="width:5.55729in;height:1.63395in" />

De vuelta en la pestaña **Connection**, se referencian ambos parámetros en el apartado **File path** sobre el contenedor `datalake`:

- **Directory:** `@dataset().pDirectorio`
- **File name:** `@dataset().pArchivo`

<img src="./imagenes/media/image62.png"
style="width:6.26772in;height:0.59722in" />

---

## 7. Construcción y Ejecución del Pipeline de Ingesta NoSQL

### 7.1. Creación del Pipeline y Configuración de Origen/Destino

Una vez publicados los datasets (**`Publishing completed / Successfully published`**), se crea el pipeline **`pl_cosmos_eventos_to_adls_raw`** dentro de **Author → Pipelines**.

<img src="./imagenes/media/image35.png"
style="width:2.01042in;height:0.57292in" /><img src="./imagenes/media/image43.png"
style="width:3.07292in;height:0.66667in" />

En el lienzo de diseño de `pl_cosmos_eventos_to_adls_raw`, se añade desde la categoría *Move and transform* una actividad **Copy data** y se renombra como **`cp_eventos_to_raw`**.

<img src="./imagenes/media/image8.png"
style="width:6.26772in;height:2.34722in" />

En la pestaña **Source** de la actividad `cp_eventos_to_raw`, se selecciona el dataset de entrada **`CosmosDbNoSqlContainer1`**.

<img src="./imagenes/media/image5.png"
style="width:4.51042in;height:1.15625in" />

Desde el mismo panel **Source** se ejecuta **Preview data** sobre el objeto `eventos` (`CosmosDbNoSql1`) para corroborar el acceso a los documentos JSON antes de configurar el destino.

<img src="./imagenes/media/image6.png"
style="width:5.40104in;height:4.54926in" />

En la pestaña **Sink**, se asigna **`ds_adls_raw_eventos_json`** como dataset de destino, quedando expuestos los parámetros **`pDirectorio`** y **`pArchivo`** en la tabla *Dataset properties*.

<img src="./imagenes/media/image4.png"
style="width:4.9375in;height:2.40625in" />

En ambos parámetros se inyectan expresiones dinámicas basadas en la fecha y hora UTC de ejecución (`utcNow()`) para particionar la zona `raw` por día de carga y evitar colisiones de nombres:

```text
pDirectorio: @concat('raw/eventos/fecha_carga=', formatDateTime(utcNow(), 'yyyy-MM-dd'))
pArchivo:    @concat('eventos_', formatDateTime(utcNow(), 'yyyyMMdd_HHmmss'), '.json')
```

<img src="./imagenes/media/image47.png"
style="width:4.28125in;height:1.30208in" />

### 7.2. Preservación de Esquema Semiestructurado, Patrón de Archivo y Ejecución

En la pestaña **Mapping**, la tabla de mapeo de columnas se deja **intencionadamente vacía** (sin importar esquema). Al trabajar con orígenes NoSQL semiestructurados, omitir el mapeo evita el aplanamiento o descarte de propiedades opcionales (como `campania`, `importe` o el objeto anidado `error`), copiando cada documento JSON completo.

<img src="./imagenes/media/image33.png"
style="width:5.38021in;height:1.88575in" />

En la configuración avanzada de **Sink**, se establece **`File pattern: Set of objects`**, generando un archivo en formato *JSON Lines* (NDJSON) donde cada documento ocupa una línea independiente.

<img src="./imagenes/media/image32.png"
style="width:5.21875in;height:0.54167in" />

Al pulsar **Validate**, Data Factory confirma que la definición del pipeline es válida (`Your pipeline has been validated. No errors were found.`).

<img src="./imagenes/media/image48.png"
style="width:2.52604in;height:1.60254in" />

Se ejecuta una prueba interactiva mediante **Debug** (`Pipeline run ID: 4196311f-dfde-407c-bdbb-b31a346b60d8`). La actividad `cp_eventos_to_raw` finaliza en `18s` con estado **`Succeeded`**.

<img src="./imagenes/media/image67.png"
style="width:5.11955in;height:5.44271in" />

Al abrir la ventana **Details** de la ejecución (`Activity run id: f126e39b-f422-4299-9d99-b8628ba5389c`), se verifican las métricas de transferencia entre `Azure Cosmos DB for NoSQL` y `Azure Data Lake Storage Gen2`:

- **Estado:** `Succeeded`
- **Documentos leídos / escritos:** `Rows read: 30` / `Rows written: 30` (`Files written: 1`)
- **Volumen de datos:** `Data read: 18,351 KB` / `Data written: 12,537 KB`
- **Duración y rendimiento:** `Copy duration: 00:00:14` (`8 s` en cola y `4 s` en transferencia), `Throughput: 4,588 KB/s`, `Used DIUs: 4` y `Used parallel copies: 1`

<img src="./imagenes/media/image20.png"
style="width:4.82813in;height:3.80957in" />

Validada la ejecución en modo depuración, se publican todos los cambios en el servicio (**`Publishing completed / Successfully published`**).

<img src="./imagenes/media/image65.png"
style="width:2.30208in;height:0.65625in" />

---

## 8. Verificación y Auditoría de los Archivos JSON en ADLS Gen2

Accediendo al **Storage browser** de **`storagepractica22`** en la ruta `Blob containers > datalake > raw > eventos > fecha_carga=2026-11-15`, se comprueba la generación automática de la carpeta particionada por fecha junto con los ficheros resultantes de las ejecuciones (`eventos_20261115_162313.json` y `eventos_20261115_162517.json`, ambos en nivel `Hot`).

<img src="./imagenes/media/image58.png"
style="width:6.26772in;height:2.38889in" />

Al abrir el blob `raw/eventos/fecha_carga=2026-11-15/eventos_20261115_162313.json` en la pestaña **Edit**, se constata que contiene exactamente **30 líneas** (desde `"id":"evt-0001"` hasta `"id":"evt-0030"`), cada una correspondiente a un objeto JSON completo en formato *JSON Lines* (`Set of objects`) sin pérdida de atributos.

<img src="./imagenes/media/image60.png"
style="width:6.26772in;height:4.52778in" />

---

## 9. Automatización mediante Trigger Programado y Monitorización

Para automatizar la carga periódica del pipeline `pl_cosmos_eventos_to_adls_raw`, se crea un disparador de tipo **`Schedule`** denominado **`trg_diario_eventos`** con los siguientes parámetros:

- **Start date:** `11/15/2026, 4:41:26 PM`
- **Time zone:** `Brussels, Copenhagen, Madrid, Paris (UTC+2)`
- **Recurrence:** `Every 1 Day(s)` (`Schedule execution times: 16:41`)
- **Start trigger on creation:** Activado

<img src="./imagenes/media/image9.png"
style="width:6.26772in;height:5.22222in" />

Tras publicar el disparador, se verifica en **Manage → Triggers** que **`trg_diario_eventos`** (`Type: Schedule`, `Related: 1`) se encuentra activo en estado **`Started`**.

<img src="./imagenes/media/image56.png"
style="width:6.26772in;height:2.22222in" />

En **Monitor → Pipeline runs** (pestaña **Triggered**), se valida que la ejecución disparada de **`pl_cosmos_eventos_to_adls_raw`** (`11/15/2026, 5:45:51 PM`) ha finalizado con estado **`Succeeded`**.

<img src="./imagenes/media/image15.png"
style="width:4.99479in;height:2.6401in" /><img src="./imagenes/media/image26.png"
style="width:1.29167in;height:0.75in" />

Por último, el desglose visual de la actividad Copy se contrasta con el objeto JSON de salida (`Output`) de la ejecución (`dataRead: 18351`, `dataWritten: 12537`, `filesWritten: 1`, `rowsRead: 30`, `rowsCopied: 30`, `copyDuration: 14`), confirmando la conciliación exacta entre origen y destino:

```json
{
    "dataRead": 18351,
    "dataWritten": 12537,
    "filesWritten": 1,
    "sourcePeakConnections": 1,
    "sinkPeakConnections": 1,
    "rowsRead": 30,
    "rowsCopied": 30,
    "copyDuration": 14
}
```

<img src="./imagenes/media/image22.png"
style="width:6.26772in;height:4.97222in" /><img src="./imagenes/media/image70.png"
style="width:2.16667in;height:1.73958in" />

---

## 10. Actividad Complementaria: Linked Service vs. Managed Identity

### ¿Cuál es la diferencia entre Linked Service y Managed Identity?

Aunque ambos conceptos intervienen al conectar Azure Data Factory con otros servicios, cumplen funciones distintas dentro de la arquitectura:

- **Linked Service:** Es el **recurso de conexión lógico** definido dentro de Azure Data Factory que especifica *a qué servicio o almacén externo conectarse* (por ejemplo, la cadena/servidor de `sqldb-ventas`, la cuenta `cosmos-practica22` o el Storage Account `storagepractica22`) y *qué método de autenticación utilizar* para establecer la comunicación.
- **Managed Identity:** Es una **identidad propia asignada en Microsoft Entra ID** al recurso de Azure Data Factory (por ejemplo, `adf-practica11` o `adf-practica22`). Permite otorgarle permisos RBAC directamente sobre otros recursos de Azure (como asignar el rol `Storage Blob Data Contributor` en `storagepractica22`) para autenticarse sin almacenar usuarios, contraseñas, tokens SAS ni claves de acceso en la configuración.

### ¿En qué casos se aplica una u otra?

No son excluyentes, sino complementarias: **todo origen o destino en Data Factory necesita un *Linked Service***, mientras que la **Managed Identity** actúa como el mecanismo de autenticación recomendado dentro de ese *Linked Service* siempre que el servicio destino lo soporte:

- **Linked Service con *Managed Identity*:** Se aplica de forma preferente en servicios de Azure compatibles con autenticación mediante Microsoft Entra ID (como **ADLS Gen2**, **Azure Blob Storage**, **Azure SQL Database** o **Azure Key Vault**) para eliminar credenciales estáticas y centralizar el control de acceso mediante IAM/RBAC.
- **Linked Service con otros métodos de autenticación (*Account Key*, *SQL Authentication*, *Service Principal*, etc.):** Se utiliza cuando el conector o entorno de laboratorio requiere credenciales explícitas (por ejemplo, el acceso inicial a `sqldb-ventas` mediante usuario SQL `practica`, la conexión por `Account key` en `CosmosDbNoSql1` / `ls_adls_practica2`, o integraciones con sistemas externos/on-premises fuera de Microsoft Entra ID).
