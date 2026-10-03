### Ejemplo 1
NON-RECURSIVE CTE
```sql
-- Step1: Find the total Sales Per Customer (Standalone CTE)
WITH CTE_Total_Sales AS
(
    SELECT
        CustomerID,
        SUM(Sales) AS TotalSales
    FROM Sales.Orders
    GROUP BY CustomerID
)
-- Step2: Find the last order date for each customer (Standalone CTE)
, CTE_Last_Order AS
(
    SELECT
        CustomerID,
        MAX(OrderDate) AS Last_Order
    FROM Sales.Orders
    GROUP BY CustomerID
)
-- Step3: Rank Customers based on Total Sales Per Customer (Nested CTE)
, CTE_Customer_Rank AS
(
    SELECT
        CustomerID,
        TotalSales,
        RANK() OVER (ORDER BY TotalSales DESC) AS CustomerRank
    FROM CTE_Total_Sales
)
-- Step4: segment customers based on their total sales (Nested CTE)
, CTE_Customer_Segments AS
(
    SELECT
        CustomerID,
        TotalSales,
        CASE 
            WHEN TotalSales > 100 THEN 'High'
            WHEN TotalSales > 80  THEN 'Medium'
            ELSE 'Low'
        END AS CustomerSegments
    FROM CTE_Total_Sales
)
-- Main Query
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    cts.TotalSales,
    clo.Last_Order,
    ccr.CustomerRank,
    ccs.CustomerSegments
FROM Sales.Customers AS c
LEFT JOIN CTE_Total_Sales AS cts
    ON cts.CustomerID = c.CustomerID
LEFT JOIN CTE_Last_Order AS clo
    ON clo.CustomerID = c.CustomerID
LEFT JOIN CTE_Customer_Rank AS ccr
    ON ccr.CustomerID = c.CustomerID
LEFT JOIN CTE_Customer_Segments AS ccs
    ON ccs.CustomerID = c.CustomerID;
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejemplo 2 RECURSIVE CTE | GENERATE SEQUENCE
Generate a sequence of numbers from 1 to 20.
```sql
WITH Series AS (
    -- Anchor Query
    SELECT 1 AS MyNumber
    UNION ALL
    -- Recursive Query
    SELECT MyNumber + 1
    FROM Series
    WHERE MyNumber < 20
)
-- Main Query
SELECT *
FROM Series
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejemplo 3 RECURSIVE CTE | GENERATE SEQUENCE
Generate a sequence of numbers from 1 to 1000
```sql
WITH Series AS
(
    -- Anchor Query
    SELECT 1 AS MyNumber
    UNION ALL
    -- Recursive Query
    SELECT MyNumber + 1
    FROM Series
    WHERE MyNumber < 1000
)
-- Main Query
SELECT *
FROM Series
OPTION (MAXRECURSION 5000);
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejemplo 4 RECURSIVE CTE | BUILD HIERARCHY
Build the employee hierarchy by displaying each employee's level within the organization.
   - Anchor Query: Select employees with no manager.
   - Recursive Query: Select subordinates and increment the level.
```sql
WITH CTE_Emp_Hierarchy AS
(
    -- Anchor Query: Top-level employees (no manager)
    SELECT
        EmployeeID,
        FirstName,
        ManagerID,
        1 AS Level
    FROM Sales.Employees
    WHERE ManagerID IS NULL
    UNION ALL
    -- Recursive Query: Get subordinate employees and increment level
    SELECT
        e.EmployeeID,
        e.FirstName,
        e.ManagerID,
        Level + 1
    FROM Sales.Employees AS e
    INNER JOIN CTE_Emp_Hierarchy AS ceh
        ON e.ManagerID = ceh.EmployeeID
)
-- Main Query
SELECT *
FROM CTE_Emp_Hierarchy;
```
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### CTE recursiva EXTRA
Calendario Diario de Ventas. Generador de Fechas y consulta final.
```sql
WITH CalendarioEnero AS (
    SELECT CAST('2025-01-01' AS DATE) AS Fecha
    
    UNION ALL
    
    SELECT DATEADD(DAY, 1, Fecha)
    FROM CalendarioEnero
    WHERE Fecha < '2025-01-31'
)
SELECT 
    c.Fecha,
    ISNULL(COUNT(o.OrderID), 0) AS TotalPedidos,
    ISNULL(SUM(o.Sales), 0) AS TotalVentas
FROM CalendarioEnero AS c
LEFT JOIN Sales.Orders AS o 
    ON c.Fecha = o.OrderDate
GROUP BY c.Fecha
ORDER BY c.Fecha;
```
![Captura Ejercicio 5](imagenes/05.png)<br>