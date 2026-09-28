/*
    View: vw_ProductSalesAnalysis
    Purpose: Provides product sales quantities, revenue, pricing, and order counts.
    Author: Development Team
*/

CREATE OR ALTER VIEW dbo.vw_ProductSalesAnalysis
AS
SELECT
    p.ProductID,
    p.Name AS ProductName,
    pc.Name AS CategoryName,
    COALESCE(SUM(sod.OrderQty), 0) AS TotalQuantitySold,
    COALESCE(SUM(sod.LineTotal), 0.00) AS TotalRevenue,
    AVG(sod.UnitPrice) AS AverageSalePrice,
    COUNT(DISTINCT soh.SalesOrderID) AS NumberOfOrders
FROM SalesLT.Product AS p
LEFT JOIN SalesLT.ProductCategory AS pc
    ON pc.ProductCategoryID = p.ProductCategoryID
LEFT JOIN SalesLT.SalesOrderDetail AS sod
    ON sod.ProductID = p.ProductID
LEFT JOIN SalesLT.SalesOrderHeader AS soh
    ON soh.SalesOrderID = sod.SalesOrderID
GROUP BY
    p.ProductID,
    p.Name,
    pc.Name;
GO