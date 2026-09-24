**Exploración de servicios de BD SQL y NoSQL de Azure**

# 1 Explore Azure SQL Database

## Provision an Azure SQL Database resource

- Buscamos el recurso AzureSQL para crearlo

![](./imagenes/media/image60.png)

- Especificamos suscripción y grupo de recursos

![](./imagenes/media/image48.png)
![](./imagenes/media/image23.png)

- Creamos un server nuevo y lo seleccionamos:

![](./imagenes/media/image45.png)
![](./imagenes/media/image58.png)
![](./imagenes/media/image43.png)

- Configuración de últimos pasos:

![](./imagenes/media/image29.png)
![](./imagenes/media/image55.png)

- Procedemos con la configuración de redes

![](./imagenes/media/image10.png)

- Permitimos las reglas de firewall

![](./imagenes/media/image6.png)

- Procedemos con la configuración de seguridad

Desactivamos el Microsoft Defender

![](./imagenes/media/image44.png)

- Como configuración adicional, desactivamos el uso de datos mockup existentes

![](./imagenes/media/image17.png)

- Revisamos, propiedades, coste y creamos

![](./imagenes/media/image46.png)

- Esperamos a que la implementación sea completada

![](./imagenes/media/image36.png)

## Create the database tables and add sample data

- Nos conectamos al Query Editor

![](./imagenes/media/image61.png)
![](./imagenes/media/image35.png)

- Realizamos una nueva Query para añadir 2 tablas vacías por el momento

![](./imagenes/media/image59.png)
![](./imagenes/media/image37.png)

- Poblamos las tablas creadas

![](./imagenes/media/image33.png)

## Query the data

- Hacemos consultas de ejemplo

![](./imagenes/media/image52.png)
![](./imagenes/media/image27.png)

- Filtramos los datos:

![](./imagenes/media/image47.png)

- Combinamos datos de las 2 tablas

![](./imagenes/media/image16.png)

- Cambiamos la cláusula ORDER BY para verificar el funcionamiento

![](./imagenes/media/image56.png)

## Clean up

- Navegamos al grupo de recursos:

![](./imagenes/media/image19.png)

- Borramos el grupo de recursos por completo

![](./imagenes/media/image38.png)
![](./imagenes/media/image39.png)
![](./imagenes/media/image28.png)

# 2 Explore Azure Storage

## Provision an Azure Storage account

- Creamos el recurso Storage Account

![](./imagenes/media/image7.png)
![](./imagenes/media/image12.png)

- En Data protection, desmarcamos todas las opciones relacionadas con soft delete.

![](./imagenes/media/image9.png)

- Revisamos y creamos:

![](./imagenes/media/image18.png)
![](./imagenes/media/image11.png)

## Explore blob storage

- Abrimos la pestaña contenedores de la cuenta de almacenamiento recién creada

![](./imagenes/media/image54.png)

- Creamos el nuevo contenedor

![](./imagenes/media/image2.png)

- Creamos un directorio en el contenedor con el json Products

![](./imagenes/media/image8.png)

- Cargamos el json en la nueva carpeta

![](./imagenes/media/image24.png)

## Explore Azure Data Lake Storage Gen2

- Seleccionamos la actualización de Data Lake Gen2

![](./imagenes/media/image40.png)
![](./imagenes/media/image32.png)

- Subimos product2.json al mismo contenedor blob de antes

![](./imagenes/media/image50.png)

- Ya podemos realizar configuraciones relacionadas al Azure Data Lake Gen2

![](./imagenes/media/image25.png)

## Explore Azure Files

Seleccionamos recursos compartidos de archivos clásicos en Almacenamiento de datos

![](./imagenes/media/image51.png)

- Creamos uno

![](./imagenes/media/image15.png)

- Deshabilitamos la opción de copia de seguridad

![](./imagenes/media/image3.png)
![](./imagenes/media/image13.png)

## CLEAN UP

![](./imagenes/media/image20.png)
![](./imagenes/media/image42.png)
![](./imagenes/media/image22.png)
![](./imagenes/media/image31.png)

# Explore Azure Cosmos DB

## Create a Cosmos DB account

- Creamos el recurso de CosmosDB

![](./imagenes/media/image34.png)

- Creamos para NoSQL

![](./imagenes/media/image57.png)

- Configuramos la base de datos

![](./imagenes/media/image62.png)

- Implementación completa

![](./imagenes/media/image26.png)

## Create a sample database

- Explorador de datos CosmosDB

![](./imagenes/media/image21.png)
![](./imagenes/media/image30.png)

- Base de datos creada

![](./imagenes/media/image5.png)

## View and create items

- items view de sample database

![](./imagenes/media/image14.png)

- Creamos un nuevo ítem con json

![](./imagenes/media/image53.png)

## Query the database

- Consulta de ejemplo

![](./imagenes/media/image41.png)

- Consulta con filtrado:

![](./imagenes/media/image4.png)

## Clean up

![](./imagenes/media/image49.png)
![](./imagenes/media/image1.png)