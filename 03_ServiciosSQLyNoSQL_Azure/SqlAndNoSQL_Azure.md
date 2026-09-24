**[Exploración de servicios de BD SQL y NoSQL de Azure]{.underline}**

# [1 Explore Azure SQL Database]{.underline}

## Provision an Azure SQL Database resource

-Buscamos el recurso AzureSQL para crearlo

![](./imagenes/media/image60.png){width="2.1666666666666665in"
height="2.09375in"}

-Especificamos suscripción y grupo de recursos

![](./imagenes/media/image48.png){width="6.267716535433071in"
height="0.4861111111111111in"}

![](./imagenes/media/image23.png){width="6.267716535433071in"
height="0.7361111111111112in"}

-Creamos un server nuevo y lo seleccionamos:

![](./imagenes/media/image45.png){width="5.130208880139983in"
height="1.0141108923884514in"}

![](./imagenes/media/image58.png){width="5.140625546806649in"
height="1.7847025371828522in"}

![](./imagenes/media/image43.png){width="5.505208880139983in"
height="0.7224442257217848in"}

-Configuración de últimos pasos:\
![](./imagenes/media/image29.png){width="3.432292213473316in"
height="1.046311242344707in"}

![](./imagenes/media/image55.png){width="5.276042213473316in"
height="0.6923709536307961in"}

-Procedemos con la configuración de redes

![](./imagenes/media/image10.png){width="3.6927088801399823in"
height="0.7152548118985127in"}

-Permitimos las reglas de firewall

![](./imagenes/media/image6.png){width="4.921875546806649in"
height="1.4144258530183726in"}

-Procedemos con la configuración de seguridad

Desactivamos el Microsoft Defender

![](./imagenes/media/image44.png){width="4.541666666666667in"
height="0.5520833333333334in"}

-Como configuración adicional, desactivamos el uso de datos mockup
existentes

![](./imagenes/media/image17.png){width="5.265625546806649in"
height="1.0146391076115486in"}

-Revisamos, propiedades, coste y creamos

![](./imagenes/media/image46.png){width="4.869792213473316in"
height="1.2538495188101488in"}

-Esperamos a que la implementación sea completada

![](./imagenes/media/image36.png){width="3.401042213473316in"
height="1.0676410761154855in"}

## Create the database tables and add sample data

-Nos conectamos al Query Editor

![](./imagenes/media/image61.png){width="2.5961067366579176in"
height="3.3520133420822398in"}![](./imagenes/media/image35.png){width="2.6927088801399823in"
height="1.346353893263342in"}

-Realizamos una nueva Query para añadir 2 tablas vacías por el momento

![](./imagenes/media/image59.png){width="3.646019247594051in"
height="2.3802088801399823in"}![](./imagenes/media/image37.png){width="1.5056080489938757in"
height="0.82042104111986in"}

-Poblamos las tablas creadas

![](./imagenes/media/image33.png){width="5.348958880139983in"
height="3.3688812335958005in"}

## Query the data

-Hacemos consultas de ejemplo

![](./imagenes/media/image52.png){width="6.015625546806649in"
height="1.768713910761155in"}

![](./imagenes/media/image27.png){width="6.267716535433071in"
height="2.5555555555555554in"}

-Filtramos los datos:

![](./imagenes/media/image47.png){width="4.869792213473316in"
height="1.6583180227471566in"}

-Combinamos datos de las 2 tablas

![](./imagenes/media/image16.png){width="6.244792213473316in"
height="3.363442694663167in"}

-Cambiamos la cláusula ORDER BY para verificar el funcionamiento

![](./imagenes/media/image56.png){width="5.994792213473316in"
height="2.7882753718285214in"}

## Clean up

-Navegamos al grupo de recursos:

![](./imagenes/media/image19.png){width="3.026042213473316in"
height="0.834770341207349in"}

-Borramos el grupo de recursos por completo

![](./imagenes/media/image38.png){width="2.0625in"
height="0.3958333333333333in"}

![](./imagenes/media/image39.png){width="3.9843755468066493in"
height="1.0022550306211724in"}

![](./imagenes/media/image28.png){width="2.96875in"
height="1.0729166666666667in"}

# 2 Explore Azure Storage

## Provision an Azure Storage account

-Creamos el recurso Storage Account

![](./imagenes/media/image7.png){width="2.6614588801399823in"
height="0.5754505686789151in"}

![](./imagenes/media/image12.png){width="4.944974846894138in"
height="2.114068241469816in"}

-En Data protection, desmarcamos todas las opciones relacionadas con
soft delete.

![](./imagenes/media/image9.png){width="4.651042213473316in"
height="3.6852941819772527in"}

-Revisamos y creamos:

![](./imagenes/media/image18.png){width="4.255208880139983in"
height="2.092396106736658in"}\
![](./imagenes/media/image11.png){width="4.239583333333333in"
height="1.1145833333333333in"}

## Explore blob storage

-Abrimos la pestaña contenedores de la cuenta de almacenamiento recién
creada

![](./imagenes/media/image54.png){width="3.9583333333333335in"
height="0.5in"}

-Creamos el nuevo contenedor

![](./imagenes/media/image2.png){width="3.244792213473316in"
height="1.9181036745406823in"}

-Creamos un directorio en el contenedor con el json Products

![](./imagenes/media/image8.png){width="2.838542213473316in"
height="1.327704505686789in"}

-Cargamos el json en la nueva carpeta

![](./imagenes/media/image24.png){width="1.84375in"
height="2.5833333333333335in"}

## Explore Azure Data Lake Storage Gen2

-Seleccionamos la actualización de Data Lake Gen2

![](./imagenes/media/image40.png){width="1.75in"
height="0.4791666666666667in"}

![](./imagenes/media/image32.png){width="3.2864588801399823in"
height="2.260527121609799in"}

-Subimos product2.json al mismo contenedor blob de antes

![](./imagenes/media/image50.png){width="3.0989588801399823in"
height="2.206713692038495in"}

-Ya podemos realizar configuraciones relacionadas al Azure Data Lake
Gen2

![](./imagenes/media/image25.png){width="2.182292213473316in"
height="2.499540682414698in"}

## Explore Azure Files

Seleccionamos recursos compartidos de archivos clásicos en
Almacenamiento de datos

![](./imagenes/media/image51.png){width="2.1354166666666665in"
height="1.0833333333333333in"}

-Creamos uno

![](./imagenes/media/image15.png){width="5.046875546806649in"
height="1.2407600612423446in"}

-Deshabilitamos la opción de copia de seguridad

![](./imagenes/media/image3.png){width="3.9895833333333335in"
height="1.3854166666666667in"}

![](./imagenes/media/image13.png){width="0.96875in"
height="0.3541666666666667in"}

**[CLEAN UP]{.underline}**

![](./imagenes/media/image20.png){width="3.338542213473316in"
height="2.564847987751531in"}

![](./imagenes/media/image42.png){width="3.901042213473316in"
height="0.9884995625546806in"}![](./imagenes/media/image22.png){width="5.265625546806649in"
height="0.7259919072615924in"}

![](./imagenes/media/image31.png){width="2.75in"
height="1.1979166666666667in"}

# Explore Azure Cosmos DB

## Create a Cosmos DB account

-Creamos el recurso de CosmosDB

![](./imagenes/media/image34.png){width="1.3333333333333333in"
height="0.7708333333333334in"}

-Creamos para NoSQL

![](./imagenes/media/image57.png){width="3.057292213473316in"
height="1.4618416447944007in"}

-Configuramos la base de datos

![](./imagenes/media/image62.png){width="6.16657261592301in"
height="2.331897419072616in"}

-Implementación completa

![](./imagenes/media/image26.png){width="3.807292213473316in"
height="1.143692038495188in"}

## Create a sample database

-Explorador de datos CosmosDB

![](./imagenes/media/image21.png){width="3.151042213473316in"
height="2.762024278215223in"}

![](./imagenes/media/image30.png){width="2.834499125109361in"
height="3.151042213473316in"}

-Base de datos creada

![](./imagenes/media/image5.png){width="2.6458333333333335in"
height="0.6354166666666666in"}

## View and create items

-items view de sample database

![](./imagenes/media/image14.png){width="3.7864588801399823in"
height="3.3528947944007in"}

-Creamos un nuevo ítem con json

![](./imagenes/media/image53.png){width="3.088542213473316in"
height="1.0163823272090988in"}

## Query the database

-Consulta de ejemplo

![](./imagenes/media/image41.png){width="3.810977690288714in"
height="4.481128608923885in"}

-Consulta con filtrado:

![](./imagenes/media/image4.png){width="3.4427088801399823in"
height="4.721428258967629in"}

## Clean up

![](./imagenes/media/image49.png){width="6.267716535433071in"
height="0.9722222222222222in"}

![](./imagenes/media/image1.png){width="2.15625in" height="0.875in"}
