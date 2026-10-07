--Pregunta 1
SELECT
f.factura_id,
f.fecha_emision,
cl.razon_social,
cl.pais,
u.nombre AS unidad, 
cu.nombre AS cuenta, 
f.importe
FROM facturas f
INNER JOIN clientes cl ON f.cliente_id = cl.cliente_id
INNER JOIN unidades u ON f.unidad_id = u.unidad_id
INNER JOIN cuentas cu ON f.cuenta_id = cu.cuenta_id
WHERE cl.pais != 'ES'
AND f.fecha_emision BETWEEN N'2026-07-01' AND N'2026-09-30'
AND f.importe >= 80000
ORDER BY importe DESC;

--Pregunta 2
SELECT
f.factura_id,
cl.razon_social,
f.fecha_emision,
f.importe
FROM facturas f
INNER JOIN clientes cl ON f.cliente_id = cl.cliente_id
WHERE importe > (
	SELECT AVG(importe)*2.0 FROM facturas
)
ORDER BY importe DESC;

--Pregunta 3
SELECT 
c.metodo,
COUNT(*) AS cobros,
SUM(importe) AS importe_cobrado
FROM cobros c
WHERE c.factura_id IN(
	SELECT factura_id
	FROM facturas f
	WHERE f.cliente_id IN(
		SELECT cliente_id
		FROM clientes c
		WHERE c.gestor_id IN (
			SELECT empleado_id
            FROM empleados
            WHERE puesto = N'Comercial'	
		)
	)
)
GROUP BY c.metodo
ORDER BY importe_cobrado DESC;

--Pregunta 4
WITH importe_cobrado_por_factura AS(
	SELECT 
	factura_id,
	SUM (importe) AS importe_por_factura
	FROM cobros
	GROUP BY factura_id
)
SELECT 
f.factura_id,
cl.razon_social,
f.importe,
i.importe_por_factura AS cobrado,
(f.importe-i.importe_por_factura) AS pendiente
FROM importe_cobrado_por_factura i
INNER JOIN facturas f ON i.factura_id = f.factura_id
INNER JOIN dbo.clientes cl ON f.cliente_id = cl.cliente_id
WHERE i.importe_por_factura < f.importe
ORDER BY pendiente DESC, factura_id;

--Pregunta 5
WITH facturas_t3 AS(
	SELECT factura_id, cliente_id
	FROM facturas
	WHERE fecha_emision BETWEEN N'2026-07-01' AND N'2026-09-30'
),
enriquecidas AS(
	SELECT f.factura_id, c.pais, c.segmento
	FROM facturas_t3 f
	INNER JOIN clientes c ON f.cliente_id = c.cliente_id
),
por_segmento AS(
	SELECT e.pais, e.segmento, COUNT(*) AS facturas, SUM(f.importe) AS importe
	FROM enriquecidas e
	INNER JOIN facturas f ON e.factura_id = f.factura_id
	GROUP BY e.pais, e.segmento
	HAVING SUM(f.importe) > 200000
)
SELECT pais, segmento, facturas, importe
FROM por_segmento
ORDER BY importe DESC

--Pregunta 6
WITH arbol AS(
	SELECT unidad_id, unidad_padre_id, nombre, tipo,
	0 AS nivel,
	CAST(nombre AS nvarchar(200)) AS ruta
	FROM unidades
	WHERE unidad_padre_id IS NULL

	UNION ALL

	SELECT u.unidad_id, u.unidad_padre_id, u.nombre, u.tipo,
	a.nivel + 1,
	CAST(a.ruta + N' > ' + u.nombre AS nvarchar(200)) AS ruta
	FROM unidades u
	JOIN arbol a ON u.unidad_padre_id = a.unidad_id
)
SELECT unidad_id, nombre, tipo, nivel, ruta
FROM arbol
ORDER BY ruta;

--Pregunta 7
CREATE OR ALTER VIEW dbo.vw_cuenta_resultados
AS
SELECT 
    p.ejercicio,
    p.trimestre,
    c.tipo,
    c.nombre AS cuenta,
    f.importe
FROM dbo.facturas f
JOIN dbo.cuentas c ON f.cuenta_id = c.cuenta_id
JOIN dbo.presupuestos pr ON f.cuenta_id = pr.cuenta_id AND f.unidad_id = pr.unidad_id
JOIN dbo.periodos p ON pr.periodo_id = p.periodo_id

UNION ALL

SELECT 
    p.ejercicio,
    p.trimestre,
    c.tipo,
    c.nombre AS cuenta,
    g.importe
FROM dbo.gastos g
JOIN dbo.cuentas c ON g.cuenta_id = c.cuenta_id
JOIN dbo.presupuestos pr ON g.cuenta_id = pr.cuenta_id AND g.unidad_id = pr.unidad_id
JOIN dbo.periodos p ON pr.periodo_id = p.periodo_id;
GO

SELECT 
    trimestre,
    tipo,
    SUM(importe) AS importe_total
FROM dbo.vw_cuenta_resultados
WHERE ejercicio = 2026
GROUP BY trimestre, tipo
ORDER BY trimestre, tipo;
GO

--Pregunta 8
CREATE OR ALTER VIEW vw_presupuesto_gastos 
AS
SELECT 
	pe.ejercicio, 
	pe.trimestre, 
	u.nombre AS unidad,
	cu.nombre AS cuenta,
	pr.importe AS presupuesto,
	COALESCE(SUM(g.importe),0) AS gasto_real,
	(COALESCE(SUM(g.importe),0) - pr.importe) AS desviacion
FROM presupuestos pr
	INNER JOIN periodos pe ON g.fecha >= pe.fecha_inicio AND g.fecha <= pe.fecha_fin
	INNER JOIN cuentas cu ON pr.cuenta_id = cu.cuenta_id 
	INNER JOIN unidades u ON pr.unidad_id = u.unidad_id
	INNER JOIN gastos g ON u.unidad_id = g.unidad_id
WHERE cu.tipo = N'Gasto'
	AND fecha_inicio > N'2026-01-01' AND fecha_fin < N'2026-12-31'
GROUP BY u.nombre ,pe.ejercicio, pe.trimestre, cu.nombre,pr.importe
GO

SELECT unidad, cuenta, presupuesto, gasto_real, desviacion
FROM vw_presupuesto_gastos
WHERE trimestre = 3
AND gasto_real > presupuesto + 5000
ORDER BY unidad