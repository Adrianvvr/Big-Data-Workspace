<img src="./imagenes/media/image4.png" style="width:1.28125in;height:1.20833in" />

**DP-800 LAB 10**

**<u>Provision an Azure SQL Database</u>**

-Configuración principal de la base de datos

<img src="./imagenes/media/image12.png" style="width:5.45313in;height:2.9802in" />

<img src="./imagenes/media/image38.png" style="width:6.26772in;height:0.90278in" />

-Configuración de red

<img src="./imagenes/media/image23.png" style="width:4.55729in;height:2.6723in" />

-Datos de ejemplo

<img src="./imagenes/media/image20.png" style="width:5.53125in;height:0.39583in" />

-Creamos el servidor

<img src="./imagenes/media/image25.png" style="width:4.49552in;height:4.27895in" />

-Implementación completada

<img src="./imagenes/media/image7.png" style="width:5.73958in;height:1.67708in" />

**<u>Create a Foundry project and deploy Azure OpenAI models</u>**

-Creamos el proyecto de Foundry

<img src="./imagenes/media/image3.png" style="width:3.67188in;height:3.72684in" />

-Desplegamos gpt-5-mini

<img src="./imagenes/media/image9.png" style="width:6.26772in;height:0.93056in" />

<img src="./imagenes/media/image31.png" style="width:6.26772in;height:0.81944in" />

-Desplegamos text-embedding-3-small

<img src="./imagenes/media/image10.png" style="width:6.26772in;height:0.875in" />

<img src="./imagenes/media/image29.png" style="width:6.26772in;height:0.79167in" />

-Endpoint de Azure

<img src="./imagenes/media/image22.png" style="width:3.88021in;height:0.57752in" />

<img src="./imagenes/media/image5.png" style="width:4.82813in;height:1.29357in" />

**<u>Configure managed identity access</u>**

-Vamos al recurso del SQL server

<img src="./imagenes/media/image34.png" style="width:5.68229in;height:0.7268in" />

-Habilitar Managed Identity

<img src="./imagenes/media/image8.png" style="width:4.75521in;height:1.847in" />

-Asignamos el siguiente rol al recurso de OpenAI

<img src="./imagenes/media/image33.png" style="width:2.85417in;height:0.34375in" />

<img src="./imagenes/media/image15.png" style="width:5.40104in;height:3.09528in" />

**<u>Create the ProductReview table</u>**

-Nos conectamos a la DB desde VsCode

<img src="./imagenes/media/image37.png" style="width:2.388in;height:3.06771in" />

-Guardamos el script y lo ejecutamos sobre la conexión con la DB

<img src="./imagenes/media/image18.png" style="width:6.26772in;height:0.59722in" />

<img src="./imagenes/media/image16.png" style="width:4.67188in;height:3.53107in" />

-Comprobacion

<img src="./imagenes/media/image35.png" style="width:4.43229in;height:1.91335in" />

**<u>Create a database scoped credential and an external model for embeddings</u>**

-Nos conectamos al endpoint

<img src="./imagenes/media/image1.png" style="width:4.54688in;height:2.62087in" />

-Creamos la referencia al External Model

<img src="./imagenes/media/image39.png" style="width:5.54688in;height:2.86558in" />

**<u>Add a vector column and generate embeddings</u>**

-Añadimos una columna de tipo vector

<img src="./imagenes/media/image28.png" style="width:3.6981in;height:2.30729in" />

-Generamos embeddings

<img src="./imagenes/media/image13.png" style="width:3.93809in;height:5.91146in" />

<img src="./imagenes/media/image17.png" style="width:2.54167in;height:1.44792in" />

Comprobación:

<img src="./imagenes/media/image19.png" style="width:3.45313in;height:2.06752in" />

-Habilitamos las funciones en vista previa y crea un índice vectorial en la columna para realizar búsquedas eficientes de vecinos más cercanos aproximados

<img src="./imagenes/media/image27.png" style="width:3.60467in;height:4.52604in" />

**<u>Create a full-text index</u>**

-Creamos un catálogo de texto completo y un índice de texto completo:

<img src="./imagenes/media/image14.png" style="width:3.92188in;height:3.63472in" />

-Verificamos

<img src="./imagenes/media/image2.png" style="width:3.50521in;height:1.83385in" />

**<u>Search with full-text predicates</u>**

-Búsqueda con CONTAINS

<img src="./imagenes/media/image21.png" style="width:6.26772in;height:2.22222in" />

-Búsqueda FREETEXT

<img src="./imagenes/media/image24.png" style="width:4.98438in;height:2.49219in" />

-Búsqueda CONTAINSTABLE

<img src="./imagenes/media/image30.png" style="width:5.39063in;height:2.92813in" />

-Búsqueda con prefijos

<img src="./imagenes/media/image11.png" style="width:5.13959in;height:3.00521in" />

**<u>Search with vector similarity</u>**

-Vector_distance

<img src="./imagenes/media/image40.png" style="width:6.26772in;height:3.11111in" />

-Vector_search

<img src="./imagenes/media/image32.png" style="width:6.26772in;height:3.09722in" />

**<u>Combine full-text and vector search with hybrid search</u>**

-Búsqueda híbrida

<img src="./imagenes/media/image41.png" style="width:5.00193in;height:3.18229in" />

<img src="./imagenes/media/image26.png" style="width:8.10388in;height:1.46731in" />

**<u>Compare the three search approaches</u>**

-Comparación fichero

<img src="./imagenes/media/image6.png" style="width:5.34023in;height:5.82813in" />

**<u>Cleanup</u>**

-Eliminamos grupo de recursos

<img src="./imagenes/media/image36.png" style="width:5.07161in;height:6.05729in" />
