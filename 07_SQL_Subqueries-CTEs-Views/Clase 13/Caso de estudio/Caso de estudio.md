### Requerimiento 1
**Vista independiente con CTE recursiva (tabla de hechos)**<br>
Crea la vista `dbo.vw_bi_hechos_reproduccion`: **una fila por reproducción válida** con todo lo que el cuadro de mando necesita para filtrar y agrupar sin hacer ningún `JOIN` en Power BI: identificador de la reproducción, fecha (solo el día, sin hora), fecha y hora, identificador y nombre del usuario, país del usuario, plan, título de la canción, artista, género, género principal, dispositivo y segundos escuchados.

La vista debe ser independiente de las vistas creadas en clase (solo lee tablas) y debe resolver el género principal internamente. Comprueba que tiene exactamente una fila por reproducción válida y entrega el resumen por país del usuario: reproducciones, oyentes distintos y minutos con un decimal.
```sql
CREATE OR ALTER VIEW dbo.vw_bi_hechos_reproduccion
AS
WITH jerarquia AS (
    SELECT 
        g.genero_id,
        g.genero_id AS principal_id,
        g.nombre AS genero_principal
    FROM dbo.generos AS g
    WHERE g.genero_padre_id = (
        SELECT genero_id
        FROM dbo.generos
        WHERE nombre = N'Música'
          AND genero_padre_id IS NULL
    )

    UNION ALL

    SELECT 
        h.genero_id,
        j.principal_id,
        j.genero_principal
    FROM dbo.generos AS h
    JOIN jerarquia AS j ON h.genero_padre_id = j.genero_id
)
SELECT 
    r.reproduccion_id,
    CAST(r.fecha_hora AS date) AS fecha,
    r.fecha_hora,
    u.usuario_id,
    u.nombre_usuario,
    u.pais,
    u.plan_suscripcion AS [plan],
    c.titulo,
    a.nombre AS artista,
    g.nombre AS genero,
    j.genero_principal,
    r.dispositivo,
    r.segundos_escuchados
FROM dbo.reproducciones AS r
JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
JOIN dbo.canciones AS c ON c.cancion_id = r.cancion_id
JOIN dbo.artistas AS a ON a.artista_id = c.artista_id
JOIN dbo.generos AS g ON g.genero_id = c.genero_id
JOIN jerarquia AS j ON j.genero_id = c.genero_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30;
GO
```
```sql
SELECT 
    (SELECT COUNT(*) FROM dbo.vw_bi_hechos_reproduccion) AS filas_vista,
    (SELECT COUNT(*) 
     FROM dbo.reproducciones 
     WHERE tipo_contenido = N'Canción' 
       AND segundos_escuchados >= 30) AS reproducciones_validas;
```
```sql
SELECT 
    pais,
    COUNT(*) AS reproducciones,
    COUNT(DISTINCT usuario_id) AS oyentes,
    CAST(SUM(segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos
FROM dbo.vw_bi_hechos_reproduccion
GROUP BY pais
ORDER BY reproducciones DESC, pais ASC;
```
![Captura Requerimiento 1](imagenes/01.png)<br>

---

### Requerimiento 2
**Vista anidada: evolución diaria sobre la vista de hechos**<br>
Crea la vista `dbo.vw_bi_kpi_diario` con una fila por día: reproducciones válidas, oyentes distintos y minutos escuchados con un decimal. Debe construirse sobre la vista del Requerimiento 1. Entrega la consulta que usará Power BI para mostrar la semana de análisis, ordenada por fecha.
```sql
CREATE OR ALTER VIEW dbo.vw_bi_kpi_diario
AS
SELECT 
    fecha,
    COUNT(*) AS reproducciones_validas,
    COUNT(DISTINCT usuario_id) AS oyentes,
    CAST(SUM(segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos
FROM dbo.vw_bi_hechos_reproduccion
GROUP BY fecha;
GO
```
```sql
SELECT 
    fecha,
    reproducciones_validas,
    oyentes,
    minutos
FROM dbo.vw_bi_kpi_diario
WHERE fecha BETWEEN '2026-09-16' AND '2026-09-22'
ORDER BY fecha ASC;
```
![Captura Requerimiento 2](imagenes/02.png)<br>

---

### Requerimiento 3
**Vista con LEFT JOIN sobre la vista de hechos (incluye géneros sin actividad)**<br>
Crea la vista `dbo.vw_bi_kpi_genero_principal` con el acumulado histórico de cada género principal: reproducciones válidas, oyentes distintos y minutos con un decimal. Deben aparecer los cuatro géneros principales aunque alguno no tenga actividad. Entrega la consulta ordenada por reproducciones de mayor a menor.
```sql
CREATE OR ALTER VIEW dbo.vw_bi_kpi_genero_principal
AS
SELECT 
    g.genero_id,
    g.nombre AS genero_principal,
    COUNT(h.reproduccion_id) AS reproducciones_validas,
    COUNT(DISTINCT h.usuario_id) AS oyentes,
    COALESCE(CAST(SUM(h.segundos_escuchados) / 60.0 AS DECIMAL(10,1)), 0.0) AS minutos
FROM dbo.generos AS g
LEFT JOIN dbo.vw_bi_hechos_reproduccion AS h ON h.genero_principal = g.nombre
WHERE g.genero_padre_id = (
    SELECT genero_id
    FROM dbo.generos
    WHERE nombre = N'Música'
      AND genero_padre_id IS NULL
)
GROUP BY g.genero_id, g.nombre;
GO
```
```sql
SELECT 
    genero_principal,
    reproducciones_validas,
    oyentes,
    minutos
FROM dbo.vw_bi_kpi_genero_principal
ORDER BY reproducciones_validas DESC, genero_principal ASC;
```
![Captura Requerimiento 3](imagenes/03.png)<br>

---

### Requerimiento 4
**Vista con LEFT JOIN y control de división entre cero (rendimiento de canciones)**<br>
Los sellos quieren saber qué canciones "enganchan" y cuáles se saltan. Crea la vista `dbo.vw_bi_rendimiento_canciones` con todas las canciones del catálogo: título, artista, fecha de lanzamiento, reproducciones totales de la canción (válidas o no), reproducciones válidas, saltos y **tasa de salto** (porcentaje de saltos sobre el total, con un decimal). Una canción sin reproducciones debe aparecer con tasa `NULL`, no con un error de división entre cero. Entrega la consulta de las canciones con algún salto, ordenadas por tasa de salto descendente.
```sql
CREATE OR ALTER VIEW dbo.vw_bi_rendimiento_canciones
AS
SELECT 
    c.cancion_id,
    c.titulo,
    a.nombre AS artista,
    c.fecha_lanzamiento,
    COUNT(r.reproduccion_id) AS reproducciones_totales,
    SUM(CASE WHEN r.segundos_escuchados >= 30 THEN 1 ELSE 0 END) AS reproducciones_validas,
    SUM(CASE WHEN r.segundos_escuchados < 30 THEN 1 ELSE 0 END) AS saltos,
    CAST(
        100.0 * SUM(CASE WHEN r.segundos_escuchados < 30 THEN 1 ELSE 0 END)
        / NULLIF(COUNT(r.reproduccion_id), 0)
        AS DECIMAL(5,1)
    ) AS tasa_salto
FROM dbo.canciones AS c
JOIN dbo.artistas AS a ON a.artista_id = c.artista_id
LEFT JOIN dbo.reproducciones AS r 
    ON r.cancion_id = c.cancion_id
   AND r.tipo_contenido = N'Canción'
GROUP BY c.cancion_id, c.titulo, a.nombre, c.fecha_lanzamiento;
GO
```
```sql
SELECT 
    titulo,
    artista,
    reproducciones_totales,
    reproducciones_validas,
    saltos,
    tasa_salto
FROM dbo.vw_bi_rendimiento_canciones
WHERE saltos > 0
ORDER BY tasa_salto DESC, titulo ASC;
```
![Captura Requerimiento 4](imagenes/04.png)<br>

---

### Requerimiento 5
**Vista actualizable con WITH CHECK OPTION (usuarios LATAM)**<br>
El equipo de Marketing LATAM tiene que poder corregir el plan y el país de sus usuarios, pero nunca ver emails ni tocar usuarios de otros mercados, ni siquiera por error. Crea la vista `dbo.vw_usuarios_latam` (no lleva el prefijo `vw_bi_` porque no es para el cuadro de mando, sino para mantenimiento) con identificador, nombre de usuario, país, plan y fecha de alta de los usuarios LATAM, y garantiza que ninguna modificación hecha a través de ella pueda sacar a un usuario del ámbito LATAM.

Entrega el listado de la vista ordenado por país y nombre, y demuestra dentro de una transacción que se deshace al final:

- a) Que se puede cambiar el plan de nachox a `Premium`.
- b) Que no se puede cambiar el país de juanpi a `ES`.
- c) Que un intento de modificar a marta_rock (España) a través de la vista no afecta a ninguna fila.
```sql
CREATE OR ALTER VIEW dbo.vw_usuarios_latam
AS
SELECT 
    usuario_id,
    nombre_usuario,
    pais,
    plan_suscripcion,
    fecha_alta
FROM dbo.usuarios
WHERE pais IN (N'MX', N'AR', N'CO', N'PR')
WITH CHECK OPTION;
GO
```
```sql
SELECT 
    usuario_id,
    nombre_usuario,
    pais,
    plan_suscripcion,
    fecha_alta
FROM dbo.vw_usuarios_latam
ORDER BY pais ASC, nombre_usuario ASC;
```
```sql
BEGIN TRAN;

UPDATE dbo.vw_usuarios_latam
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'nachox';

UPDATE dbo.vw_usuarios_latam
SET pais = N'ES'
WHERE nombre_usuario = N'juanpi';

UPDATE dbo.vw_usuarios_latam
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'marta_rock';

SELECT 
    usuario_id,
    nombre_usuario,
    pais,
    plan_suscripcion
FROM dbo.usuarios
WHERE nombre_usuario IN (N'nachox', N'juanpi', N'marta_rock');

ROLLBACK;
```
![Captura Requerimiento 5](imagenes/05.png)<br>

---

### Requerimiento 6
**Vista con SCHEMABINDING y cambio de esquema controlado**<br>
La página principal del cuadro de mando muestra el consumo por país y plan, y Carmen no quiere que deje de funcionar porque alguien cambie una tabla sin avisar. Crea la vista `dbo.vw_bi_consumo_pais_plan` **enlazada al esquema** con el país del usuario, el plan, las reproducciones válidas y los minutos con un decimal. Entrega la consulta ordenada por minutos de mayor a menor.

Después, responde a Hugo: Backend quiere lanzar el plan `Premium Estudiante Anual` (24 caracteres) y necesita ampliar `usuarios.plan_suscripcion` de `nvarchar(20)` a `nvarchar(30)`. Ejecuta el `ALTER TABLE`, explica qué ocurre y describe los pasos para hacer el cambio sin dejar el cuadro de mando roto.
```sql
CREATE OR ALTER VIEW dbo.vw_bi_consumo_pais_plan
WITH SCHEMABINDING
AS
SELECT 
    u.pais,
    u.plan_suscripcion AS [plan],
    COUNT_BIG(*) AS reproducciones_validas,
    CAST(SUM(r.segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos
FROM dbo.reproducciones AS r
JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
GROUP BY u.pais, u.plan_suscripcion;
GO
```
```sql
SELECT 
    pais,
    [plan],
    reproducciones_validas,
    minutos
FROM dbo.vw_bi_consumo_pais_plan
ORDER BY minutos DESC, pais ASC, [plan] ASC;
```
```sql
ALTER TABLE dbo.usuarios
ALTER COLUMN plan_suscripcion NVARCHAR(30);
```
El `ALTER TABLE` falla porque la columna `plan_suscripcion` está referenciada por una vista creada con `WITH SCHEMABINDING` (`dbo.vw_bi_consumo_pais_plan`). SQL Server no permite modificar ni eliminar columnas enlazadas al esquema mientras la vista exista, y es justo la protección que se pedía: nadie puede cambiar la tabla sin avisar.

Pasos para hacer el cambio sin dejar el cuadro de mando roto:

1. Avisar a Carmen y ejecutar el cambio en una ventana de mantenimiento, para que Power BI no consulte la vista mientras no existe.
2. Eliminar la vista (o quitarle el `SCHEMABINDING` con `ALTER VIEW`).
3. Ejecutar el `ALTER TABLE` indicando también si la columna admite `NULL` (`NULL` / `NOT NULL`), para no cambiar la nulabilidad por defecto.
4. Volver a crear la vista con `WITH SCHEMABINDING`.
5. Comprobar que la consulta de la vista devuelve los mismos datos que antes.
```sql
DROP VIEW IF EXISTS dbo.vw_bi_consumo_pais_plan;
GO

ALTER TABLE dbo.usuarios
ALTER COLUMN plan_suscripcion NVARCHAR(30);
GO

CREATE VIEW dbo.vw_bi_consumo_pais_plan
WITH SCHEMABINDING
AS
SELECT 
    u.pais,
    u.plan_suscripcion AS [plan],
    COUNT_BIG(*) AS reproducciones_validas,
    CAST(SUM(r.segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos
FROM dbo.reproducciones AS r
JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
GROUP BY u.pais, u.plan_suscripcion;
GO
```
![Captura Requerimiento 6](imagenes/06.png)<br>

---

### Requerimiento 7
**Mapa de dependencias con sys.dm_sql_referencing_entities**<br>
Raúl quiere saber qué habría que tocar si un día cambia la regla de reproducción válida. Con `sys.dm_sql_referencing_entities`, obtén:

- a) Las vistas `vw_bi_` que leen directamente la tabla `dbo.reproducciones`.
- b) Las vistas que leen directamente `dbo.vw_bi_hechos_reproduccion`.
```sql
SELECT 
    r.referencing_schema_name + N'.' + r.referencing_entity_name AS vista
FROM sys.dm_sql_referencing_entities(N'dbo.reproducciones', N'OBJECT') AS r
JOIN sys.objects AS o ON o.object_id = r.referencing_id
WHERE o.type = 'V'
  AND r.referencing_entity_name LIKE N'vw[_]bi[_]%'
ORDER BY vista ASC;
```
```sql
SELECT 
    r.referencing_schema_name + N'.' + r.referencing_entity_name AS vista
FROM sys.dm_sql_referencing_entities(N'dbo.vw_bi_hechos_reproduccion', N'OBJECT') AS r
JOIN sys.objects AS o ON o.object_id = r.referencing_id
WHERE o.type = 'V'
ORDER BY vista ASC;
```
![Captura Requerimiento 7](imagenes/07.png)<br>

---