### Ejercicio 1
**Vista normal**<br>
El equipo comercial vende los huecos publicitarios y quiere una vista `dbo.vw_anuncios` con las reproducciones de tipo `Anuncio`: identificador de reproducción, usuario, fecha y hora, y dispositivo. Después, consulta la vista para obtener cuántos anuncios se han emitido por dispositivo y a cuántos usuarios distintos. Ordena por número de anuncios descendente y por dispositivo.
```sql
CREATE OR ALTER VIEW dbo.vw_anuncios
AS
SELECT r.reproduccion_id, u.nombre_usuario, r.fecha_hora, r.dispositivo
FROM reproducciones r
INNER JOIN usuarios u ON r.usuario_id = u.usuario_id
WHERE r.tipo_contenido = N'Anuncio'
GO
```
```sql
SELECT 
dispositivo,
COUNT(reproduccion_id) AS anuncios,
COUNT(DISTINCT nombre_usuario) AS numero_usuarios
FROM dbo.vw_anuncios
GROUP BY dispositivo
ORDER BY anuncios DESC, dispositivo ASC 
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejercicio 2
**Vista ocultando campos**<br>
Crea la vista `dbo.vw_usuarios_pago` con los usuarios de los planes `Premium` y `Familiar`, sin la columna `email`. Consulta la vista ordenando por fecha de alta.
```sql
CREATE OR ALTER VIEW dbo.vw_usuarios_pago
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM usuarios 
WHERE plan_suscripcion IN(N'Premium', N'Familiar')
GO
```
```sql
SELECT *
FROM dbo.vw_usuarios_pago
ORDER BY fecha_alta;
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
**Filtrar datos en la vista para luego utilizarala para JOINs fuera como una tabla normal**<br>
Producto estudia por qué los usuarios saltan canciones. Crea la vista `dbo.vw_saltos` con las reproducciones de tipo `Canción` de menos de 30 segundos: identificador, usuario, canción, fecha y hora, y segundos escuchados. Después, consulta la vista uniéndola con `usuarios` y `canciones` para mostrar el nombre de usuario, el título, los segundos escuchados y la fecha y hora, ordenado por fecha y hora.
```sql
CREATE OR ALTER VIEW dbo.vw_saltos
AS
SELECT reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados
FROM reproducciones
WHERE tipo_contenido = N'Canción'
AND segundos_escuchados < 30
GO
```
```sql
SELECT u.nombre_usuario, c.titulo, s.segundos_escuchados, s.fecha_hora
FROM dbo.vw_saltos s
JOIN usuarios u
ON s.usuario_id = u.usuario_id
JOIN canciones c 
ON s.cancion_id = c.cancion_id
ORDER BY s.fecha_hora ASC;
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejercicio 4
**Crear una tabla con JOINs comunes ya hechos**<br>
El equipo editorial necesita una ficha de catálogo. Crea la vista `dbo.vw_catalogo_detalle` con el identificador y el título de la canción, el nombre del artista (`artista`), el país del artista (`pais_artista`), el nombre del género (`genero`), la duración en segundos (`duracion_seg`) y la duración en minutos con un decimal (`duracion_min`). Consulta las canciones de artistas españoles ordenadas por título. ¿Por qué no aparece Sara Cometa, que es española?
```sql
CREATE OR ALTER VIEW dbo.vw_catalogo_detalle AS
SELECT 
    c.cancion_id,
    c.titulo,
    a.nombre AS artista,
    a.pais AS pais_artista,
    g.nombre AS genero,
    c.duracion_seg,
    CAST(c.duracion_seg / 60.0 AS DECIMAL(10,1)) AS duracion_min
FROM dbo.canciones AS c
JOIN dbo.artistas AS a ON a.artista_id = c.artista_id
JOIN dbo.generos AS g ON g.genero_id = c.genero_id;
GO
```
```sql
SELECT 
    cancion_id,
    titulo,
    artista,
    pais_artista,
    genero,
    duracion_seg,
    duracion_min
FROM dbo.vw_catalogo_detalle
WHERE pais_artista = N'España'
ORDER BY titulo ASC;
```
Sara Cometa no aparece en la vista (ni en el resultado de la consulta) porque la vista utiliza INNER JOIN entre canciones y artistas y no tiene canciones registradas.
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
**Vista con agregación (errores típicos: columna sin nombre y ORDER BY)**<br>
Un compañero ha intentado crear esta vista para el equipo de producto y no consigue que funcione:
```sql
CREATE VIEW dbo.vw_canciones_por_dispositivo
AS
SELECT dispositivo, COUNT(*)
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
GROUP BY dispositivo
ORDER BY COUNT(*) DESC;
```
Explica los dos problemas, corrige la vista (la columna del conteo debe llamarse `reproducciones`) y escribe la consulta que la usa ordenada de más a menos reproducciones.
```sql
CREATE VIEW dbo.vw_canciones_por_dispositivo
AS
SELECT dispositivo, COUNT(*) AS reproducciones
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
GROUP BY dispositivo;
```
Los problemas eran que la columna agregada no tenía nombre, y no se puede incluir la cláusula `ORDER BY` dentro de una view.
![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
**Vista de KPIs con LEFT JOIN sobre otra vista (vista anidada)**<br>
Crea la vista `dbo.vw_kpi_usuario` con una fila por usuario, **incluidos los que no tienen actividad**: identificador, nombre de usuario, plan, país, número de reproducciones válidas (`reproducciones_validas`), minutos escuchados con un decimal (`minutos`) y fecha y hora de su última reproducción válida (`ultima_reproduccion_valida`). Reutiliza `dbo.vw_reproducciones_validas`. Después, con dos consultas sobre la vista:

```sql
CREATE OR ALTER VIEW dbo.vw_kpi_usuario
AS
SELECT u.usuario_id, 
       u.nombre_usuario,
       u.plan_suscripcion, 
       u.pais,
       COUNT(v.reproduccion_id) AS reproducciones_validas,
       COALESCE(CAST(SUM(v.segundos_escuchados)/60.0 AS DECIMAL(10,1)), 0.0) AS minutos,
       MAX(v.fecha_hora) AS ultima_reproduccion_valida
FROM usuarios u
LEFT JOIN dbo.vw_reproducciones_validas v
ON u.usuario_id = v.usuario_id
GROUP BY u.usuario_id, u.nombre_usuario, u.plan_suscripcion, u.pais;
GO
```

**A. Obtén los usuarios sin ninguna reproducción válida.**
```sql
SELECT *
FROM dbo.vw_kpi_usuario
WHERE reproducciones_validas = 0;
```

**B. Obtén los usuarios de pago ordenados por minutos de mayor a menor.**
```sql
SELECT *
FROM dbo.vw_kpi_usuario
WHERE plan_suscripcion IN (N'Premium', N'Familiar')
ORDER BY minutos DESC;
```

![Captura Ejercicio 6](imagenes/06.png)<br>

### Ejercicio 7
**Vista con CTE recursiva**<br>
Recursos Humanos consulta el organigrama varias veces por semana. Guarda la CTE recursiva del organigrama en la vista `dbo.vw_organigrama` con el identificador, el nombre, el puesto, el nivel (el CEO es nivel 0) y la ruta desde el CEO (`Irene Salas > Tomás Vidal > ...`). Con la vista:
```sql
CREATE OR ALTER VIEW dbo.vw_organigrama AS
WITH arbol AS (
    SELECT 
        empleado_id, 
        nombre, 
        puesto, 
        jefe_id,
        0 AS nivel, 
        CAST(nombre AS nvarchar(200)) AS ruta
    FROM dbo.empleados
    WHERE jefe_id IS NULL

    UNION ALL

    SELECT 
        e.empleado_id, 
        e.nombre, 
        e.puesto, 
        e.jefe_id,
        a.nivel + 1,
        CAST(a.ruta + N' > ' + e.nombre AS nvarchar(200)) AS ruta
    FROM dbo.empleados AS e
    JOIN arbol AS a ON e.jefe_id = a.empleado_id
)
SELECT 
    empleado_id, 
    nombre, 
    puesto, 
    nivel, 
    ruta
FROM arbol;
GO
```
A. Obtén las personas que dependen, directa o indirectamente, de Raúl Benet, ordenadas por nombre.
```sql
SELECT 
    nombre, 
    puesto, 
    nivel
FROM dbo.vw_organigrama
WHERE ruta LIKE N'%Raúl Benet > %'
ORDER BY nombre ASC;
```
B. Obtén cuántos empleados hay en cada nivel.
```sql
SELECT 
    nivel, 
    COUNT(*) AS empleados
FROM dbo.vw_organigrama
GROUP BY nivel
ORDER BY nivel ASC;
```
![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
**Vista actualizable con WITH CHECK OPTION**<br>
El equipo de lanzamientos solo debe gestionar canciones publicadas en 2026. Crea la vista `dbo.vw_canciones_2026` con todas las columnas de `canciones` (escritas de forma explícita), filtrada por `fecha_lanzamiento >= '2026-01-01'` y con `WITH CHECK OPTION`. Antes de ejecutar las siguientes sentencias, **predice** el resultado de cada una. Después, ejecútalas una a una dentro de una transacción y deshaz los cambios al final.
```sql
CREATE OR ALTER VIEW dbo.vw_canciones_2026 AS
SELECT 
    cancion_id, 
    titulo, 
    artista_id, 
    genero_id, 
    duracion_seg, 
    fecha_lanzamiento
FROM dbo.canciones
WHERE fecha_lanzamiento >= '2026-01-01'
WITH CHECK OPTION;
GO
```
```sql
BEGIN TRAN;

-- a) Funciona: Modifica la duración (1 fila afectada)
UPDATE dbo.vw_canciones_2026 
SET duracion_seg = 170 
WHERE titulo = N'Humo Violeta';

-- b) Falla: Intenta sacarla del filtro de la vista -> Error por CHECK OPTION
UPDATE dbo.vw_canciones_2026 SET fecha_lanzamiento = '2025-12-15' WHERE titulo = N'Humo Violeta';

-- c) Funciona pero no altera nada: 'Neón' no existe en la vista (0 filas afectadas)
UPDATE dbo.vw_canciones_2026 
SET duracion_seg = 210 
WHERE titulo = N'Neón';

-- d) Falla: Intenta insertar una canción con fecha de 2025 -> Error por CHECK OPTION
INSERT INTO dbo.vw_canciones_2026 (cancion_id, titulo, artista_id, genero_id, duracion_seg, fecha_lanzamiento) VALUES (116, N'Eco Antiguo', 9, 2, 190, '2025-10-01');

-- e) Funciona: Inserta canción lanzada en 2026 (1 fila afectada)
INSERT INTO dbo.vw_canciones_2026 (cancion_id, titulo, artista_id, genero_id, duracion_seg, fecha_lanzamiento)
VALUES (117, N'Primer Vuelo', 9, 2, 195, '2026-10-02');

-- Comprobación del estado dentro de la transacción
SELECT * FROM dbo.vw_canciones_2026;

ROLLBACK;
```
![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejercicio 9
**Vista actualizable con JOINs (UPDATE sobre varias tablas base y columnas calculadas)**<br>

```sql
BEGIN TRAN;


-- a) Funciona correctamente: actualiza la tabla base dbo.canciones
UPDATE dbo.vw_catalogo_detalle 
SET duracion_seg = 205 
WHERE titulo = N'Neón';
G

-- b) Falla: Intenta modificar dos tablas base (canciones y artistas) en un mismo UPDATE
UPDATE dbo.vw_catalogo_detalle SET titulo = N'Neón (Remix)', artista = N'Luna Roja & DJ Coral' WHERE titulo = N'Neón';


-- c) Falla: Intenta modificar una columna calculada (duracion_min)
UPDATE dbo.vw_catalogo_detalle SET duracion_min = 3.5 WHERE titulo = N'Neón';


-- d) Funciona: Modifica la tabla base dbo.artistas (afecta a todas las canciones de este artista)
UPDATE dbo.vw_catalogo_detalle 
SET artista = N'Luna Roja Oficial' 
WHERE titulo = N'Neón';
GO


SELECT 
    cancion_id,
    titulo,
    artista,
    duracion_seg,
    duracion_min
FROM dbo.vw_catalogo_detalle
WHERE artista LIKE N'Luna Roja%';
GO

ROLLBACK;
GO
```
![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejercicio 10
**Vista con SCHEMABINDING y dependencias**<br>
Un compañero quiere proteger la ficha de artistas con SCHEMABINDING, pero su vista no se crea:
MAL:
```sql
CREATE OR ALTER VIEW dbo.vw_artistas_ficha
WITH SCHEMABINDING
AS
SELECT *
FROM artistas AS a
JOIN dbo.generos AS g ON g.genero_id = a.genero_id;
```
A. Identifica los tres problemas y corrige la vista para que devuelva el identificador del artista, su nombre (`artista`), su país y el nombre de su género (`genero`). Consulta los artistas españoles ordenados por nombre.
```sql
DROP VIEW dbo.vw_artistas_ficha;

CREATE VIEW dbo.vw_artistas_ficha
WITH SCHEMABINDING
AS
SELECT 
    a.artista_id,
    a.nombre AS artista,
    a.pais,
    g.nombre AS genero
FROM dbo.artistas AS a
JOIN dbo.generos AS g ON g.genero_id = a.genero_id;
GO
```
```sql
SELECT 
    artista,
    pais,
    genero
FROM dbo.vw_artistas_ficha
WHERE pais = N'Es'
ORDER BY artista ASC;
```
B. Intenta ampliar la columna `nombre` de `artistas` a `nvarchar(150)`. ¿Qué ocurre y por qué aparecen dos vistas en los mensajes?
```sql
ALTER TABLE dbo.artistas 
ALTER COLUMN nombre NVARCHAR(150);
```
Aparecen dos vistas en los mensajes porque en el estado de la base de datos existen dos vistas que fueron creadas con la opción WITH SCHEMABINDING y que hacen referencia explícita a la columna nombre de dbo.artistas:

dbo.vw_artistas_ficha (creada en el ejercicio anterior).

dbo.vw_catalogo_canciones (creada en el Ejemplo 11 de la teoría con SCHEMABINDING).

SQL Server impide modificar el tipo de dato o la longitud de una columna cuando está "enlazada al esquema" por alguna vista activa, obligándote a eliminar o desvincular esas vistas antes de poder cambiar la tabla base.

C.Con `sys.dm_sql_referencing_entities`, obtén las vistas que dependen directamente de `dbo.artistas`, ordenadas por nombre. ¿Cuáles de ellas impiden el cambio del apartado B y cuáles no? ¿Por qué?
```sql
SELECT 
    referencing_schema_name + N'.' + referencing_entity_name AS vista,
    o.type_desc AS tipo_objeto
FROM sys.dm_sql_referencing_entities(N'dbo.artistas', N'OBJECT') AS r
JOIN sys.objects AS o ON o.object_id = r.referencing_id
WHERE o.type = 'V' -- Filtrar solo Vistas (Views)
ORDER BY vista ASC;
```
Las que IMPIDEN el cambio: dbo.vw_artistas_ficha y dbo.vw_catalogo_canciones.
![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
**VISTA INDEXADA Y COMO CONSULTARLA**<br>
El panel de dispositivos de Producto se refresca cada minuto. Un compañero ha preparado esta vista para materializarla, pero al crear el índice SQL Server la rechaza:
MAL:
```sql
DROP VIEW IF EXISTS dbo.vw_ix_consumo_dispositivo;
GO

CREATE VIEW dbo.vw_ix_consumo_dispositivo
WITH SCHEMABINDING
AS
SELECT dispositivo,
       AVG(segundos_escuchados) AS media_segundos
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30
GROUP BY dispositivo;
GO

CREATE UNIQUE CLUSTERED INDEX IX_vw_ix_consumo_dispositivo
    ON dbo.vw_ix_consumo_dispositivo (dispositivo);
```
A. Explica por qué falla y corrígela para que guarde el número de reproducciones válidas (`reproducciones_validas`) y los segundos totales (`segundos`) por dispositivo. Crea el índice.
```sql
DROP VIEW IF EXISTS dbo.vw_ix_consumo_dispositivo;
GO

CREATE VIEW dbo.vw_ix_consumo_dispositivo
WITH SCHEMABINDING
AS
SELECT 
    dispositivo,
    COUNT_BIG(*) AS reproducciones_validas,
    SUM(segundos_escuchados) AS segundos
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30
GROUP BY dispositivo;
GO

CREATE UNIQUE CLUSTERED INDEX IX_vw_ix_consumo_dispositivo
    ON dbo.vw_ix_consumo_dispositivo (dispositivo);
GO
```
B. Consulta la vista con `NOEXPAND` calculando los minutos y la media de segundos por reproducción, ambos con un decimal. Ordena por reproducciones descendente y por dispositivo.
```sql
SELECT 
    dispositivo,
    reproducciones_validas,
    CAST(segundos / 60.0 AS DECIMAL(10,1)) AS minutos,
    CAST(segundos * 1.0 / reproducciones_validas AS DECIMAL(10,1)) AS media_segundos
FROM dbo.vw_ix_consumo_dispositivo WITH (NOEXPAND)
ORDER BY reproducciones_validas DESC, dispositivo ASC;
```
![Captura Ejercicio 11](imagenes/11.png)<br>

---