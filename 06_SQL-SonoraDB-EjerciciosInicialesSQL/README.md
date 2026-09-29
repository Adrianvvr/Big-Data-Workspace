# Práctica SQL: Consultas, DDL y DML

## 📄 Descripción
Resolución de ejercicios prácticos de T-SQL sobre una base de datos de plataforma de música en streaming, cubriendo desde exploración básica hasta modelado de datos y transacciones.

---

## 🛠️ Contenido del Laboratorio

### 1. Exploración de la Base de Datos (Ejercicios 1 - 3)
* Comprobación de versión de SQL Server (`@@VERSION`).
* Listado de tablas del sistema (`sys.tables`).
* Inspección de tipos de datos de columnas mediante `INFORMATION_SCHEMA.COLUMNS`.

### 2. Consultas Básicas y Filtrado (Ejercicios 4 - 10)
* Filtrado de registros con `WHERE`, `BETWEEN` y uso del carácter de escape en `LIKE`.
* Control de nulos mediante `IS NULL`.
* Paginación y ordenación con `ORDER BY`, `TOP WITH TIES` y sintaxis `OFFSET - FETCH NEXT`.

### 3. Expresiones y Funciones (Ejercicios 11 - 14)
* Clasificación condicional mediante lógica `CASE WHEN`.
* Manipulación de cadenas (`CONCAT`, `LEN`) y funciones de fecha (`DATEDIFF`).
* Conversión e independización de tipos de datos (`CAST`).

### 4. Agregación y Agrupación (Ejercicios 15 - 18)
* Uso de funciones de agregación (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`).
* Agrupación de datos con `GROUP BY` y agrupación por expresiones condicionales.

### 5. Consultas Multitabla: JOINs y UNION (Ejercicios 19 - 28)
* Relación de tablas usando `INNER JOIN` y evaluación de condiciones con `HAVING`.
* Recuperación de registros con `LEFT JOIN` e imprevistos de nulos resueltos con `COALESCE`.
* Consultas autoreferenciadas (*Self-Join*) y combinación de conjuntos mediante `UNION` y `UNION ALL`.

### 6. Definición de Datos - DDL (Ejercicios 29 - 31)
* Creación de tablas (`playlists`, `playlist_canciones`) con restricciones `PRIMARY KEY`, `FOREIGN KEY`, `DEFAULT` y `IDENTITY`.
* Modificación de estructura de tablas mediante `ALTER TABLE` y aplicación de restricciones de tipo `CHECK`.

### 7. Manipulación de Datos y Transacciones - DML (Ejercicios 32 - 39)
* Inserción masiva de registros directos y mediante resultados de `SELECT`.
* Actualización de registros condicionales (`UPDATE`) y borrado de datos (`DELETE`).
* Control de transacciones para la integridad de datos (`BEGIN TRANSACTION`, `ROLLBACK`).
* Eliminación limpia de objetos de la base de datos (`DROP TABLE IF EXISTS`).

---

## 📌 Requisitos
* Entorno **SQL Server** o **Azure SQL Database**.
* Cliente de desarrollo (**Visual Studio Code** con extensión *SQL Server* o **SSMS**).