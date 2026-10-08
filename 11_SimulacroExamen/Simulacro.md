# Sección 1 · Consultas con JOIN

### Ejercicio 1
**JOIN múltiple (INNER JOIN) con filtros**<br>
El equipo de Datos va a construir la tabla de hechos de ventas internacionales. Antes de automatizar la carga, Tomás te pide comprobar a mano que las facturas cruzan correctamente con sus tres dimensiones: cliente, unidad y cuenta.

Muestra las facturas emitidas en el **T3 de 2026** a clientes de **fuera de España** cuyo importe sea de **al menos 80.000 €**.

- Columnas: `factura_id`, `fecha_emision`, `razon_social`, `pais`, `unidad` (nombre de la unidad), `cuenta` (nombre de la cuenta), `importe`.
- Orden: de mayor a menor importe
```sql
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
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---
# Sección 2 · Subconsultas

### Ejercicio 2
**Subconsulta escalar**<br>
Antes de publicar la facturación en la capa de consumo, el pipeline debe señalar los valores atípicos para que alguien los revise.

Con una **subconsulta escalar**, lista las facturas cuyo importe supera **el doble del importe medio** de todas las facturas.

- Columnas: `factura_id`, `razon_social`, `fecha_emision`, `importe`.
- Orden: de mayor a menor importe.
```sql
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
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
**Subconsultas anidadas (IN)**<br>
Riesgos sospecha que los cobros de la cartera que gestionan los empleados con puesto `Comercial` no están bien conciliados y pide una cifra de control antes de lanzar el proceso de conciliación.

**Sin usar `JOIN`**, con subconsultas anidadas a **tres niveles** (cobros → facturas → clientes → empleados), obtén por método de cobro el número de cobros y el importe total cobrado en facturas de clientes cuyo gestor tiene el puesto `Comercial`.

- Columnas: `metodo`, `cobros`, `importe_cobrado`.
- Orden: de mayor a menor importe cobrado.
```sql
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
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

# Sección 3 · CTE

### Ejercicio 4
**CTE (Common Table Expression)**<br>
El cálculo «importe cobrado por factura» se va a reutilizar en varios procesos del equipo, así que conviene aislarlo como un paso con nombre.

Define una **CTE** que obtenga el importe cobrado de cada factura y úsala para listar las facturas con **cobro parcial**: han recibido algún cobro, pero no están totalmente cobradas.

- Columnas: `factura_id`, `razon_social`, `importe`, `cobrado`, `pendiente`.
- Orden: de mayor a menor saldo pendiente y, en caso de empate, por `factura_id`.
```sql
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
```
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
**CTEs encadenadas**<br>
El equipo comercial quiere saber en qué países y segmentos de cliente se concentró la facturación del T3.

Resuélvelo como un pipeline de **CTE encadenadas**, donde cada una se apoya en la anterior:

1. `facturas_t3`: las facturas emitidas en el T3 de 2026.
2. `enriquecidas`: las facturas anteriores con el país y el segmento de su cliente.
3. `por_segmento`: número de facturas e importe por país y segmento.

La consulta final muestra las combinaciones de país y segmento que facturaron **200.000 € o más**.

- Columnas: `pais`, `segmento`, `facturas`, `importe`.
- Orden: de mayor a menor importe.
```sql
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
```
![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
**CTE recursiva (jerarquía de unidades)**<br>
Para la dimensión organizativa del modelo analítico hay que aplanar la jerarquía que guarda `dbo.unidades`, de modo que cada unidad lleve su profundidad y su ruta completa.

Con una **CTE recursiva** que parta de la unidad raíz, devuelve todas las unidades con su nivel (la raíz es el nivel 0) y su ruta, separando los nombres con `>`.

- Columnas: `unidad_id`, `nombre`, `tipo`, `nivel`, `ruta`.
- Orden: por `ruta`.
```sql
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
```
![Captura Ejercicio 6](imagenes/06.png)<br>

---

# Sección 4 · Vistas

### Ejercicio 7
**Vista con UNION ALL**<br>
Hugo Barrios, **Financial Analyst**, monta cada trimestre la cuenta de resultados del grupo en su herramienta de BI. No debe consultar las tablas base ni conocer cómo se cruzan.

Crea la vista `dbo.vw_cuenta_resultados` con una fila por ejercicio, trimestre y cuenta.

- Columnas: `ejercicio`, `trimestre`, `tipo`, `cuenta` (nombre de la cuenta), `importe`.
- La vista reúne los dos tipos de movimiento: las facturas (por `fecha_emision`) y los gastos (por `fecha`).

**Comprobación:** importe total por trimestre y tipo, ordenado por `trimestre` y `tipo`.
```sql
CREATE OR ALTER VIEW dbo.vw_cuenta_resultados
AS
SELECT
YEAR(f.fecha_emision) AS ejercicio, 
DATEPART(QUARTER, f.fecha_emision) AS trimestre,
N'Ingreso' AS tipo, 
cu.nombre AS cuenta, 
SUM(f.importe)AS importe
FROM facturas f
INNER JOIN cuentas cu ON f.cuenta_id = cu.cuenta_id
GROUP BY 
    YEAR(f.fecha_emision),
    DATEPART(QUARTER, f.fecha_emision),
    cu.nombre

UNION ALL

SELECT
YEAR(g.fecha) AS ejercicio,
DATEPART(QUARTER, g.fecha) AS trimestre,
N'Gasto' AS tipo, 
cu.nombre AS cuenta, 
SUM(g.importe) AS importe
FROM gastos g
INNER JOIN cuentas cu ON cu.cuenta_id = g.cuenta_id
GROUP BY 
    YEAR(g.fecha),
    DATEPART(QUARTER, g.fecha),
    cu.nombre;
GO
SELECT 
trimestre,
tipo,
SUM(importe) AS importe
FROM dbo.vw_cuenta_resultados
GROUP BY 
    trimestre, 
    tipo
ORDER BY trimestre, tipo
```
![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
**Vista con agregación (presupuesto vs. gasto real)**<br>
Clara Mendiola, **Budget Analyst**, hace el seguimiento del presupuesto de gastos y necesita comparar cada línea presupuestada con lo realmente gastado.

Crea la vista `dbo.vw_presupuesto_gastos` con una fila por cada línea de `dbo.presupuestos` cuya cuenta sea de tipo `Gasto`.

- Columnas: `ejercicio`, `trimestre`, `unidad`, `cuenta`, `presupuesto`, `gasto_real`, `desviacion`.
- `gasto_real`: suma de los gastos del mismo trimestre, unidad y cuenta. Si una línea no tiene gastos, vale 0.
- `desviacion` = gasto real − presupuesto.
- Sugerencia: calcula primero, en una CTE, el gasto real por periodo, unidad y cuenta, y únelo después con el presupuesto.

**Comprobación:** líneas del T3 de 2026 cuyo gasto real supera al presupuesto en más de 5.000 €, de mayor a menor desviación.
```sql
CREATE OR ALTER VIEW dbo.vw_presupuesto_gastos AS
WITH GastosAgrupados AS (
    -- Calculamos el gasto real por periodo, unidad y cuenta
    SELECT 
        p.periodo_id,
        g.unidad_id,
        g.cuenta_id,
        SUM(g.importe) AS gasto_real
    FROM dbo.gastos g
    JOIN dbo.periodos p ON g.fecha BETWEEN p.fecha_inicio AND p.fecha_fin
    GROUP BY p.periodo_id, g.unidad_id, g.cuenta_id
)
SELECT 
    per.ejercicio,
    per.trimestre,
    u.nombre AS unidad,
    c.nombre AS cuenta,
    pre.importe AS presupuesto,
    ISNULL(ga.gasto_real, 0) AS gasto_real,
    ISNULL(ga.gasto_real, 0) - pre.importe AS desviacion
FROM dbo.presupuestos pre
JOIN dbo.periodos per ON pre.periodo_id = per.periodo_id
JOIN dbo.unidades u ON pre.unidad_id = u.unidad_id
JOIN dbo.cuentas c ON pre.cuenta_id = c.cuenta_id
LEFT JOIN GastosAgrupados ga 
    ON pre.periodo_id = ga.periodo_id 
   AND pre.unidad_id = ga.unidad_id 
   AND pre.cuenta_id = ga.cuenta_id
WHERE c.tipo = 'Gasto';
GO


SELECT 
    unidad,
    cuenta,
    presupuesto,
    gasto_real,
    desviacion
FROM dbo.vw_presupuesto_gastos
WHERE ejercicio = 2026 
  AND trimestre = 3 
  AND desviacion > 5000
ORDER BY desviacion DESC;
```
![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejercicio 9
**Vista (riesgo de cliente)**<br>
Iván Calvo, **Risk Analyst**, revisa cada semana la exposición de crédito de los clientes y necesita una única fuente fiable para su informe.

Crea la vista `dbo.vw_riesgo_cliente` con una fila por cliente, **incluidos los que no tienen facturas**.

- Columnas: `cliente_id`, `razon_social`, `rating`, `limite_credito`, `exposicion`, `saldo_vencido`.
- `exposicion`: suma de los saldos pendientes del cliente (0 si no tiene facturas).
- `saldo_vencido`: parte de la exposición que corresponde a facturas con vencimiento anterior a la fecha de corte (0 si no tiene).
- Sugerencia: apóyate en dos CTE, una con el importe cobrado por factura y otra con el saldo pendiente de cada factura.

**Comprobación:** clientes cuya exposición supera su límite de crédito, de mayor a menor exposición.
```sql
CREATE OR ALTER VIEW dbo.vw_riesgo_cliente
AS
WITH importe_combrado_por_factura AS(
SELECT
c.factura_id, 
SUM(c.importe) AS importe
FROM cobros c
GROUP BY factura_id
),
saldo_pendiente_por_factura AS(
SELECT
f.factura_id,
f.cliente_id,
f.fecha_vencimiento,
(f.importe - COALESCE(i.importe, 0)) AS saldo_pendiente
FROM facturas f
LEFT JOIN importe_combrado_por_factura i ON f.factura_id = i.factura_id
)
SELECT
cl.cliente_id, 
cl.razon_social, 
cl.rating, 
cl.limite_credito, 
SUM(COALESCE(sf.saldo_pendiente, 0)) AS exposicion, 
COALESCE(SUM(CASE 
        WHEN sf.fecha_vencimiento <= '2026-09-30' THEN sf.saldo_pendiente 
        ELSE 0 
    END), 0) AS saldo_vencido
FROM clientes cl
LEFT JOIN saldo_pendiente_por_factura sf ON cl.cliente_id = sf.cliente_id
GROUP BY cl.cliente_id, cl.razon_social, cl.rating, cl.limite_credito;

SELECT 
razon_social,
rating,
limite_credito,
exposicion,
saldo_vencido
FROM dbo.vw_riesgo_cliente
WHERE exposicion > limite_credito
ORDER BY exposicion DESC;
```
![Captura Ejercicio 9](imagenes/09.png)<br>

---

# Sección 5 · SELECT INTO

### Ejercicio 10
**SELECT ... INTO (tabla permanente)**<br>
El equipo de BI va a probar un cuadro de mando nuevo y necesita una copia estática de la facturación del T3 para no trabajar sobre `dbo.facturas`.

Con una instrucción **`SELECT ... INTO`**, crea la tabla `dbo.facturas_2026_t3` con las facturas emitidas en el T3 de 2026.

- Columnas: `factura_id`, `cliente_id`, `fecha_emision`, `fecha_vencimiento`, `importe`.
- El script debe poder ejecutarse varias veces sin dar error.

**Comprobación:** número de facturas, importe total y fechas de la primera y la última emisión de la tabla creada.
```sql
DROP TABLE IF EXISTS dbo.facturas_2026_t3
SELECT 
factura_id,
cliente_id,
fecha_emision,
fecha_vencimiento,
importe
INTO dbo.facturas_2026_t3
FROM facturas
WHERE fecha_emision BETWEEN N'01/07/2026' AND N'31/12/2026'

SELECT 
COUNT(*) AS facturas,
SUM(importe) AS impoorte_total,
MIN(fecha_emision) AS primera_emision,
MAX(fecha_emision) AS ultima_emision
FROM dbo.facturas_2026_t3
```
![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
**CTE + SELECT ... INTO (tabla permanente con CASE y LEFT JOIN)**<br>
La capa de consumo necesita una tabla de facturas con el cliente ya resuelto y el estado de cobro calculado, para que BI no tenga que cruzar tablas en cada informe.

Con **`SELECT ... INTO`**, crea la tabla `dbo.facturas_enriquecidas` con una fila por factura.

- Columnas: `factura_id`, `razon_social`, `pais`, `fecha_emision`, `importe`, `cobrado`, `pendiente`, `estado_cobro`.
- `estado_cobro` vale `Sin cobro` si la factura no ha recibido ningún cobro, `Cobro parcial` si ha recibido alguno pero queda saldo pendiente y `Cobrada` si no queda saldo.
- El script debe poder ejecutarse varias veces sin dar error.

**Comprobación:** por cada `estado_cobro`, número de facturas, importe facturado y saldo pendiente, de mayor a menor número de facturas.
```sql
DROP TABLE IF EXISTS dbo.facturas_enriquecidas;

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
cl.pais,
f.fecha_emision,
f.importe,
COALESCE(i.importe_por_factura, 0) AS cobrado,
COALESCE(f.importe - i.importe_por_factura,f.importe) AS pendiente,
CASE 
WHEN(COALESCE(i.importe_por_factura, 0) = 0) THEN N'Sin cobro'
WHEN(COALESCE(i.importe_por_factura, 0) > 0 AND COALESCE(i.importe_por_factura, 0) < f.importe) THEN N'Cobro parcial'
ELSE N'Cobrada'
END AS estado_cobro
INTO dbo.facturas_enriquecidas
FROM facturas f
INNER JOIN clientes cl ON f.cliente_id = cl.cliente_id
LEFT JOIN importe_cobrado_por_factura i ON i.factura_id = f.factura_id;

SELECT
estado_cobro,
COUNT(*) AS facturas,
SUM(importe) AS importe,
SUM(pendiente) AS pendiente
FROM dbo.facturas_enriquecidas
GROUP BY estado_cobro
ORDER BY facturas DESC;
```
![Captura Ejercicio 11](imagenes/11.png)<br>

---

# Sección 6 · Tablas temporales

### Ejercicio 12
**Tabla temporal (#)**<br>
Tesorería pide dos cifras sobre los cobros del T3. Las dos salen del mismo cruce de tablas y no quieres calcularlo dos veces ni dejar ningún objeto nuevo en la base de datos.

Crea la **tabla temporal** `#cobros_t3` con los cobros cuya fecha de cobro cae en el T3 de 2026.

- Columnas: `cobro_id`, `razon_social`, `fecha_cobro`, `importe`, `metodo`.

A partir de la tabla temporal, obtén:

- **Consulta A:** número de cobros e importe cobrado por método, de mayor a menor importe.
- **Consulta B:** los tres clientes con mayor importe cobrado en el trimestre.
```sql
DROP TABLE IF EXISTS #cobros_t3;

SELECT 
cobro_id, 
cl.razon_social, 
fecha_cobro, 
c.importe, 
metodo
INTO #cobros_t3
FROM cobros c
INNER JOIN facturas f ON c.factura_id = f.factura_id
INNER JOIN clientes cl ON f.cliente_id = cl.cliente_id
WHERE c.fecha_cobro BETWEEN N'01/07/2026' AND N'30/09/2026';

SELECT
metodo,
COUNT(*) AS cobros,
SUM(importe) AS importe_cobrado
FROM #cobros_t3
GROUP BY metodo
ORDER BY importe_cobrado DESC;

SELECT TOP (3)
razon_social,
SUM(importe) AS importe_cobrado
FROM #cobros_t3
GROUP BY razon_social
ORDER BY importe_cobrado DESC
```
![Captura Ejercicio 12](imagenes/12.png)<br>

---

### Ejercicio 13
**Tablas temporales (depuración de lote de carga)**<br>
El banco ha enviado el lote de cobros de principios de octubre, que está en `dbo.stg_cobros` tal como ha llegado. Antes de cargarlo hay que depurarlo. En esta pregunta **no se carga nada**: `dbo.cobros` no debe modificarse.

Resuélvelo con **tablas temporales**, en tres pasos:

1. `#lote_unico`: el lote sin filas repetidas.
2. `#lote_valido`: las filas de `#lote_unico` que cumplen las tres condiciones siguientes:
    - Su `cobro_id` todavía no existe en `dbo.cobros`.
    - Su factura existe en `dbo.facturas`.
    - Su importe es mayor que 0.
3. A partir de las tablas temporales:
    - **Consulta A:** número de filas de `dbo.stg_cobros`, de `#lote_unico` y de `#lote_valido`, con las columnas `etapa` y `filas`, de mayor a menor número de filas.
    - **Consulta B:** el contenido de `#lote_valido`, ordenado por `cobro_id`.
```sql
DROP TABLE IF EXISTS #lote_unico;

SELECT 
DISTINCT cobro_id,
factura_id,
fecha_cobro,
importe,
metodo
INTO #lote_unico
FROM stg_cobros

DROP TABLE IF EXISTS #lote_valido;

SELECT
*
INTO #lote_valido
FROM #lote_unico l
WHERE importe > 0
AND NOT EXISTS (
	SELECT 1
	FROM cobros c
	WHERE c.cobro_id = l.cobro_id
)
AND factura_id IN(
	SELECT factura_id
	FROM facturas
)

SELECT etapa, filas
FROM (
    SELECT 'dbo.stg_cobros' AS etapa, COUNT(*) AS filas FROM dbo.stg_cobros
    UNION ALL
    SELECT '#lote_unico'    AS etapa, COUNT(*) AS filas FROM #lote_unico
    UNION ALL
    SELECT '#lote_valido'   AS etapa, COUNT(*) AS filas FROM #lote_valido
) AS t
ORDER BY filas DESC;

SELECT *
FROM #lote_valido
ORDER BY cobro_id;
```
![Captura Ejercicio 13](imagenes/13.png)<br>

---

# Sección 7 · Decisiones de diseño

### Ejercicio 14
**CTE recursiva (jerarquía de empleados)**<br>
El equipo de Datos va a restringir el acceso a la información financiera: solo podrán consultarla las personas que dependen, **directa o indirectamente**, del CFO (Álvaro Montes). La consulta que obtiene esa lista se ejecutará cada noche y debe seguir funcionando **sin modificarla** aunque la organización añada o elimine niveles de mando.

Tienes dos técnicas para recorrer la jerarquía de `dbo.empleados`: **subconsultas** o **CTE**. Solo una de las dos cumple el requisito.

1. Indica cuál eliges y explica en dos o tres líneas por qué la otra no es válida.
2. Escribe la consulta que devuelve los empleados que dependen del CFO, sin incluirle a él.
- Columnas: `nombre`, `puesto`, `nivel` (quienes dependen directamente del CFO son el nivel 1).
- Orden: por `nivel` y `nombre`.
```sql
/*Las subconsultas (o auto-uniones tradicionales con JOIN) exigen prefijar en el 
código cuántos niveles de profundidad se van a recorrer 
(una subconsulta o JOIN por nivel). Si la empresa añade o suprime niveles 
jerárquicos, la consulta basada en subconsultas fallaría o requeriría 
modificarsemanualmente, mientras que una CTE recursiva recorre 
dinámicamente el árbol completo hasta el último nodo hoja sin importar su 
profundidad. */
WITH JerarquiaFinanzas AS (
    -- Miembro ancla: subordinados directos del CFO (Nivel 1)
    SELECT 
        e.empleado_id,
        e.nombre,
        e.puesto,
        1 AS nivel
    FROM dbo.empleados AS e
    WHERE e.jefe_id = (
        SELECT empleado_id 
        FROM dbo.empleados 
        WHERE nombre = N'Álvaro Montes'
    )

    UNION ALL

    -- Miembro recursivo: subordinados de los niveles siguientes
    SELECT 
        sub.empleado_id,
        sub.nombre,
        sub.puesto,
        padre.nivel + 1 AS nivel
    FROM dbo.empleados AS sub
    INNER JOIN JerarquiaFinanzas AS padre 
        ON sub.jefe_id = padre.empleado_id
)
SELECT 
    nombre,
    puesto,
    nivel
FROM JerarquiaFinanzas
ORDER BY 
    nivel ASC, 
    nombre ASC;
```
![Captura Ejercicio 14](imagenes/14.png)<br>

---

### Ejercicio 15
**SELECT ... INTO (tabla permanente, foto estática del cierre)**<br>
El lunes se cargará en `dbo.cobros` el lote de cobros de octubre. Antes, Tesorería quiere conservar la **foto de cobros a cierre del T3**: el importe cobrado a cada cliente hasta el 30/09/2026. Los requisitos son tres:

1. La foto **no debe cambiar** cuando se carguen cobros nuevos.
2. Debe **seguir existiendo en enero**, para compararla con el cierre del T4, y cualquier analista debe poder consultarla desde su propia sesión.
3. Debe crearse y cargarse en **una sola instrucción**.

Tienes tres opciones: una **vista**, una tabla creada con **`SELECT ... INTO`** o una **tabla temporal**. Solo una cumple los tres requisitos.

1. Indica cuál eliges y explica por qué las otras dos no son válidas.
2. Impleméntala con el nombre `cierre_cobros_2026_t3`.
- Columnas: `cliente_id`, `razon_social`, `importe_cobrado`, `fecha_foto` (30/09/2026).

**Comprobación:** contenido del objeto creado, de mayor a menor importe cobrado.
```sql
/*
Elección: SELECT ... INTO (tabla permanente).
Congela los datos (foto estática), persiste entre sesiones hasta enero y se crea y carga en un solo paso.

Descartes:
- Vista: No almacena datos; es dinámica y cambiaría si se tocan las tablas base.
- Tabla temporal: Se destruye al cerrar la sesión; no persiste hasta enero ni es compartida.
*/
DROP TABLE IF EXISTS cierre_cobros_2026_t3;

SELECT 
cl.cliente_id, 
cl.razon_social, 
SUM(co.importe) AS importe_cobrado, 
CAST(N'30/09/2026' AS date) AS fecha_foto
INTO cierre_cobros_2026_t3
FROM cobros co
INNER JOIN facturas f ON co.factura_id = f.factura_id
INNER JOIN clientes cl ON f.cliente_id = cl.cliente_id
GROUP BY cl.cliente_id, cl.razon_social;

SELECT * 
FROM cierre_cobros_2026_t3
ORDER BY importe_cobrado DESC;
```
![Captura Ejercicio 15](imagenes/15.png)<br>

---