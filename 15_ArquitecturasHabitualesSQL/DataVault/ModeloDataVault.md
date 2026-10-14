```
Stage_Ventas
   ├── Hub_Cliente ── Sat_Cliente
   ├── Hub_Producto ─ Sat_Producto
   └── Link_Venta ─── Sat_Venta
                         │
                         ▼
                 Vista_Mart_Ventas
```

---

## 1. Arquitectura y Escenario de Negocio


```
Stage_Ventas
   ├── Hub_Cliente ── Sat_Cliente
   ├── Hub_Producto ─ Sat_Producto
   └── Link_Venta ─── Sat_Venta
                         │
                         ▼
                 Vista_Mart_Ventas
```

---

## 2. Preparar el Entorno en SQL Server 2025

Abre SQL Server Management Studio (SSMS), conéctate a la instancia de SQL Server 2025 y crea la base de datos de práctica `PracticaDataVault`.

```sql
USE master;
GO

IF DB_ID(N'PracticaDataVault') IS NULL
    CREATE DATABASE PracticaDataVault;
GO

USE PracticaDataVault;
GO
```


---

## 3. Stage: Recibir los Datos Originales (`Stage_Ventas`)

Creamos una tabla que simula los datos de ventas que llegan de la aplicación de tienda. Las columnas `FechaCarga` y `RecordSource` garantizan la trazabilidad del registro.

```sql
CREATE TABLE dbo.Stage_Ventas (
    VentaID       INT NOT NULL PRIMARY KEY,
    ClienteID     VARCHAR(10) NOT NULL,
    ClienteNombre NVARCHAR(100) NOT NULL,
    ProductoID    VARCHAR(10) NOT NULL,
    ProductoNombre NVARCHAR(100) NOT NULL,
    FechaVenta    DATE NOT NULL,
    Cantidad      INT NOT NULL,
    FechaCarga    DATETIME2(0) NOT NULL,
    RecordSource  VARCHAR(30) NOT NULL
);
GO

INSERT INTO dbo.Stage_Ventas
    (VentaID, ClienteID, ClienteNombre, ProductoID,
     ProductoNombre, FechaVenta, Cantidad, FechaCarga, RecordSource)
VALUES
    (1, 'C01', N'Ana García', 'P01', N'Teclado', '2026-10-01', 2, '2026-10-13T09:00:00', 'TIENDA'),
    (2, 'C02', N'Luis Pérez', 'P02', N'Ratón',   '2026-10-01', 1, '2026-10-13T09:00:00', 'TIENDA'),
    (3, 'C01', N'Ana García', 'P02', N'Ratón',   '2026-10-02', 3, '2026-10-13T09:00:00', 'TIENDA');
GO

SELECT * FROM dbo.Stage_Ventas ORDER BY VentaID;
```

![02 - Ingesta de datos en Stage_Ventas](imagenes/02.png)

---

## 4. Raw Vault: Crear e Ingestar los Hubs (`Hub_Cliente` y `Hub_Producto`)

Un Hub almacena de manera única la clave de negocio (*Business Key*) de una entidad. No contiene atributos descriptivos cambiantes.

```sql
CREATE TABLE dbo.Hub_Cliente (
    HubClienteKey INT IDENTITY(1,1) PRIMARY KEY,
    ClienteID     VARCHAR(10) NOT NULL UNIQUE,
    FechaCarga    DATETIME2(0) NOT NULL,
    RecordSource  VARCHAR(30) NOT NULL
);

CREATE TABLE dbo.Hub_Producto (
    HubProductoKey INT IDENTITY(1,1) PRIMARY KEY,
    ProductoID     VARCHAR(10) NOT NULL UNIQUE,
    FechaCarga     DATETIME2(0) NOT NULL,
    RecordSource   VARCHAR(30) NOT NULL
);
GO

WITH Clientes AS (
    SELECT ClienteID, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ClienteID
               ORDER BY FechaCarga, VentaID
           ) AS rn
    FROM dbo.Stage_Ventas
)
INSERT INTO dbo.Hub_Cliente (ClienteID, FechaCarga, RecordSource)
SELECT ClienteID, FechaCarga, RecordSource
FROM Clientes WHERE rn = 1;

WITH Productos AS (
    SELECT ProductoID, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ProductoID
               ORDER BY FechaCarga, VentaID
           ) AS rn
    FROM dbo.Stage_Ventas
)
INSERT INTO dbo.Hub_Producto (ProductoID, FechaCarga, RecordSource)
SELECT ProductoID, FechaCarga, RecordSource
FROM Productos WHERE rn = 1;

SELECT * FROM dbo.Hub_Cliente;
SELECT * FROM dbo.Hub_Producto;
```

![03 - Creación y carga de los Hubs](imagenes/03.png)

---

## 5. Raw Vault: Crear e Ingestar los Satélites Descriptivos (`Sat_Cliente` y `Sat_Producto`)

Los Satélites almacenan el detalle descriptivo de los registros y preservan la evolución de sus valores a lo largo del tiempo.

```sql
CREATE TABLE dbo.Sat_Cliente (
    HubClienteKey INT NOT NULL,
    FechaCarga    DATETIME2(0) NOT NULL,
    ClienteNombre NVARCHAR(100) NOT NULL,
    RecordSource  VARCHAR(30) NOT NULL,
    CONSTRAINT PK_Sat_Cliente PRIMARY KEY (HubClienteKey, FechaCarga),
    CONSTRAINT FK_Sat_Cliente_Hub FOREIGN KEY (HubClienteKey)
        REFERENCES dbo.Hub_Cliente(HubClienteKey)
);

CREATE TABLE dbo.Sat_Producto (
    HubProductoKey INT NOT NULL,
    FechaCarga     DATETIME2(0) NOT NULL,
    ProductoNombre NVARCHAR(100) NOT NULL,
    RecordSource   VARCHAR(30) NOT NULL,
    CONSTRAINT PK_Sat_Producto PRIMARY KEY (HubProductoKey, FechaCarga),
    CONSTRAINT FK_Sat_Producto_Hub FOREIGN KEY (HubProductoKey)
        REFERENCES dbo.Hub_Producto(HubProductoKey)
);
GO

WITH Clientes AS (
    SELECT ClienteID, ClienteNombre, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ClienteID, FechaCarga
               ORDER BY VentaID
           ) AS rn
    FROM dbo.Stage_Ventas
)
INSERT INTO dbo.Sat_Cliente
    (HubClienteKey, FechaCarga, ClienteNombre, RecordSource)
SELECT h.HubClienteKey, c.FechaCarga, c.ClienteNombre, c.RecordSource
FROM Clientes AS c
JOIN dbo.Hub_Cliente AS h ON h.ClienteID = c.ClienteID
WHERE c.rn = 1;

WITH Productos AS (
    SELECT ProductoID, ProductoNombre, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ProductoID, FechaCarga
               ORDER BY VentaID
           ) AS rn
    FROM dbo.Stage_Ventas
)
INSERT INTO dbo.Sat_Producto
    (HubProductoKey, FechaCarga, ProductoNombre, RecordSource)
SELECT h.HubProductoKey, p.FechaCarga, p.ProductoNombre, p.RecordSource
FROM Productos AS p
JOIN dbo.Hub_Producto AS h ON h.ProductoID = p.ProductoID
WHERE p.rn = 1;

SELECT * FROM dbo.Sat_Cliente;
SELECT * FROM dbo.Sat_Producto;
```

![04 - Creación y carga de los Satellites](imagenes/04.png)

---

## 6. Raw Vault: Crear el Link y Satélite de Ventas (`Link_Venta` y `Sat_Venta`)

El Link registra la relación entre entidades (Cliente y Producto). El Satélite de la Venta almacena las métricas y atributos propios de la transacción (Fecha y Cantidad).

```sql
CREATE TABLE dbo.Link_Venta (
    LinkVentaKey   INT IDENTITY(1,1) PRIMARY KEY,
    VentaID        INT NOT NULL UNIQUE,
    HubClienteKey  INT NOT NULL,
    HubProductoKey INT NOT NULL,
    FechaCarga     DATETIME2(0) NOT NULL,
    RecordSource   VARCHAR(30) NOT NULL,
    CONSTRAINT FK_Link_Cliente FOREIGN KEY (HubClienteKey)
        REFERENCES dbo.Hub_Cliente(HubClienteKey),
    CONSTRAINT FK_Link_Producto FOREIGN KEY (HubProductoKey)
        REFERENCES dbo.Hub_Producto(HubProductoKey)
);

CREATE TABLE dbo.Sat_Venta (
    LinkVentaKey INT NOT NULL,
    FechaCarga   DATETIME2(0) NOT NULL,
    FechaVenta   DATE NOT NULL,
    Cantidad     INT NOT NULL,
    RecordSource VARCHAR(30) NOT NULL,
    CONSTRAINT PK_Sat_Venta PRIMARY KEY (LinkVentaKey, FechaCarga),
    CONSTRAINT FK_Sat_Venta_Link FOREIGN KEY (LinkVentaKey)
        REFERENCES dbo.Link_Venta(LinkVentaKey),
    CONSTRAINT CK_Sat_Venta_Cantidad CHECK (Cantidad > 0)
);
GO

INSERT INTO dbo.Link_Venta
    (VentaID, HubClienteKey, HubProductoKey, FechaCarga, RecordSource)
SELECT s.VentaID, c.HubClienteKey, p.HubProductoKey,
       s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Cliente AS c ON s.ClienteID = c.ClienteID
JOIN dbo.Hub_Producto AS p ON s.ProductoID = p.ProductoID;

INSERT INTO dbo.Sat_Venta
    (LinkVentaKey, FechaCarga, FechaVenta, Cantidad, RecordSource)
SELECT l.LinkVentaKey, s.FechaCarga, s.FechaVenta,
       s.Cantidad, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Link_Venta AS l ON s.VentaID = l.VentaID;

SELECT * FROM dbo.Link_Venta;
SELECT * FROM dbo.Sat_Venta;
```

![05 - Creación y carga de Link y Sat_Venta](imagenes/05.png)

---

## 7. Historización: Simular un Cambio de Datos (`Sat_Cliente`)

Insertamos una nueva versión del cliente `C01` con un cambio de nombre para validar la capacidad de historización sin sobreescribir datos anteriores.

```sql
INSERT INTO dbo.Sat_Cliente
    (HubClienteKey, FechaCarga, ClienteNombre, RecordSource)
SELECT HubClienteKey,
       '2026-10-14T10:00:00',
       N'Ana G. García',
       'TIENDA'
FROM dbo.Hub_Cliente
WHERE ClienteID = 'C01';

SELECT h.ClienteID, s.ClienteNombre, s.FechaCarga
FROM dbo.Hub_Cliente AS h
JOIN dbo.Sat_Cliente AS s ON h.HubClienteKey = s.HubClienteKey
WHERE h.ClienteID = 'C01'
ORDER BY s.FechaCarga;
```

![06 - Registro del cambio de nombre con historización](imagenes/06.png)

---

## 8. Business Vault: Obtener el Nombre Vigente (`BV_ClienteActual`)

Creamos una vista que implementa la regla de negocio para obtener la versión más reciente de cada cliente mediante `ROW_NUMBER()`.

```sql
CREATE VIEW dbo.BV_ClienteActual AS
WITH Versiones AS (
    SELECT h.ClienteID,
           s.ClienteNombre,
           s.FechaCarga,
           ROW_NUMBER() OVER (
               PARTITION BY h.ClienteID
               ORDER BY s.FechaCarga DESC
           ) AS rn
    FROM dbo.Hub_Cliente AS h
    JOIN dbo.Sat_Cliente AS s
      ON s.HubClienteKey = h.HubClienteKey
)
SELECT ClienteID, ClienteNombre, FechaCarga
FROM Versiones
WHERE rn = 1;
GO

SELECT * FROM dbo.BV_ClienteActual ORDER BY ClienteID;
```

![07 - Consulta de la vista Business Vault BV_ClienteActual](imagenes/07.png)

---

## 9. Data Mart: Vista para Analizar Ventas (`Vista_Mart_Ventas`)

Creamos la vista de consumo uniendo los Hubs, Links, Satélites y la vista del Business Vault para exponer una estructura sencilla de consulta para los analistas de datos.

```sql
CREATE VIEW dbo.Vista_Mart_Ventas AS
WITH ProductoActual AS (
    SELECT h.HubProductoKey,
           s.ProductoNombre,
           ROW_NUMBER() OVER (
               PARTITION BY h.HubProductoKey
               ORDER BY s.FechaCarga DESC
           ) AS rn
    FROM dbo.Hub_Producto AS h
    JOIN dbo.Sat_Producto AS s
      ON s.HubProductoKey = h.HubProductoKey
),
VentaActual AS (
    SELECT LinkVentaKey, FechaVenta, Cantidad,
           ROW_NUMBER() OVER (
               PARTITION BY LinkVentaKey
               ORDER BY FechaCarga DESC
           ) AS rn
    FROM dbo.Sat_Venta
)
SELECT l.VentaID,
       v.FechaVenta,
       c.ClienteNombre,
       p.ProductoNombre,
       v.Cantidad
FROM dbo.Link_Venta AS l
JOIN dbo.Hub_Cliente AS hc
  ON hc.HubClienteKey = l.HubClienteKey
JOIN dbo.BV_ClienteActual AS c
  ON c.ClienteID = hc.ClienteID
JOIN ProductoActual AS p
  ON p.HubProductoKey = l.HubProductoKey AND p.rn = 1
JOIN VentaActual AS v
  ON v.LinkVentaKey = l.LinkVentaKey AND v.rn = 1;
GO

SELECT * FROM dbo.Vista_Mart_Ventas ORDER BY VentaID;
```

![08 - Vista de consumo Vista_Mart_Ventas](imagenes/08.png)

### Consulta Analítica de Negocio

```sql
SELECT ProductoNombre,
       SUM(Cantidad) AS UnidadesVendidas
FROM dbo.Vista_Mart_Ventas
GROUP BY ProductoNombre
ORDER BY UnidadesVendidas DESC;
```

![09 - Unidades vendidas por producto](imagenes/09.png)

---

## 10. Comprobación Final

Ejecutamos una consulta de validación de volumen para verificar la cantidad de registros alojados en cada una de las tablas del Raw Vault.

```sql
SELECT 'Hub_Cliente' AS Tabla, COUNT(*) AS Filas FROM dbo.Hub_Cliente
UNION ALL SELECT 'Hub_Producto', COUNT(*) FROM dbo.Hub_Producto
UNION ALL SELECT 'Sat_Cliente', COUNT(*) FROM dbo.Sat_Cliente
UNION ALL SELECT 'Sat_Producto', COUNT(*) FROM dbo.Sat_Producto
UNION ALL SELECT 'Link_Venta', COUNT(*) FROM dbo.Link_Venta
UNION ALL SELECT 'Sat_Venta', COUNT(*) FROM dbo.Sat_Venta;
```

![10 - Recuento final de registros por tabla](imagenes/10.png)

---


## 11. Preguntas

### 1. ¿Qué información almacena un Hub y qué información almacena un Satellite?

* **Hub:** Almacena únicamente las **claves de negocio únicas** (*Business Keys*, como `ClienteID` o `ProductoID`), junto con la metadata mínima de auditoría (`FechaCarga` y `RecordSource`). No guarda nombres, precios ni ningún atributo descriptivo que pueda cambiar.
* **Satellite:** Almacena todo el **detalle descriptivo que varía con el tiempo** (por ejemplo, `ClienteNombre`, `ProductoNombre`). Cada registro en un Satellite va vinculado a la clave del Hub correspondiente y lleva una marca temporal (`FechaCarga`) para guardar el historial completo.

---

### 2. ¿Por qué `Link_Venta` necesita referencias a los Hubs de cliente y producto?

Porque la función principal de un **Link** en Data Vault es representar la relación o transacción entre dos o más entidades de negocio. Para poder responder a la pregunta de *quién compró qué*, `Link_Venta` debe enlazar la clave del cliente (`HubClienteKey`) con la clave del producto (`HubProductoKey`).

---

### 3. ¿Qué ocurre con el valor antiguo del nombre de Ana después de insertar la nueva versión?

No se borra ni se sobrescribe. El valor antiguo (`Ana García`) permanece intacto en `Sat_Cliente` con su fecha de carga original (`2026-10-13`). Al añadir la nueva fila con `Ana G. García` y fecha `2026-10-14`, ambas versiones conviven en la tabla, manteniendo así la auditoría e historial completo de cambios.

---

### 4. ¿Por qué el Business Vault puede usar una vista sin copiar físicamente los datos?

Porque una vista es una **consulta almacenada de manera lógica**. Cada vez que ejecutas la vista, esta consulta los Satellites subyacentes en tiempo real y aplica la regla de negocio (como filtrar con `ROW_NUMBER()` la versión más reciente). Esto evita duplicar espacio en disco y garantiza que el Business Vault siempre devuelva los datos más actualizados sin necesidad de procesos de carga adicionales.

---

### 5. ¿Qué diferencia existe entre una vista de Data Mart y un Data Mart dimensional con tablas de hechos y dimensiones?

* **Vista de Data Mart (Capa Lógica):** No almacena datos físicos; lee directamente las tablas del Raw/Business Vault al ejecutar la consulta. No ocupa almacenamiento extra y evita procesos ETL complejos, pero en volúmenes masivos de datos puede resentirse el rendimiento.
* **Data Mart Dimensional (Capa Física):** Consiste en tablas físicas (`FactVentas`, `DimCliente`, `DimProducto`) en esquema en estrella o copo de nieve. Requiere procesos de carga (ETL/ELT) y ocupa espacio en disco, pero está totalmente optimizado para consultas analíticas rápidas y herramientas de BI como Power BI o Tableau.

---

### 6. ¿Por qué `FechaCarga` es importante para la trazabilidad?

`FechaCarga` registra el instante exacto en que un registro ingresó al Data Warehouse. Es clave para:
1. **Auditoría:** Saber cuándo se procesó cada dato.
2. **Historización:** Determinar la secuencia cronológica de cambios en los Satélites.
3. **Análisis puntual (*Point-in-Time*):** Reconstruir exactamente cómo se veían los datos en cualquier fecha del pasado.
---

## 12. Ejercicio

### 1. Ingesta del Nuevo Registro en Stage (`Stage_Ventas`)

```sql
INSERT INTO dbo.Stage_Ventas
    (VentaID, ClienteID, ClienteNombre, ProductoID,
     ProductoNombre, FechaVenta, Cantidad, FechaCarga, RecordSource)
VALUES
    (4, 'C02', N'Luis Pérez', 'P01', N'Teclado', '2026-10-03', 5, '2026-10-14T11:00:00', 'TIENDA');
GO

SELECT * FROM dbo.Stage_Ventas WHERE VentaID = 4;
GO
```

![11 - Inserción del registro VentaID 4 en Stage_Ventas](imagenes/11.png)

---

### 2. Carga Incremental en Hubs (`Hub_Cliente` y `Hub_Producto`)

```sql
-- Carga incremental en Hub_Cliente
WITH NuevosClientes AS (
    SELECT ClienteID, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ClienteID 
               ORDER BY FechaCarga, VentaID
           ) AS rn
    FROM dbo.Stage_Ventas AS s
    WHERE NOT EXISTS (
        SELECT 1 
        FROM dbo.Hub_Cliente AS h 
        WHERE h.ClienteID = s.ClienteID
    )
)
INSERT INTO dbo.Hub_Cliente (ClienteID, FechaCarga, RecordSource)
SELECT ClienteID, FechaCarga, RecordSource
FROM NuevosClientes
WHERE rn = 1;

-- Carga incremental en Hub_Producto
WITH NuevosProductos AS (
    SELECT ProductoID, FechaCarga, RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY ProductoID 
               ORDER BY FechaCarga, VentaID
           ) AS rn
    FROM dbo.Stage_Ventas AS s
    WHERE NOT EXISTS (
        SELECT 1 
        FROM dbo.Hub_Producto AS h 
        WHERE h.ProductoID = s.ProductoID
    )
)
INSERT INTO dbo.Hub_Producto (ProductoID, FechaCarga, RecordSource)
SELECT ProductoID, FechaCarga, RecordSource
FROM NuevosProductos
WHERE rn = 1;
GO

SELECT * FROM dbo.Hub_Cliente;
SELECT * FROM dbo.Hub_Producto;
GO
```

![12 - Estado de Hub_Cliente y Hub_Producto tras la carga incremental](imagenes/12.png)

---

### 3. Carga Incremental en Satélites (`Sat_Cliente` y `Sat_Producto`)

```sql
-- Carga incremental en Sat_Cliente (solo cambios de nombre o nuevos clientes)
WITH UltimoSatCliente AS (
    SELECT HubClienteKey, ClienteNombre,
           ROW_NUMBER() OVER (
               PARTITION BY HubClienteKey 
               ORDER BY FechaCarga DESC
           ) AS rn
    FROM dbo.Sat_Cliente
),
NuevasVersionesCliente AS (
    SELECT h.HubClienteKey, s.FechaCarga, s.ClienteNombre, s.RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY h.HubClienteKey, s.FechaCarga 
               ORDER BY s.VentaID
           ) AS rn
    FROM dbo.Stage_Ventas AS s
    JOIN dbo.Hub_Cliente AS h ON h.ClienteID = s.ClienteID
    LEFT JOIN UltimoSatCliente AS ult 
      ON ult.HubClienteKey = h.HubClienteKey AND ult.rn = 1
    WHERE ult.HubClienteKey IS NULL OR ult.ClienteNombre <> s.ClienteNombre
)
INSERT INTO dbo.Sat_Cliente (HubClienteKey, FechaCarga, ClienteNombre, RecordSource)
SELECT HubClienteKey, FechaCarga, ClienteNombre, RecordSource
FROM NuevasVersionesCliente
WHERE rn = 1;

-- Carga incremental en Sat_Producto (solo cambios de nombre o nuevos productos)
WITH UltimoSatProducto AS (
    SELECT HubProductoKey, ProductoNombre,
           ROW_NUMBER() OVER (
               PARTITION BY HubProductoKey 
               ORDER BY FechaCarga DESC
           ) AS rn
    FROM dbo.Sat_Producto
),
NuevasVersionesProducto AS (
    SELECT h.HubProductoKey, s.FechaCarga, s.ProductoNombre, s.RecordSource,
           ROW_NUMBER() OVER (
               PARTITION BY h.HubProductoKey, s.FechaCarga 
               ORDER BY s.VentaID
           ) AS rn
    FROM dbo.Stage_Ventas AS s
    JOIN dbo.Hub_Producto AS p ON p.ProductoID = s.ProductoID
    LEFT JOIN UltimoSatProducto AS ult 
      ON ult.HubProductoKey = p.HubProductoKey AND ult.rn = 1
    WHERE ult.HubProductoKey IS NULL OR ult.ProductoNombre <> s.ProductoNombre
)
INSERT INTO dbo.Sat_Producto (HubProductoKey, FechaCarga, ProductoNombre, RecordSource)
SELECT HubProductoKey, FechaCarga, ProductoNombre, RecordSource
FROM NuevasVersionesProducto
WHERE rn = 1;
GO

SELECT * FROM dbo.Sat_Cliente;
SELECT * FROM dbo.Sat_Producto;
GO
```

![13 - Comprobación de Sat_Cliente y Sat_Producto sin cambios redundantes](imagenes/13.png)

---

### 4. Carga Incremental en Link y Satélite (`Link_Venta` y `Sat_Venta`)

```sql
-- Carga incremental en Link_Venta
INSERT INTO dbo.Link_Venta (VentaID, HubClienteKey, HubProductoKey, FechaCarga, RecordSource)
SELECT s.VentaID, c.HubClienteKey, p.HubProductoKey, s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Cliente AS c ON s.ClienteID = c.ClienteID
JOIN dbo.Hub_Producto AS p ON s.ProductoID = p.ProductoID
WHERE NOT EXISTS (
    SELECT 1 
    FROM dbo.Link_Venta AS l 
    WHERE l.VentaID = s.VentaID
);

-- Carga incremental en Sat_Venta
INSERT INTO dbo.Sat_Venta (LinkVentaKey, FechaCarga, FechaVenta, Cantidad, RecordSource)
SELECT l.LinkVentaKey, s.FechaCarga, s.FechaVenta, s.Cantidad, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Link_Venta AS l ON s.VentaID = l.VentaID
WHERE NOT EXISTS (
    SELECT 1 
    FROM dbo.Sat_Venta AS sv 
    WHERE sv.LinkVentaKey = l.LinkVentaKey 
      AND sv.FechaCarga = s.FechaCarga
);
GO

SELECT * FROM dbo.Link_Venta;
SELECT * FROM dbo.Sat_Venta;
GO
```

![14 - Carga del nuevo evento en Link_Venta y Sat_Venta](imagenes/14.png)

---

## 5. Verificación de Resultados y Consumo en Data Mart

```sql
-- 1. Recuento global de filas por tabla
SELECT 'Hub_Cliente' AS Tabla, COUNT(*) AS Filas FROM dbo.Hub_Cliente
UNION ALL SELECT 'Hub_Producto', COUNT(*) FROM dbo.Hub_Producto
UNION ALL SELECT 'Sat_Cliente', COUNT(*) FROM dbo.Sat_Cliente
UNION ALL SELECT 'Sat_Producto', COUNT(*) FROM dbo.Sat_Producto
UNION ALL SELECT 'Link_Venta', COUNT(*) FROM dbo.Link_Venta
UNION ALL SELECT 'Sat_Venta', COUNT(*) FROM dbo.Sat_Venta;

-- 2. Consulta de detalle del Data Mart
SELECT * FROM dbo.Vista_Mart_Ventas ORDER BY VentaID;

-- 3. Agregación de ventas por producto
SELECT ProductoNombre,
       SUM(Cantidad) AS UnidadesVendidas
FROM dbo.Vista_Mart_Ventas
GROUP BY ProductoNombre
ORDER BY UnidadesVendidas DESC;
```

![15 - Recuento global de filas en las tablas del Raw Vault](imagenes/15.png)


---

### 6. Resumen de Recuento de Filas

| Tabla Objeto | Filas Totales |
| :--- | :---: |
| **Hub_Cliente** | **2** |
| **Hub_Producto** | **2** |
| **Sat_Cliente** | **3** |
| **Sat_Producto** | **2** |
| **Link_Venta** | **4** |
| **Sat_Venta** | **4** |
---

## 13. Resumen de Componentes Data Vault

| Elemento | Objeto SQL Server | Función |
| :--- | :--- | :--- |
| **Stage** | `Stage_Ventas` | Recibir los datos crudos del sistema origen con fecha de carga y origen. |
| **Hub** | `Hub_Cliente`, `Hub_Producto` | Almacenar las claves de negocio únicas (*Business Keys*). |
| **Satellite** | `Sat_Cliente`, `Sat_Producto` | Registrar los atributos descriptivos e historizar sus cambios en el tiempo. |
| **Link** | `Link_Venta` | Almacenar la relación entre entidades de negocio. |
| **Satellite de Link** | `Sat_Venta` | Almacenar las métricas y atributos específicos de la transacción. |
| **Business Vault** | `BV_ClienteActual` | Aplicar reglas de negocio para obtener la versión vigente del cliente. |
| **Data Mart** | `Vista_Mart_Ventas` | Exponer la capa de consumo final para reportería y análisis. |