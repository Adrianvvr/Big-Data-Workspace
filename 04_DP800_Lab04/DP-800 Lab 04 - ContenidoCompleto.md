# DP-800 LAB 04

## Provision an Azure SQL Database

- Entramos en Azure

![](./media/media/image12.png)

- Entramos en el recurso de Azure SQL Database -> SQL Databases

![](./media/media/image7.png)

- Creamos la base de datos

![](./media/media/image5.png)

- Creamos el servidor de la base de datos

![](./media/media/image22.png)

![](./media/media/image33.png)

- Implementación completa

![](./media/media/image8.png)

---

## Set up Visual Studio Code with GitHub Copilot

- Instalar las extensiones necesarias

![](./media/media/image11.png)

![](./media/media/image20.png)

- Inicio de sesión con la cuenta de GitHub con Copilot disponible

![](./media/media/image24.png)

![](./media/media/image29.png)

---

## Connect to the Azure SQL Database

- En la extensión SQL Server, añadimos una conexión

![](./media/media/image19.png)

- Nos conectamos a través de server y credenciales (parámetros) y seleccionamos la base de datos

![](./media/media/image28.png)
![](./media/media/image30.png)

---

## Create a custom instruction file for Copilot

- Creamos una carpeta `.github` y un `.md` de instrucciones

![](./media/media/image9.png)

- Insertamos las instrucciones dadas

![](./media/media/image26.png)

---

## Use Copilot to generate a stored procedure

- Creamos un archivo `.sql`

![](./media/media/image21.png)

- Enviamos un prompt en modo ask a GitHub Copilot

![](./media/media/image23.png)

- Observamos cómo ha obedecido nuestras instrucciones en el `.md` y ha respondido al prompt

![](./media/media/image6.png)

- Refinamos el código

![](./media/media/image16.png)

---

## Use Copilot to generate a view

![](./media/media/image32.png)
![](./media/media/image18.png)

---

## Use Copilot to explain existing code

- Revisamos **Views** en nuestra base de datos y seleccionamos la vista en modo "Script as create"

![](./media/media/image27.png)

- Preguntamos a Copilot que explique el código teniendo este seleccionado

![](./media/media/image31.png)

- Explicación del modelo de IA:

![](./media/media/image3.png)
![](./media/media/image1.png)
![](./media/media/image10.png)

---

## Use Copilot for query optimization suggestions

- Creamos un fichero `.sql` con la siguiente consulta

![](./media/media/image13.png)

- Escribimos el siguiente prompt

![](./media/media/image14.png)

- Revisamos sus sugerencias

![](./media/media/image17.png)
![](./media/media/image4.png)

---

## Clean Up

![](./media/media/image2.png)

![](./media/media/image25.png)