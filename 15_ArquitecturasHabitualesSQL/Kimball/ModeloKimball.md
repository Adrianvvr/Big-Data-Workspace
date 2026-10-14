# Preguntas a responder
**1. ¿Cuántas unidades se han vendido?**
**1. ¿Cuánto dinero se ha facturado?**
**1. ¿Qué producto genera más ventas?**

```
Stage_Ventas
    |
    v
ETL con SQL (transformación y carga)
    |
    v
Data Mart de Ventas (Star Schema)
    |-- DimProducto
    |-- DimFecha
    `-- FactVentas
```

---

## 1. Arquitectura y Escenario de Negocio

El objetivo es transformar datos transaccionales simples (Stage) a un modelo dimensional optimizado para analítica.

```
Stage_Ventas
    │
    ▼
ETL en SQL (Transformación y Carga)
    │
    ▼
Data Mart de Ventas (Star Schema)
    ├── DimProducto
    ├── DimFecha
    └── FactVentas
```

---

## 2. Crear la Base de Datos

Creamos la base de datos de trabajo `KimballTienda` y establecemos el contexto de ejecución.

```sql
CREATE DATABASE KimballTienda;
GO

USE KimballTienda;
GO
```

---

## 3. Crear e Ingestar la Tabla Stage (`Stage_Ventas`)

La tabla de Stage simula la recepción de los datos en bruto desde el sistema origen u OLTP.

```sql
CREATE TABLE Stage_Ventas (
    VentaID INT PRIMARY KEY,
    Fecha DATE,
    ProductoID INT,
    Producto NVARCHAR(50),
    Cantidad INT,
    Precio DECIMAL(10,2)
);

INSERT INTO Stage_Ventas VALUES
(1, '2026-10-01', 101, 'Teclado', 2, 25.00),
(2, '2026-10-01', 102, 'Ratón', 3, 15.00),
(3, '2026-10-02', 101, 'Teclado', 1, 25.00),
(4, '2026-10-02', 103, 'Monitor', 2, 150.00);

SELECT * FROM Stage_Ventas;
```

![03 - Creación y consulta de Stage_Ventas](imagenes/03.png)

---

## 4. Crear las Tablas de Dimensiones

### 4.1. Dimensión Producto (`DimProducto`)

Incluye una *Surrogate Key* (`ProductoKey`) autoincremental y preserva la clave de negocio (`ProductoID`).

```sql
CREATE TABLE DimProducto (
    ProductoKey INT IDENTITY(1,1) PRIMARY KEY,
    ProductoID INT,
    Producto NVARCHAR(50)
);

INSERT INTO DimProducto (ProductoID, Producto)
SELECT DISTINCT ProductoID, Producto
FROM Stage_Ventas;

SELECT * FROM DimProducto;
```

![04 - Dimensión Producto](imagenes/04.png)

---

### 4.2. Dimensión Fecha (`DimFecha`)

Almacena los valores únicos de fecha para el análisis temporal.

```sql
CREATE TABLE DimFecha (
    FechaKey DATE PRIMARY KEY
);

INSERT INTO DimFecha (FechaKey)
SELECT DISTINCT Fecha
FROM Stage_Ventas;

SELECT * FROM DimFecha;
```

![05 - Dimensión Fecha](imagenes/05.png)

---

## 5. Crear la Tabla de Hechos (`FactVentas`)

Define el grano (una fila por cada venta) e integra las claves foráneas hacia las dimensiones, junto con las métricas cuantitativas (`Cantidad`, `Importe`).

```sql
CREATE TABLE FactVentas (
    VentaID INT PRIMARY KEY,
    FechaKey DATE NOT NULL,
    ProductoKey INT NOT NULL,
    Cantidad INT,
    Importe DECIMAL(12,2),

    FOREIGN KEY (FechaKey)
        REFERENCES DimFecha(FechaKey),

    FOREIGN KEY (ProductoKey)
        REFERENCES DimProducto(ProductoKey)
);
```

![06 - Creación de la Tabla de Hechos FactVentas](imagenes/06.png)

---

## 6. Ejecutar el ETL (Stage ➔ Data Mart)

Realizamos el cruce con las dimensiones para obtener las claves sustitutas (*Surrogate Keys*), calculamos la métrica derivada de `Importe` e insertamos el resultado en `FactVentas`.

```sql
INSERT INTO FactVentas
    (VentaID, FechaKey, ProductoKey, Cantidad, Importe)
SELECT
    s.VentaID,
    f.FechaKey,
    p.ProductoKey,
    s.Cantidad,
    s.Cantidad * s.Precio
FROM Stage_Ventas AS s
INNER JOIN DimProducto AS p
    ON s.ProductoID = p.ProductoID
INNER JOIN DimFecha AS f
    ON s.Fecha = f.FechaKey;

SELECT * FROM FactVentas;
```

![07 - Carga de datos mediante ETL en FactVentas](imagenes/07.png)

---

## 7. Consultar el Data Mart (Explotación de Datos)

Consulta de agregación para responder a las preguntas de negocio: unidades vendidas e importe total por producto.

```sql
SELECT
    p.Producto,
    SUM(f.Cantidad) AS UnidadesVendidas,
    SUM(f.Importe) AS TotalVentas
FROM FactVentas AS f
INNER JOIN DimProducto AS p
    ON f.ProductoKey = p.ProductoKey
GROUP BY p.Producto
ORDER BY TotalVentas DESC;
```

![08 - Resultado de la consulta analítica](imagenes/08.png)

---

## 8. Resumen de Componentes Kimball

| Elemento | Objeto SQL Server | Función |
| :--- | :--- | :--- |
| **Stage** | `Stage_Ventas` | Recibir los datos originales sin transformar |
| **Dimensión** | `DimProducto` | Describir atributos de productos (*Surrogate Key*) |
| **Dimensión** | `DimFecha` | Organizar el contexto temporal |
| **Hechos** | `FactVentas` | Almacenar las métricas de negocio (Cantidad e Importe) |
| **ETL** | `INSERT INTO ... SELECT` | Transformar y resolver claves sustitutas |
| **Data Mart** | Modelo en Estrella (*Star Schema*) | Facilitar análisis e inteligencia de negocio |