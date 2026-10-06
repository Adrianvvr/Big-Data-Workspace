# DP-800 LAB 07: Implement CI/CD by using SQL database projects

## Provision an Azure SQL Database

- Crear un grupo de recursos:
  ![](./imagenes/media/image6.png)

- Crear la base de datos SQL:
  ![](./imagenes/media/image35.png)
  ![](./imagenes/media/image23.png)
  ![](./imagenes/media/image36.png)

- Implementación completada con éxito:
  ![](./imagenes/media/image31.png)

---

## Configure your development environment

- Verificar que las herramientas requeridas están instaladas:
  ![](./imagenes/media/image4.png)

- Autenticarse mediante GitHub CLI:
  ![](./imagenes/media/image30.png)

- Instalar las plantillas de proyectos de bases de datos SQL:
  ![](./imagenes/media/image24.png)

- Crear una carpeta para albergar el proyecto:
  ![](./imagenes/media/image19.png)

---

## Create a SQL database project

- Inicializar el proyecto de base de datos SQL con Azure SQL Database como plataforma de destino:
  ![](./imagenes/media/image10.png)

- Crear una carpeta `Tables` para almacenar las definiciones de las tablas:
  ![](./imagenes/media/image9.png)

- Crear el archivo `InventoryLog.sql` en la carpeta `Tables` con el código correspondiente:
  ![](./imagenes/media/image12.png)

- Crear una carpeta `StoredProcedures` para almacenar las definiciones de procedimientos:
  ![](./imagenes/media/image5.png)
  ![](./imagenes/media/image15.png)

---

## Build the project locally

- Ejecutar la compilación local del proyecto y verificar que se genera correctamente:
  ![](./imagenes/media/image13.png)

---

## Initialize Git and create a GitHub repository

- Inicializar el repositorio Git y publicarlo en GitHub:
  ![](./imagenes/media/image7.png)
  ![](./imagenes/media/image32.png)
  ![](./imagenes/media/image28.png)

---

## Configure the GitHub secrets for deployment

### Option A: SQL authentication (default)

- Obtener la cadena de conexión de SQL en Azure Portal:
  ![](./imagenes/media/image22.png)

- Añadir la cadena de conexión como secreto de GitHub desde la terminal:
  ![](./imagenes/media/image14.png)
  ![](./imagenes/media/image17.png)

---

## Create the GitHub Actions workflow

- Crear la estructura de carpetas para el flujo de trabajo (`.github/workflows`):
  ![](./imagenes/media/image21.png)

- Crear el archivo de flujo de trabajo `build-deploy.yml`:
  ![](./imagenes/media/image3.png)

---

## Push and verify the first deployment

- Realizar `git add`, `git commit` y `git push` de todos los archivos:
  ![](./imagenes/media/image25.png)

- Abrir el repositorio y revisar la ejecución en GitHub Actions:
  ![](./imagenes/media/image1.png)
  ![](./imagenes/media/image29.png)

- Comprobar que el flujo se ha ejecutado y desplegado correctamente:
  ![](./imagenes/media/image27.png)

- Verificar la creación de la tabla en Azure SQL Database:
  ![](./imagenes/media/image18.png)

- Verificar la creación del procedimiento almacenado:
  ![](./imagenes/media/image16.png)

---

## Push a schema change

- Añadir la columna `Notes` en `Tables/InventoryLog.sql`:
  ![](./imagenes/media/image34.png)

- Compilar en local para verificar los cambios de esquema:
  ![](./imagenes/media/image33.png)

- Realizar commit y push de las modificaciones:
  ![](./imagenes/media/image20.png)

- Verificar la actualización del esquema en Azure SQL Database.

---

## Cleanup

- Eliminar el repositorio de GitHub y los recursos temporales:
  ![](./imagenes/media/image26.png)
  ![](./imagenes/media/image11.png)
  ![](./imagenes/media/image2.png)