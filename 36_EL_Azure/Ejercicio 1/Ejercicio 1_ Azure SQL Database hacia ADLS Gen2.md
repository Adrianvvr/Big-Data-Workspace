# Ejercicio 1: Ingesta de Datos desde Azure SQL Database hacia ADLS Gen2 mediante Azure Data Factory

## Introducción y Arquitectura de la Solución

En este documento se detalla la implementación de un flujo de ingesta **Extract-Load (EL)** en la nube de Microsoft Azure que extrae registros transaccionales de ventas desde una vista desnormalizada en **Azure SQL Database** (`sqldb-ventas`) y los almacena en la capa `raw` de **Azure Data Lake Storage Gen2** (`storageaccountpractica11`) en formato CSV. La orquestación del movimiento de datos se realiza mediante **Azure Data Factory V2** (`adf-practica11`), empleando autenticación basada en identidad administrada asignada por el sistema, parametrización dinámica de rutas por fecha de carga y automatización mediante un *trigger* programado diario.

---

## 1. Aprovisionamiento y Configuración de Azure SQL Database

### 1.1. Creación del Grupo de Recursos

Para aislar y organizar los recursos del laboratorio bajo la suscripción **Azure for Students**, se inicia la creación del grupo de recursos en el portal de Azure seleccionando una región europea disponible (`(Europe) Austria East` en la configuración inicial de red/SQL, consolidándose el despliegue final bajo el grupo de recursos **`rg-practica11`**).

<img src="./imagenes/media/image31.png"
style="width:6.26772in;height:2.94444in" />

### 1.2. Configuración de la Base de Datos SQL y Servidor Lógico

Dentro del asistente de creación de **Azure SQL Database**, se selecciona la modalidad **Free offer** para el entorno de laboratorio (coste estimado de `$0.00` en cómputo y almacenamiento hasta un límite de `32 GB`, con facturación por exceso deshabilitada). La base de datos se denomina **`sqldb-ventas`** y se vincula a un nuevo servidor lógico.

<img src="./imagenes/media/image55.png"
style="width:5.07813in;height:5.39867in" />

En el panel lateral de creación del servidor lógico se definen los parámetros de identidad y acceso del motor relacional:

- **Nombre del servidor:** `server-practica11` (`server-practica11.database.windows.net`)
- **Ubicación:** `(Europe) Austria East`
- **Método de autenticación:** `Use SQL authentication`
- **Usuario administrador:** `practica`

<img src="./imagenes/media/image19.png"
style="width:6.26772in;height:6.02778in" />

### 1.3. Despliegue de los Recursos SQL

Tras validar la configuración, se ejecuta el aprovisionamiento (`CreateSqlDatabase-1794737560749`) dentro del grupo de recursos **`rg-practica11`**, completándose sin errores.

<img src="./imagenes/media/image25.png"
style="width:4.15104in;height:2.75251in" />

Al expandir el detalle del despliegue se verifican los tres recursos generados: el servidor lógico (`Microsoft.Sql/servers`), la base de datos (`Microsoft.Sql/servers/databases`) y las reglas iniciales de firewall (`Microsoft.Sql/servers/firewallrules`).

<img src="./imagenes/media/image54.png"
style="width:6.26772in;height:1.40278in" />

### 1.4. Configuración de Red y Reglas de Firewall

Para habilitar la administración desde el cliente local y permitir la conectividad desde Azure Data Factory, se accede a la configuración del servidor lógico **`server-practica11`**.

<img src="./imagenes/media/image92.png"
style="width:2.30729in;height:0.7691in" />

En el apartado **Networking → Public access**, se establece el acceso a red pública en modo **`Selected networks`**, restringiendo las conexiones entrantes exclusivamente a las direcciones IP autorizadas y excepciones explícitas.

<img src="./imagenes/media/image56.png"
style="width:5.85938in;height:2.01477in" />

Dentro de **Firewall rules** y **Exceptions**, se añade la dirección IPv4 del equipo cliente mediante la regla **`ClientIPAddress_2026-11-15_11-18-8`** (`213.37.7.126`) y se marca la opción **`Allow Azure services and resources to access this server`** para autorizar el tráfico interno procedente de Azure Data Factory durante la práctica.

<img src="./imagenes/media/image64.png"
style="width:6.26772in;height:2.41667in" />

---

## 2. Creación y Validación del Modelo Relacional en Azure SQL

### 2.1. Conexión mediante Query Editor

A través de la herramienta **Query editor (preview)** integrada en la base de datos **`sqldb-ventas`** (`server-practica11`), se inicia sesión mediante **SQL authentication** con el usuario **`practica`**.

<img src="./imagenes/media/image30.png"
style="width:2.98209in;height:3.65104in" />

Como primera comprobación de conectividad, se ejecuta una consulta de contexto para verificar la base de datos activa y el inicio de sesión conectado:

```sql
SELECT
    DB_NAME() AS BaseDeDatos,
    ORIGINAL_LOGIN() AS UsuarioConectado;
```

La respuesta confirma la conexión sobre `sqldb-ventas` bajo la identidad `practica`.

<img src="./imagenes/media/image90.png"
style="width:4.31771in;height:2.33776in" />

### 2.2. Ejecución del Script DDL/DML y Creación de la Vista de Extracción

A continuación se ejecuta el script T-SQL completo de creación del modelo relacional en estrella y carga de datos de ejemplo. El script despliega:

- **Tablas en el esquema `dbo`:** `dbo.Clientes`, `dbo.Productos`, `dbo.Tiendas` y la tabla de hechos `dbo.Ventas` (con granularidad de línea de factura, claves foráneas, restricciones `CHECK`, índices de apoyo `IX_Ventas_*` y columnas calculadas persistidas `ImporteBruto`, `ImporteDescuento` e `ImporteNeto`).
- **Esquema de extracción `etl`:** contiene la vista **`etl.vw_ventas_extraccion`**, encargada de unir las ventas con sus dimensiones sin aplicar agregaciones ni reglas de negocio para facilitar una extracción limpia.

La ejecución finaliza con estado `Succeeded` (`0 sec 358 ms`), devolviendo las 30 filas de la vista ordenadas por `VentaId`.

<img src="./imagenes/media/image39.png"
style="width:5.0268in;height:3.72396in" />

### 2.3. Verificación de Objetos y Recuento de Registros

En el explorador de objetos del editor se confirma la presencia de las cuatro tablas bajo `dbo` y la vista `etl.vw_ventas_extraccion` bajo `etl`, mientras que la primera consulta de recuento valida la existencia de **`10` clientes** en `dbo.Clientes`.

<img src="./imagenes/media/image91.png"
style="width:1.96904in;height:4.60273in" /><img src="./imagenes/media/image27.png"
style="width:3.15058in;height:2.45313in" />

De forma equivalente, se valida el volumen de registros poblados en el resto de entidades del modelo: **`12` productos** en `dbo.Productos`, **`4` tiendas** en `dbo.Tiendas` y **`30` líneas de venta** en `dbo.Ventas`.

<img src="./imagenes/media/image61.png"
style="width:3.24479in;height:2.02304in" /><img src="./imagenes/media/image63.png"
style="width:3.56748in;height:2.31106in" /><img src="./imagenes/media/image6.png"
style="width:2.92188in;height:2.10085in" />

Mediante una consulta de muestreo (`SELECT TOP (10) * FROM etl.vw_ventas_extraccion;`) se verifica la correcta proyección de las columnas combinadas (identificadores de factura, fechas, datos de cliente, producto y tienda).

<img src="./imagenes/media/image18.png"
style="width:4.32813in;height:2.47321in" />

### 2.4. Validación de Integridad Relacional e Importes

Se comprueba que el recuento total de la vista `etl.vw_ventas_extraccion` devuelve exactamente **`30` filas** (`FilasVista`), garantizando una correspondencia 1:1 con `dbo.Ventas`. Asimismo, se ejecuta una consulta de control por categoría para auditar las ventas netas:

```sql
SELECT
    Categoria,
    SUM(ImporteNeto) AS VentasNetas
FROM etl.vw_ventas_extraccion
GROUP BY Categoria
ORDER BY VentasNetas DESC;
```

Los resultados muestran las 8 categorías encabezadas por `Informática` (`2994.35`), `Mobiliario` (`999.30`) y `Movilidad` (`778.05`).

<img src="./imagenes/media/image29.png"
style="width:2.23771in;height:2.40104in" /><img src="./imagenes/media/image89.png"
style="width:3.73438in;height:2.75426in" />

Seguidamente se valida la distribución de facturas únicas e importes netos por tienda y canal de venta:

```sql
SELECT
    NombreTienda,
    Canal,
    COUNT(DISTINCT NumeroFactura) AS NumeroFacturas,
    SUM(ImporteNeto) AS VentasNetas
FROM etl.vw_ventas_extraccion
GROUP BY
    NombreTienda,
    Canal
ORDER BY VentasNetas DESC;
```

Se confirma la integridad referencial en las 4 tiendas (`Madrid Centro`: `5` facturas / `2710.49`; `Barcelona Diagonal`: `5` / `1642.05`; `Tienda Online`: `6` / `1290.92`; `Valencia Centro`: `4` / `1019.25`).

<img src="./imagenes/media/image38.png"
style="width:5.69271in;height:2.26952in" />

Por último, se realiza el cruce por cliente para verificar que los 10 clientes registrados cuentan con 2 facturas cada uno y que las sumas de `ImporteNeto` son consistentes:

```sql
SELECT
    ClienteId,
    NombreCliente,
    COUNT(DISTINCT NumeroFactura) AS NumeroFacturas,
    SUM(ImporteNeto) AS VentasNetas
FROM etl.vw_ventas_extraccion
GROUP BY
    ClienteId,
    NombreCliente
ORDER BY VentasNetas DESC;
```

<img src="./imagenes/media/image22.png"
style="width:5.67188in;height:3.28818in" />

---

## 3. Despliegue y Estructura de Azure Data Lake Storage Gen2

### 3.1. Creación de la Cuenta de Almacenamiento

Desde la sección **Storage center** de Azure Portal se inicia el alta de la cuenta de almacenamiento que actuará como repositorio analítico destino.

<img src="./imagenes/media/image13.png"
style="width:5.35938in;height:3.87264in" />

En la pestaña **Basics** del asistente se establecen los parámetros principales de la cuenta:

- **Grupo de recursos:** `rg-practica11`
- **Nombre de la cuenta:** `storageaccountpractica11`
- **Región:** `(Europe) Germany West Central`
- **Servicio primario:** `Azure Blob Storage or Azure Data Lake Storage`
- **Rendimiento y redundancia:** `Standard` y `Locally redundant storage (LRS)`

<img src="./imagenes/media/image35.png"
style="width:4.97396in;height:6.38494in" />

En la pestaña **Advanced**, se habilita la opción **`Enable hierarchical namespace`**. Esta configuración resulta imprescindible para dotar a la cuenta de almacenamiento de capacidades nativas de **ADLS Gen2**, permitiendo gestionar directorios reales y particiones atómicas.

<img src="./imagenes/media/image34.png"
style="width:3.24479in;height:1.33719in" />

Tras confirmar la revisión, el despliegue (`storageaccountpractica11_1794738602336`) finaliza correctamente con estado `OK`.

<img src="./imagenes/media/image50.png"
style="width:4.45313in;height:3.0625in" />

### 3.2. Creación del Contenedor y Jerarquía de Directorios

Una vez aprovisionada la cuenta **`storageaccountpractica11`**, se accede al **Storage browser** y se selecciona el apartado **Blob containers**.

<img src="./imagenes/media/image4.png"
style="width:4.89063in;height:1.97412in" />

En la vista de contenedores (donde inicialmente solo aparece el contenedor de sistema `$logs`), se pulsa **`+ Add container`** para definir el espacio lógico del Data Lake.

<img src="./imagenes/media/image57.png"
style="width:5.99479in;height:1.96175in" />

Se crea el contenedor **`datalake`** con nivel de acceso **`Private (no anonymous access)`** y se accede a su interior.

<img src="./imagenes/media/image8.png"
style="width:3.37648in;height:6.77604in" /><img src="./imagenes/media/image76.png"
style="width:1.04167in;height:0.27083in" />

Dentro de `datalake`, se genera de forma manual la estructura base de aterrizaje mediante **Add directory**: primero la carpeta de capa cruda **`raw`** y, en su interior, la carpeta de dominio **`ventas`**.

<img src="./imagenes/media/image53.png"
style="width:3.07292in;height:1.44792in" /><img src="./imagenes/media/image48.png"
style="width:2.49479in;height:1.10138in" />

La ruta de directorios base queda verificada en la barra de navegación como `Blob containers > datalake > raw > ventas`, lista para recibir las subcarpetas particionadas por fecha desde el pipeline.

<img src="./imagenes/media/image86.png"
style="width:3.79167in;height:0.39583in" />

---

## 4. Creación de la Factoría de Datos (Azure Data Factory V2)

### 4.1. Configuración y Despliegue de Data Factory

Desde el servicio **Data factories** de Azure Portal se inicia el aprovisionamiento del motor de orquestación e ingesta mediante **`+ Create`**.

<img src="./imagenes/media/image16.png"
style="width:2.71354in;height:2.3094in" />

En la pestaña **Basics** se configura la nueva instancia con los siguientes valores:

- **Grupo de recursos:** `rg-practica11`
- **Nombre:** `adf-practica11`
- **Región:** `(Europe) Germany West Central` (misma región que ADLS Gen2 para minimizar latencia y costes de transferencia)
- **Versión:** `V2`

<img src="./imagenes/media/image84.png"
style="width:5.50521in;height:3.35616in" />

En el paso de **Review + create** se validan tanto los datos básicos como la configuración de red (`Connect via: Public endpoint`), dejando sin configurar un repositorio Git externo por tratarse de un laboratorio.

<img src="./imagenes/media/image49.png"
style="width:3.67188in;height:2.35589in" />

Completado el despliegue (`CreateDataFactory-20261115113834`), se accede al recurso **`adf-practica11`** y se inicia el entorno de desarrollo mediante el botón **`Launch studio`**.

<img src="./imagenes/media/image70.png"
style="width:3.42188in;height:2.74272in" /><img src="./imagenes/media/image82.png"
style="width:3.40104in;height:1.92159in" />

---

## 5. Configuración de Permisos (IAM) mediante Identidad Administrada

### 5.1. Asignación del Rol Storage Blob Data Contributor

Para evitar el almacenamiento de claves de cuenta (*Storage Account Keys*) o tokens SAS en Data Factory, se autoriza la identidad administrada de `adf-practica11` mediante **RBAC**. En el recurso **`storageaccountpractica11`**, se abre el menú **Access Control (IAM)** y se selecciona **Add → Add role assignment**.

<img src="./imagenes/media/image37.png"
style="width:5.77604in;height:1.71746in" />

En el catálogo de roles integrados (*BuiltInRole*), se selecciona **`Storage Blob Data Contributor`**, el cual otorga permisos de lectura, escritura y eliminación sobre los blobs y directorios del almacenamiento.

<img src="./imagenes/media/image2.png"
style="width:6.26772in;height:0.19444in" />

En la pestaña **Members**, se marca **Assign access to: `Managed identity`** y se selecciona la identidad administrada del recurso **`adf-practica11`** (`Data factory (V2)`).

<img src="./imagenes/media/image51.png"
style="width:6.26772in;height:3.02778in" />

Al completar **Review + assign**, el portal confirma la asignación mediante la notificación **`Added Role assignment`**: `adf-practica11` dispone ya del rol `Storage Blob Data Contributor` sobre `storageaccountpractica11`.

<img src="./imagenes/media/image3.png"
style="width:3.63542in;height:1.33333in" />

---

## 6. Configuración de Servicios Vinculados (Linked Services)

### 6.1. Linked Service de Azure SQL Database

De vuelta en la vista principal de **Azure Data Factory Studio** para **`adf-practica11`**, se accede al área de configuración de conexiones.

<img src="./imagenes/media/image23.png"
style="width:6.26772in;height:2.11111in" />

Dentro de **Manage → Connections → Linked services**, se abre el asistente de nueva conexión (**New**).

<img src="./imagenes/media/image42.png"
style="width:6.26772in;height:2.58333in" />

Se elige el conector **Azure SQL Database** y se crea el servicio vinculado **`ls_azure_sql_ventas`** con los siguientes parámetros:

- **Integration Runtime:** `AutoResolveIntegrationRuntime` (versión `2.0 (Recommended)`)
- **Account selection method:** `From Azure subscription`
- **Server name:** `server-practica11`
- **Database name:** `sqldb-ventas`
- **Authentication type:** `SQL authentication` (usuario **`practica`**)

<img src="./imagenes/media/image14.png"
style="width:2.125in;height:3.69792in" /><img src="./imagenes/media/image32.png"
style="width:3.41146in;height:4.49059in" />

Al ejecutar **Test connection**, Data Factory valida las reglas de firewall y las credenciales SQL devolviendo **`Connection successful`**, tras lo cual se guarda el servicio vinculado.

<img src="./imagenes/media/image28.png"
style="width:6.26772in;height:0.75in" />

### 6.2. Linked Service de Azure Data Lake Storage Gen2

Para el almacén de destino, se añade un nuevo Linked Service seleccionando el conector **Azure Data Lake Storage Gen2**.

<img src="./imagenes/media/image43.png"
style="width:2.57292in;height:3.73958in" />

El servicio se configura bajo el nombre **`ls_adls_gen2`** apuntando a **`storageaccountpractica11`**, estableciendo **`System-assigned managed identity`** como tipo de autenticación (identidad `adf-practica11`). La prueba de conectividad en modo **To linked service** finaliza con **`Connection successful`**.

<img src="./imagenes/media/image71.png"
style="width:5.27402in;height:7.57813in" />

Una vez creados los recursos de conexión, se ejecuta **Validate all** y **Publish all** en la barra superior de Data Factory Studio para persistir la configuración en el servicio.

<img src="./imagenes/media/image60.png"
style="width:4.82292in;height:0.64583in" />

La notificación **`Publishing completed / Successfully published`** confirma que tanto `ls_adls_gen2` como `ls_azure_sql_ventas` están publicados y operativos.

<img src="./imagenes/media/image12.png"
style="width:3.84896in;height:3.0202in" />

---

## 7. Diseño de Datasets de Origen y Destino

### 7.1. Dataset de Origen (Vista en Azure SQL Database)

Desde la pestaña de desarrollo **Author** (icono del lápiz en el panel lateral), se definen los conjuntos de datos que abstraen las estructuras de lectura y escritura.

<img src="./imagenes/media/image46.png"
style="width:1.32292in;height:0.4375in" />

En el panel **Factory Resources**, se pulsa el icono **`+`** y se selecciona la opción **Dataset**.

<img src="./imagenes/media/image1.png"
style="width:5.08333in;height:1.90625in" />

Se busca y selecciona el tipo de almacén **Azure SQL Database**.

<img src="./imagenes/media/image68.png"
style="width:2.05208in;height:2.89583in" />

En el cuadro **Set properties**, se parametriza el dataset de entrada:

- **Name:** `ds_sql_vw_ventas_extraccion`
- **Linked service:** `ls_azure_sql_ventas`
- **Table name:** `etl.vw_ventas_extraccion`
- **Import schema:** `From connection/store`

<img src="./imagenes/media/image20.png"
style="width:5.24479in;height:2.84433in" />

Mediante la funcionalidad **Preview data**, se verifica en tiempo de diseño que Data Factory lee correctamente las filas expuestas por la vista `etl.vw_ventas_extraccion` (`F-2026-0001`, `Ana López Martín`, etc.).

<img src="./imagenes/media/image52.png"
style="width:5.48438in;height:4.07228in" />

En la pestaña **Schema** se comprueba la importación automática de las columnas de la vista junto con sus tipos de datos SQL (`bigint`, `nvarchar`, `smallint`, `datetime2`, `int`, `char`, etc.).

<img src="./imagenes/media/image15.png"
style="width:2.27954in;height:4.31771in" />

Posteriormente se valida y publica el dataset `ds_sql_vw_ventas_extraccion`, confirmando la publicación satisfactoria en el entorno **Author**.

<img src="./imagenes/media/image72.png"
style="width:4.91146in;height:3.06762in" />

### 7.2. Dataset de Destino Parametrizado (CSV en ADLS Gen2)

Para el destino en el Data Lake se crea un nuevo dataset seleccionando el almacén **Azure Data Lake Storage Gen2** y el formato **`DelimitedText` (CSV)**.

<img src="./imagenes/media/image75.png"
style="width:2.13213in;height:3.38021in" /><img src="./imagenes/media/image41.png"
style="width:2.19792in;height:2.11458in" />

En **Set properties**, se nombra como **`ds_adls_raw_ventas_csv`**, vinculado a **`ls_adls_gen2`** y apuntando al sistema de archivos **`datalake`**. Se dejan vacíos el directorio y el nombre de archivo (al ser dinámicos), se habilita **`First row as header`** y se selecciona **`Import schema: None`** porque el fichero de destino aún no existe.

<img src="./imagenes/media/image67.png"
style="width:5.20313in;height:2.66206in" />

Al crearse el recurso, se muestra la pestaña **Connection** con la configuración de formato estándar (sin compresión, delimitador de columna por coma `,` y salto de línea predeterminado).

<img src="./imagenes/media/image78.png"
style="width:5.65104in;height:3.98014in" />

En la pestaña **Parameters** del dataset, se declaran dos parámetros de tipo `String` para permitir que el pipeline inyecte la ruta de partición y el nombre del archivo en cada ejecución:

- **`pDirectorio`** (`String`)
- **`pArchivo`** (`String`)

<img src="./imagenes/media/image87.png"
style="width:4.41146in;height:2.29204in" />

De regreso en la pestaña **Connection**, se enlazan dichos parámetros en el campo **File path** (`Directory: @dataset().pDirectorio` y `File name: @dataset().pArchivo`) manteniendo la codificación `UTF-8`, comillas dobles (`"`) y barra invertida (`\`) como carácter de escape.

<img src="./imagenes/media/image17.png"
style="width:4.26563in;height:2.67133in" />

Se confirma explícitamente que la casilla **`First row as header`** permanece marcada para que los archivos CSV generados incluyan la fila de cabeceras.

<img src="./imagenes/media/image77.png"
style="width:2.61458in;height:0.40625in" />

Finalmente, se valida y publica el dataset `ds_adls_raw_ventas_csv` mediante **Validate all → Publish all**.

<img src="./imagenes/media/image7.png"
style="width:5.23438in;height:1.42598in" />

---

## 8. Construcción y Ejecución del Pipeline de Ingesta

### 8.1. Creación del Pipeline y Actividad Copy Data

En **Author → Factory Resources**, se crea un nuevo pipeline mediante el menú **`+ → Pipeline`**.

<img src="./imagenes/media/image33.png"
style="width:4.79167in;height:0.70833in" />

El pipeline se nombra como **`pl_sql_ventas_to_adls_raw`**. Desde el catálogo de actividades (*Move and transform*), se arrastra al lienzo una actividad **Copy data** y se renombra en la pestaña **General** a **`cp_vw_ventas_to_raw`**.

<img src="./imagenes/media/image59.png"
style="width:6.26772in;height:2.08333in" />

### 8.2. Configuración de Origen (Source) y Expresiones Dinámicas de Destino (Sink)

En la pestaña **Source** de la actividad `cp_vw_ventas_to_raw`, se selecciona el dataset `ds_sql_vw_ventas_extraccion` en modo **`Query`**, ejecutando la siguiente sentencia SQL para extraer íntegramente la vista e incorporar la marca temporal UTC de extracción (`FechaExtraccionUtc`):

```sql
SELECT
    *,
    SYSUTCDATETIME() AS FechaExtraccionUtc
FROM etl.vw_ventas_extraccion;
```

Paralelamente, en el **Pipeline expression builder** de la pestaña **Sink**, se configuran las expresiones dinámicas que resuelven los parámetros de destino en tiempo de ejecución:

- **`pDirectorio`:** `@concat('raw/ventas/fecha_carga=', formatDateTime(utcNow(),'yyyy-MM-dd'))`
- **`pArchivo`:** `@concat('ventas_', formatDateTime(utcNow(),'yyyyMMdd_HHmmss'), '.csv')`

<img src="./imagenes/media/image40.png"
style="width:2.80924in;height:4.18229in" /><img src="./imagenes/media/image85.png"
style="width:5.92188in;height:2.42974in" />

En la pestaña **Sink** queda asociado el dataset **`ds_adls_raw_ventas_csv`** junto con los dos valores dinámicos asignados a `pDirectorio` y `pArchivo`.

<img src="./imagenes/media/image62.png"
style="width:4.76042in;height:1.875in" />

### 8.3. Importación y Verificación del Mapeo de Esquemas

En la pestaña **Mapping**, se prepara la importación de esquemas (**Import schemas**) para establecer la correspondencia exacta entre la consulta de origen y las columnas del archivo CSV de salida.

<img src="./imagenes/media/image36.png"
style="width:2.9375in;height:1.41667in" />

Al importar los esquemas se visualizan todas las columnas proyectadas desde SQL (`VentaId`, `NumeroFactura`, `LineaFactura`, `FechaVenta`, atributos de cliente, producto y tienda, importes y fechas) incluyendo explícitamente la columna calculada **`FechaExtraccionUtc`** (`datetime2`) al final del listado.

<img src="./imagenes/media/image58.png"
style="width:4.17962in;height:5.69648in" /><img src="./imagenes/media/image24.png"
style="width:5.04167in;height:0.375in" />

### 8.4. Prueba de Ejecución (Debug) y Publicación

Se lanza una ejecución de prueba mediante **Debug** sobre `pl_sql_ventas_to_adls_raw` (`Pipeline run ID: 746833e6-2881-4dab-a1b6-025c17ef9716`), pasando por el estado inicial **`Queued`** hasta completar con estado **`Succeeded`** en la pestaña **Output**.

<img src="./imagenes/media/image45.png"
style="width:4.16156in;height:4.04688in" /><img src="./imagenes/media/image66.png"
style="width:2.13542in;height:0.25in" />

Verificado el correcto funcionamiento del pipeline, se ejecuta **Validate all** (confirmando cero errores en la factoría) y **Publish all** para desplegar todos los artefactos en producción (**`Publishing completed / Successfully published`**).

<img src="./imagenes/media/image65.png"
style="width:2.52604in;height:1.84006in" /><img src="./imagenes/media/image44.png"
style="width:2.04167in;height:0.53125in" />

---

## 9. Verificación y Auditoría de Datos en ADLS Gen2

### 9.1. Localización del Archivo Particionado en el Data Lake

Para verificar la escritura física del archivo generado por Data Factory, se regresa a la cuenta de almacenamiento **`storageaccountpractica11`** en Azure Portal.

<img src="./imagenes/media/image81.png"
style="width:2.17708in;height:0.33333in" />

En el menú lateral **Data storage → Containers**, se abre el contenedor **`datalake`**.

<img src="./imagenes/media/image69.png"
style="width:4.13021in;height:2.41768in" />

Navegando por la ruta `datalake > raw > ventas`, se constata que el pipeline ha creado automáticamente la subcarpeta de partición **`fecha_carga=2026-11-15`** y depositado el archivo CSV **`ventas_20261115_113103.csv`** (`Last modified: 15/11/2026, 12:31:27`).

<img src="./imagenes/media/image11.png"
style="width:3.90104in;height:2.00075in" />

### 9.2. Inspección del Contenido y Conciliación de Datos

Al abrir el blob mediante la pestaña **Edit** del visor integrado de Azure Portal, se comprueba que la línea 1 contiene los encabezados de columna y que los registros se encuentran correctamente delimitados por comas y comillas dobles en los campos de texto.

<img src="./imagenes/media/image88.png"
style="width:4.48438in;height:3.09884in" />

Descargando el archivo CSV para su inspección tabular, se verifica en las primeras columnas (`VentaId` a `ProvinciaCliente`) que los identificadores coinciden con Azure SQL y que la codificación UTF-8 conserva adecuadamente los caracteres especiales y tildes.

<img src="./imagenes/media/image5.png"
style="width:5.75521in;height:2.99233in" />

En el bloque derecho de columnas se confirman los importes calculados (`ImporteBruto`, `ImporteDescuento`, `ImporteNeto`), `MetodoPago`, `EstadoVenta`, las fechas de auditoría (`FechaCreacion`, `FechaModificacion`) y el campo **`FechaExtraccionUtc`** (`2026-11-15 11:31:25.7532137`).

<img src="./imagenes/media/image83.png"
style="width:5.71354in;height:3.9767in" />

Al revisar el final del fichero (registros `VentaId` `16` al `30`, cerrando con la factura `F-2026-0020`), se concilia exactamente el volumen total: **1 fila de encabezados y 30 filas de datos**, idéntico al recuento de origen en `etl.vw_ventas_extraccion`.

<img src="./imagenes/media/image80.png"
style="width:3.3912in;height:5.83854in" />

---

## 10. Automatización mediante Trigger Programado y Monitorización

### 10.1. Creación y Publicación del Trigger Diario

Para automatizar la ejecución periódica del pipeline `pl_sql_ventas_to_adls_raw`, se selecciona **`Add trigger → New/Edit`** en la barra de herramientas del editor.

<img src="./imagenes/media/image26.png"
style="width:4.23958in;height:0.79167in" />

Se configura un disparador de tipo **`Schedule`** denominado **`trg_diario_ventas`** con los siguientes parámetros de planificación:

- **Start date:** `11/15/2026, 2:00:00 AM`
- **Time zone:** `Brussels, Copenhagen, Madrid, Paris (UTC+2)`
- **Recurrence:** `Every 1 Day(s)`

<img src="./imagenes/media/image21.png"
style="width:4.72396in;height:3.63321in" />

El panel **Publish all** muestra el único cambio pendiente (`Triggers → trg_diario_ventas`), procediéndose a su publicación para activar la programación.

<img src="./imagenes/media/image47.png"
style="width:2.26042in;height:2.01042in" />

En **Manage → Triggers** se comprueba que **`trg_diario_ventas`** (`Type: Schedule`) figura publicado y en estado **`Started`**.

<img src="./imagenes/media/image73.png"
style="width:3.99479in;height:2.68487in" />

### 10.2. Monitorización de Ejecuciones y Métricas de Rendimiento

En la sección **Monitor → Pipeline runs**, la pestaña **Triggered** centraliza el historial de ejecuciones lanzadas por disparadores (a diferencia de la pestaña *Debug*, reservada a pruebas en diseño).

<img src="./imagenes/media/image10.png"
style="width:5.78646in;height:2.13542in" />

En **Monitor → Trigger runs** se registra la activación correcta (**`Succeeded`**) del disparador `trg_diario_ventas` (`Schedule trigger`, `1` pipeline ejecutado).

<img src="./imagenes/media/image79.png"
style="width:6.26772in;height:0.56944in" />

Al inspeccionar el detalle de ejecución de la actividad **`cp_vw_ventas_to_raw`** (`Activity run id: ed3a6823-20d7-4e58-a06a-c49df2bd1628`), se obtienen las métricas completas de transferencia entre `Azure SQL Database` y `Azure Data Lake Storage Gen2` (ambos en `Germany West Central`):

- **Estado:** `Succeeded`
- **Registros leídos / escritos:** `Rows read: 30` / `Rows written: 30` (`Files written: 1`)
- **Volumen transferido:** `Data read: 14,096 KB` / `Data written: 11,313 KB`
- **Duración y rendimiento:** `Copy duration: 00:00:16` (`10 s` en cola y `4 s` en fase de transferencia), `Throughput: 4,699 KB/s`, `Used DIUs: 4` y `Used parallel copies: 1`

<img src="./imagenes/media/image74.png"
style="width:6.26772in;height:4.94444in" />

### 10.3. Verificación de Múltiples Ejecuciones en ADLS Gen2

Finalmente, al revisar de nuevo el directorio `datalake > raw > ventas > fecha_carga=2026-11-15` tras múltiples ejecuciones en la misma jornada, se observan tres archivos independientes (`ventas_20261115_113103.csv`, `ventas_20261115_114348.csv` y `ventas_20261115_114602.csv`), demostrando cómo la nomenclatura dinámica basada en *timestamp* (`yyyyMMdd_HHmmss`) preserva cada extracción histórica sin sobrescritura.

<img src="./imagenes/media/image9.png"
style="width:6.26772in;height:2.68056in" />
