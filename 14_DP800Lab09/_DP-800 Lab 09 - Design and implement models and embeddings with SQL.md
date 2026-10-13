# DP-800 LAB 09 - Design and implement models and embeddings with SQL

## Provision an Azure SQL Database

![](./imagenes/media/image9.png)

- **Configuración inicial BBDD**

![](./imagenes/media/image1.png)
![](./imagenes/media/image40.png)

- **Creamos un servidor**

![](./imagenes/media/image33.png)

- **Seleccionamos Hyperscale serverless**

![](./imagenes/media/image26.png)

- **Conexión de red**

![](./imagenes/media/image7.png)
![](./imagenes/media/image44.png)

- **Datos de muestra**

![](./imagenes/media/image2.png)

- **Implementación completa**

![](./imagenes/media/image29.png)

---

## Create a Foundry project and deploy Azure OpenAI models

- **Pantalla inicial**

![](./imagenes/media/image23.png)

- **Nombre y suscripción**

![](./imagenes/media/image6.png)

- **Proyecto creado**

![](./imagenes/media/image12.png)

- **Buscamos el modelo GPT**
- **Configuración predeterminada del modelo gpt-5-mini**

![](./imagenes/media/image8.png)

- **Modelo desplegado**

![](./imagenes/media/image32.png)

- **Buscamos el segundo modelo a desplegar**

![](./imagenes/media/image42.png)
![](./imagenes/media/image36.png)

- **Segundo modelo desplegado**

![](./imagenes/media/image5.png)

- **Buscamos el recurso Foundry creado en nuestro grupo de recursos**

![](./imagenes/media/image37.png)

- **Copiamos el punto de conexión de OpenAI**

![](./imagenes/media/image22.png)

---

## Configure managed identity access

- **Asignamos el acceso en nuestro servidor previamente creado y accedemos a Seguridad > Identidad**

![](./imagenes/media/image35.png)

- **La activamos como identidad administrada**

![](./imagenes/media/image39.png)

- **Cambiamos ajustes en el IAM del recurso Azure OpenAI**

![](./imagenes/media/image14.png)

- **Elegimos el rol deseado**

![](./imagenes/media/image41.png)

- **Seleccionamos la identidad del SQL Server como miembro**

![](./imagenes/media/image10.png)
![](./imagenes/media/image21.png)

---

## Create the ProductReview table

- **Conexión establecida en SSMS**

![](./imagenes/media/image27.png)

- **Ejecutamos el script dado completo contra nuestra base de datos**

![](./imagenes/media/image18.png)
![](./imagenes/media/image3.png)

- **Verificamos que se ha ejecutado correctamente**

![](./imagenes/media/image34.png)

---

## Create a database scoped credential and an external model for embeddings

- **Creamos la database scoped credential**

![](./imagenes/media/image4.png)

- **Creación de la referencia externa**

![](./imagenes/media/image38.png)

---

## Add a vector column and generate embeddings

- **Añadimos un vector a dbo.ProductReview**

![](./imagenes/media/image17.png)

- **Probar la generación de embedding en una sola reseña**

![](./imagenes/media/image31.png)

- **Generar embeddings para reviews**

![](./imagenes/media/image25.png)

---

## Verify and inspect the generated embeddings

- **Verificamos cuántas reviews tienen embeddings**

![](./imagenes/media/image13.png)

- **Inspeccionamos las dimensiones**

![](./imagenes/media/image15.png)

- **Muestra de valores vectoriales reales para una reseña**

![](./imagenes/media/image47.png)

---

## Validate embeddings with a basic vector search

- **Buscar reseñas similares a una pregunta en lenguaje natural**

![](./imagenes/media/image30.png)

- **Búsqueda semántica frente a búsqueda por palabras clave**

![](./imagenes/media/image28.png)

---

## Explore embedding maintenance

- **Comparación entre la reseña seleccionada y la consulta**

![](./imagenes/media/image43.png)

- **Reseña actualizada y estado del embedding**

![](./imagenes/media/image19.png)

- **Comprobación de la distancia tras la actualización**

![](./imagenes/media/image24.png)

- **Regenera el embedding para la reseña actualizada**

![](./imagenes/media/image46.png)

- **Comprueba que la distancia refleje ahora el contenido actualizado**

![](./imagenes/media/image45.png)

- **Restaura la reseña original para mantener la coherencia de los datos en los laboratorios posteriores**

![](./imagenes/media/image16.png)

---

## Cleanup

- **Eliminar grupo de recursos**

![](./imagenes/media/image11.png)