# Práctica: Exploración de Servicios de Datos en Azure (SQL y NoSQL)

Este laboratorio práctico cubre el despliegue, configuración y consulta de soluciones de datos relacionales, no estructuradas y NoSQL en Microsoft Azure.

---

## 1. Azure SQL Database (Relacional)

* **Objetivo:** Provisionar un servidor lógico SQL y una base de datos relacional (`Dealership`) para ejecutar sentencias DDL y DML desde el portal.
* **Configuración clave:**
  * Servidor con autenticación SQL (`sqladmin`) y acceso público mediante reglas de firewall de Azure y la IP del cliente.
  * Base de datos vacía (sin datos de muestra iniciales) y seguridad básica (sin Microsoft Defender).
* **Operaciones realizadas:**
  * Creación de tablas relacionadas mediante claves foráneas (`Manufacturer` y `Vehicle`).
  * Inserción de registros iniciales.
  * Consultas con filtros (`WHERE ListPrice > 25000`), ordenación (`ORDER BY`) y combinación de datos (`INNER JOIN`).
* **Limpieza:** Eliminación del grupo de recursos (`RGSql1`) para evitar costes continuados.

---

## 2. Azure Storage & Azure Files (Almacenamiento y Archivos)

* **Objetivo:** Explorar las capacidades de almacenamiento de objetos (Blob), almacenamiento analítico jerárquico (Data Lake Gen2) y carpetas compartidas en red (Azure Files).
* **Configuración y pasos:**
  * Creación de una cuenta de almacenamiento general (desactivando opciones de *soft delete* para el entorno de prácticas).
  * **Azure Blob Storage:** Creación de un contenedor público/privado, creación de directorios virtuales y subida de archivos semiestructurados (`products.json`).
  * **Azure Data Lake Storage Gen2:** Actualización y validación del espacio de nombres jerárquico (*Hierarchical Namespace*) sobre la cuenta existente.
  * **Azure Files:** Creación de un recurso compartido de archivos clásico (*File Share*) con capa optimizada para transacciones y revisión del comando de montaje SMB.
* **Limpieza:** Borrado completo del grupo de recursos asociado (`dp900-lab-rg`).

---

## 3. Azure Cosmos DB for NoSQL (NoSQL)

* **Objetivo:** Desplegar una cuenta de Cosmos DB orientada a documentos JSON de alta escalabilidad y baja latencia.
* **Configuración clave:**
  * Modo de carga de trabajo para desarrollo/aprendizaje.
  * Creación de la base de datos (`SampleDB`) y contenedor (`SampleContainer`) definiendo la clave de partición (`/categoryId`) para una distribución eficiente de las operaciones.
  * **Gestión de costes/RU:** Control del rendimiento aprovisionado (manteniendo RU/s manuales o controlando el límite de 1000 RU/s de la suscripción para evitar consumos inesperados).
* **Operaciones realizadas:**
  * Carga y visualización de documentos JSON anidados mediante el **Data Explorer**.
  * Creación manual de nuevos ítems con atributos dinámicos.
  * Consultas NoSQL (`SELECT * FROM c`, filtros sobre texto con funciones nativas como `CONTAINS(c.name, 'Helmet')`).
* **Limpieza:** Borrado del grupo de recursos (`rg-practicacosmos`).

---

## Resumen de Tecnologías Usadas

| Servicio | Modelo de Datos | Caso de Uso Principal |
| :--- | :--- | :--- |
| **Azure SQL Database** | Relacional (Tablas, FK/PK) | Aplicaciones transaccionales tradicionales (OLTP) con esquemas rígidos. |
| **Blob / Data Lake Gen2** | Objetos / Jerárquico | Repositorio de archivos, backups y lagos de datos para analítica. |
| **Azure Files** | Archivos compartidos (SMB) | Migración *lift-and-shift* y carpetas compartidas entre máquinas virtuales o equipos locales. |
| **Azure Cosmos DB** | NoSQL (Documentos JSON) | Aplicaciones distribuidas globalmente con esquema flexible y alta velocidad de lectura/escritura. |