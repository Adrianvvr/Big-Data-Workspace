**[Fundamentos de datos y servicios de Azure para Datos]{.underline}**

### Ejercicio 1 --- Clasifica las fuentes

Clasifica cada fuente como estructurada, semiestructurada o no
estructurada y justifica tu respuesta:

1.  Exportación diaria del ERP de compras en CSV.

> Semiestructurada. Los datos están organizados en un formato tabular
> mediante separadores (comas o puntos y comas), pero el archivo en sí
> no contiene un esquema estricto de tipos de datos

2.  Lecturas de temperatura de las cámaras frigoríficas enviadas cada 30
    segundos en JSON.

> Semiestructurada. El formato JSON utiliza etiquetas (pares
> clave-valor) para organizar los datos de manera jerárquica.

3.  Grabaciones MP3 del servicio de atención al cliente.

> No estructurada.Es un archivo de audio. Carece de un modelo de datos
> predefinido, filas o columnas.

4.  Tabla Empleados de la base de datos de RR. HH.

> Estructurada. Reside en una base de datos relacional. Tiene un esquema
> fijo, predefinido y altamente organizado en filas y columnas, con
> tipos de datos .

5.  Logs de acceso de la tienda online.

> Semiestructurada. Aunque los logs son archivos de texto, siguen un
> patrón consistente.

6.  Fotografías de los lineales tomadas por los reponedores.

> No estructurada. Son archivos de imagen compuestos por píxeles y datos
> binarios. No tienen una estructura interna.

### Ejercicio 2 --- Elige el formato

Para cada escenario de Grupo Alimenta, elige el formato más adecuado y
justifica la decisión:

1.  Un proveedor pequeño nos envía cada semana su tarifa de precios y
    solo sabe trabajar con Excel.

> CSV o XLSX. Se debe adaptar a la madurez tecnológica del proveedor. Es
> preferible solicitarle que guarde el archivo como CSV (por ser texto
> plano y más ligero), pero los pipelines modernos de datos pueden
> ingerir directamente XLSX en la capa de entrada.

2.  Almacenar 5 años de líneas de ticket para que los analistas estudien
    la estacionalidad de ventas por familia de producto.

> Parquet. Es un formato columnar altamente optimizado para cargas de
> trabajo analíticas (OLAP). Como los analistas no necesitan leer todas
> las columnas del ticket, sino solo fechas, familias y ventas, Parquet
> permite leer únicamente esas columnas.

3.  Tabla de socios de fidelización que se actualiza a diario y sobre la
    que el delegado de protección de datos exige poder ver cómo estaba
    hace un mes.

> Delta (Delta Lake) o Apache Iceberg. Este formato añade una capa
> transaccional (ACID) sobre los archivos Parquet. Es la elección
> perfecta por dos motivos: soporta operaciones DML (inserciones,
> actualizaciones y borrados diarios) y cuenta con la característica de
> *Time Travel* (viaje en el tiempo). Esto permite consultar el estado
> exacto de la tabla en una fecha concreta cumpliendo con los requisitos
> de protección de datos.

4.  Flujo continuo de lecturas de temperatura de las cámaras
    frigoríficas.

> JSON o Avro. Al tratarse de telemetría IoT y datos en *streaming*, se
> necesita un formato que procese bien la llegada de eventos
> individuales. JSON es el estándar más universal y flexible para enviar
> estas cargas útiles.

5.  Recepción de pedidos de compra con un gran proveedor que usa EDI.

> XML o JSON. EDI (como EDIFACT o ANSI X12) es un estándar de
> comunicación B2B estricto. Sin embargo, para su procesamiento y
> almacenamiento en sistemas modernos, estos mensajes jerárquicos y
> complejos suelen parsearse o traducirse automáticamente a XML o JSON.
> Estos formatos mantienen la estructura anidada del pedido.

### Ejercicio 3 --- OLTP u OLAP

Indica si cada necesidad corresponde a un sistema transaccional o
analítico:

1.  Aplicar un cupón de descuento en la caja.

> Sistema transaccional (OLTP). **:** Es una operación operativa en
> tiempo real que requiere alta velocidad, afecta a una sola
> transacción.

2.  Calcular la evolución de las ventas de productos ecológicos en los
    últimos 3 años.

> Sistema analítico (OLAP). Implica leer, agregar y procesar grandes
> volúmenes de datos históricos

3.  Consultar si queda aceite de oliva en la tienda de Valencia ahora
    mismo.

> Sistema transaccional (OLTP). Es una consulta puntual sobre el estado
> actual y exacto de la base de datos (inventario en vivo). Afecta a un
> registro específico y requiere una respuesta instantánea.

4.  Detectar qué tiendas tienen más roturas de stock los lunes.

> Sistema analítico (OLAP). Requiere cruzar el histórico de inventario y
> ventas, agrupar la información por día de la semana y por tienda, y
> buscar patrones de comportamiento a lo largo del tiempo.

5.  Actualizar la dirección de entrega de un pedido online en curso.

> Sistema transaccional (OLTP). Es una operación clásica de
> actualización de un único registro (UPDATE) que refleja un cambio
> operativo del día a día.

### Ejercicio 4 --- ¿Qué rol es responsable?

1.  El informe de ventas lleva dos días sin actualizarse porque ha
    fallado la carga nocturna.

> Ingeniero de Datos

2.  Hay que restaurar la base de datos de la tienda online tras un
    borrado accidental.

> Administrador de Bases de Datos

3.  La Dirección quiere un nuevo gráfico de margen por familia de
    producto en el cuadro de mando.

> Analista de Datos

4.  Atención al cliente quiere un asistente que responda \"¿cuándo llega
    mi pedido?\".

> Científico de Datos

5.  Hay que enmascarar los teléfonos de los socios antes de que lleguen
    a la capa analítica.

> Ingeniero de Datos

6.  Marketing quiere saber qué socios tienen mayor probabilidad de dejar
    de comprar en los próximos 3 meses.

> Científico de Datos

7.  Se debe decidir si la plataforma se construye en Fabric, en
    Databricks o combinando ambos.

> Arquitecto de Datos

8.  Dos departamentos presentan en el comité cifras distintas de \"venta
    neta\" para el mismo mes.

> Analytics Engineer

**Investiga y arma un diagrama de arquitectura de capas con distintas
tecnologías:**

![](./imagenes/media/image1.png){width="7.160863954505687in"
height="4.119792213473316in"}

### Caso práctico --- Plataforma de datos de Grupo Alimenta 

  ---------------------- -------------------- ------------------------------- --------------------------------
  **Fuente**             **Tecnología**       **Tipo de dato**                **Naturaleza (Carga)**
  **TPV / ERP**          Azure SQL Database   Estructurado                    OLTP (Transaccional)
  **App Fidelización**   Azure Cosmos DB      Semiestructurado (JSON)         OLTP (NoSQL)
  **Sensores Cámaras**   Dispositivos IoT     Semiestructurado                Stream (Flujo continuo)
  **Tarifas**            CSV por SFTP         Semiestructurado/Estructurado   Fichero (Lotes/Batch)
  **Facturas**           PDF escaneados       No estructurado                 Fichero (Imágenes/Texto libre)
  **Meteorología**       API pública          Semiestructurado (JSON)         Fichero/Petición puntual
  ---------------------- -------------------- ------------------------------- --------------------------------

**Arquitectura (Microsoft Fabric)**

- **Ingesta:** Data Factory y Eventstream para extraer datos.

- **Bronze:** Almacenamiento en bruto.

- **Silver:** Limpieza y unificación con Spark.

- **Gold:** Modelado para análisis y machine learning.

**Formatos de Almacenamiento**

- **Bronze:** Formato nativo (CSV, JSON, PDF).

- **Silver y Gold:** **Delta Lake**, porque aporta transacciones ACID
  (actualizaciones/borrados) y alto rendimiento analítico.

**Modelo Gold (Esquema en Estrella)**

- **Hechos (Fact_Ventas):** Una fila por línea de ticket. Medidas:
  cantidad, importe, margen.

- **Dimensiones:** Dim_Tiempo, Dim_Tienda, Dim_Producto (con flag
  \"Es_Fresco\"), Dim_Socio.

**Distribución de Roles**

- **Arquitecto:** Elige Fabric y diseña la seguridad.

- **DBA:** Mantiene los sistemas de origen (SQL/Cosmos).

- **Data Engineer:** Crea los pipelines y mueve datos hasta Silver.

- **Analytics Engineer:** Define la capa Gold y estandariza métricas.

- **Data Scientist:** Entrena el modelo de mermas.

- **Data Analyst:** Crea el cuadro de mando en Power BI.

- **Ingeniero IA:** Desarrolla el asistente de pedidos.

**Métricas y Calidad (Analytics Engineer)**

- **Rotura de stock:** Inventario \<= 0 para un producto con ventas en
  los últimos 7 días.

- **Tests en Gold:** 1) Clave primaria sin duplicados/nulos. 2) Importe
  bruto - descuento = importe neto.

**Ciencia de Datos**

- Utiliza el histórico de frescos, clima y festivos.

- Escribe sus resultados en una nueva tabla Fact_Prevision dentro de la
  capa Gold para que el analista pueda compararla con las ventas reales.

**Gobierno de Datos**

- **Privacidad:** El teléfono/email se enmascara o aplica hash en
  Silver. A Gold solo llega un ID anónimo.

- **Microsoft Purview:** Escanea el entorno para detectar PII
  automáticamente y genera el mapa visual por donde viaja el dato.

**Inteligencia Artificial**

- El asistente lee los estados de los pedidos. Al Ingeniero de Datos se
  le exige **baja latencia** (streaming o cargas cada pocos minutos, no
  nocturnas) para que el bot no dé respuestas desactualizadas.

### Repaso de conceptos

**1. Un fichero donde cada evento puede tener campos distintos y
anidados es un ejemplo de dato:** **b) Semiestructurado** (Como el
formato JSON, que permite anidamiento y flexibilidad sin un esquema
estricto de base de datos).

**2. ¿Qué formato almacena juntos los valores de cada columna y es el
estándar de facto de los lakehouses?** **c) Parquet** (Es un formato
columnar que permite leer solo las columnas necesarias para una consulta
analítica, acelerando el rendimiento).

**3. ¿Qué aporta Delta Lake sobre Parquet?** **b) Un registro de
transacciones con ACID y versionado** (Añade una capa de metadatos (Log
de transacciones) sobre los archivos Parquet para permitir
actualizaciones, borrados y viajes en el tiempo).

**4. Si una transacción crea un pedido pero falla la reserva de stock y
se deshace todo, se está garantizando la:** **b) Atomicidad** (La regla
del \"todo o nada\". O se completan todas las operaciones de la
transacción, o ninguna).

**5. En el patrón ELT, las transformaciones se realizan:** **c) En el
sistema de destino** (Extract, Load, Transform. Los datos se cargan en
bruto en el Data Lake o Data Warehouse y la potencia de estos sistemas
se usa para transformarlos).

**6. ¿Qué capa de la arquitectura medallón contiene datos limpios,
deduplicados y con tipos estandarizados?** **b) Silver** (Bronce es
crudo, Plata es limpio y unificado, Oro está agregado para negocio).

**7. ¿Qué rol es el responsable de monitorizar que los pipelines de
carga se ejecutan correctamente?** **c) Ingeniero de datos** (Data
Engineer).

**8. ¿Qué característica de Azure Storage permite usarlo como data
lake?** **c) Espacio de nombres jerárquico sobre Blob** (Azure Data Lake
Storage Gen2 activa esta característica para permitir verdaderas
carpetas y directorios en el almacenamiento de objetos).

**9. ¿Cuál es la opción recomendada de orquestación cuando todo el
trabajo de datos se realiza dentro de Microsoft Fabric?** **b) Fabric
Data Factory** (Es la evolución integrada de Azure Data Factory dentro
del ecosistema SaaS de Fabric).

**10. ¿Qué servicio usarías para trazar el linaje de un dato desde el
TPV hasta un informe de Power BI?** **c) Microsoft Purview** (Es la
herramienta de gobierno de datos en Azure, encargada de catalogar,
clasificar y trazar el linaje de los datos).

**11. Microsoft Fabric se ofrece como:** **c) SaaS** (Software as a
Service. No gestionas servidores ni servicios individuales, todo viene
empaquetado en una única plataforma gestionada por Microsoft).

**12. Una empresa necesita detectar en tiempo real cámaras frigoríficas
que superan un umbral de temperatura. ¿Qué servicio encaja mejor?** **b)
Azure Stream Analytics** (Diseñado específicamente para el procesamiento
de eventos complejos y analítica en tiempo real).

**13. ¿Qué rol es responsable de que la métrica \"venta neta\" tenga una
única definición oficial, probada y documentada?** **b) Analytics
engineer** (Crea la capa semántica y aplica prácticas de ingeniería de
software para estandarizar las métricas de negocio).

**14. ¿Qué rol construiría un modelo para predecir qué clientes dejarán
de comprar en los próximos meses?** **c) Científico de datos** (Aplica
modelos de Machine Learning y estadística avanzada para predicciones y
clasificaciones complejas).

**15. ¿Qué rol decide si la plataforma de la empresa se organiza por
dominios y qué servicios se usan en cada capa?** **a) Arquitecto de
datos** (Define la visión técnica, la topología, los estándares de
seguridad y las herramientas estructurales de la plataforma).
