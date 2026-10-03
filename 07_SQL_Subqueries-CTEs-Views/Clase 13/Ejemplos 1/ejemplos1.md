### Ejemplo 1
**Vista normal para canciones válidas**<br>
Pregunta de negocio: en la clase anterior escribimos `tipo_contenido = N'Canción' AND segundos_escuchados >= 30` en casi todas las consultas. Si mañana Producto decide que el umbral es de 35 segundos, habría que buscar y cambiar todas las copias. Queremos escribir la regla una sola vez.
Paso 1. Crear la vista con las columnas necesarias (nunca con SELECT *, lo veremos en el Ejemplo 8):
```sql
CREATE OR ALTER VIEW dbo.vw_reproducciones_validas
AS
SELECT reproduccion_id, usuario_id, cancion_id, fecha_hora,
       segundos_escuchados, dispositivo
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30;
GO
```
Paso 2. Usarla como si fuera una tabla:
```sql
SELECT (SELECT COUNT(*) FROM dbo.reproducciones)            AS total_reproducciones,
       (SELECT COUNT(*) FROM dbo.vw_reproducciones_validas) AS reproducciones_validas;
```
Paso 3. Filtrar y ordenar desde fuera, como en cualquier tabla. Reproducciones válidas de sofi.trap (usuario 4):
```sql
SELECT reproduccion_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo
FROM dbo.vw_reproducciones_validas
WHERE usuario_id = 4
ORDER BY fecha_hora;
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejemplo 2
**Vista que oculta columnas sensibles**<br>
Pregunta de negocio: el equipo de Atención al cliente necesita consultar usuarios, pero no debe ver el email (dato personal).
```sql
CREATE OR ALTER VIEW dbo.vw_usuarios_directorio
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM dbo.usuarios;
GO
```
```sql
SELECT usuario_id, nombre_usuario, plan_suscripcion, fecha_alta
FROM dbo.vw_usuarios_directorio
WHERE pais = 'ES'
ORDER BY fecha_alta;
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejemplo 3
**Vista sobre vista: reproducciones enriquecidas**<br>
Pregunta de negocio: casi todos los informes necesitan la reproducción válida junto con el usuario, la canción, el artista y el género. Son cuatro JOIN que todo el mundo repite.
Paso 1. Crear una vista que parte de `vw_reproducciones_validas` (una vista puede leer de otra vista) y añade el contexto:
```sql
CREATE OR ALTER VIEW dbo.vw_reproducciones_detalle
AS
SELECT v.reproduccion_id,
       v.fecha_hora,
       u.usuario_id,
       u.nombre_usuario,
       u.pais            AS pais_usuario,
       u.plan_suscripcion,
       c.titulo,
       a.nombre          AS artista,
       g.nombre          AS genero,
       v.dispositivo,
       v.segundos_escuchados
FROM dbo.vw_reproducciones_validas AS v
JOIN dbo.usuarios  AS u ON u.usuario_id = v.usuario_id
JOIN dbo.canciones AS c ON c.cancion_id = v.cancion_id
JOIN dbo.artistas  AS a ON a.artista_id = c.artista_id
JOIN dbo.generos   AS g ON g.genero_id  = c.genero_id;
GO
```
Paso 2. Con la vista, una pregunta como "¿qué artistas escuchan los usuarios de México?" se resuelve sin ningún `JOIN`:
```sql
SELECT artista,
       COUNT(*)                 AS reproducciones,
       COUNT(DISTINCT usuario_id) AS oyentes
FROM dbo.vw_reproducciones_detalle
WHERE pais_usuario = 'MX'
GROUP BY artista
ORDER BY reproducciones DESC, artista;
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejemplo 4
**Vista con agregación: indicadores por canción**<br>
Pregunta de negocio: el equipo de catálogo consulta a diario los indicadores de cada canción. Deben aparecer todas las canciones, también las que no tienen ninguna reproducción válida.
Paso 1. Crear la vista con `LEFT JOIN` desde `canciones` y agregación:
```sql
CREATE OR ALTER VIEW dbo.vw_kpi_cancion
AS
SELECT c.cancion_id,
       c.titulo,
       a.nombre                     AS artista,
       c.fecha_lanzamiento,
       COUNT(v.reproduccion_id)     AS reproducciones_validas,
       COUNT(DISTINCT v.usuario_id) AS oyentes,
       CAST(COALESCE(SUM(v.segundos_escuchados), 0) / 60.0 AS decimal(6,1)) AS minutos
FROM dbo.canciones AS c
JOIN dbo.artistas AS a ON a.artista_id = c.artista_id
LEFT JOIN dbo.vw_reproducciones_validas AS v ON v.cancion_id = c.cancion_id
GROUP BY c.cancion_id, c.titulo, a.nombre, c.fecha_lanzamiento;
GO
```
Paso 2. Canciones sin ninguna reproducción válida:
```sql
SELECT titulo, artista, fecha_lanzamiento
FROM dbo.vw_kpi_cancion
WHERE reproducciones_validas = 0
ORDER BY titulo;
```
Paso 3. Las 3 canciones con más minutos escuchados:
```sql
SELECT TOP (3) titulo, artista, reproducciones_validas, oyentes, minutos
FROM dbo.vw_kpi_cancion
ORDER BY minutos DESC;
```
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejemplo 5
**La trampa de `ORDER BY` en una vista**<br>
Pregunta de negocio: queremos que el catálogo salga "siempre ordenado" por duración.
Paso 1. El primer intento:
```sql
CREATE OR ALTER VIEW dbo.vw_canciones_ordenadas
AS
SELECT titulo, duracion_seg
FROM dbo.canciones
ORDER BY duracion_seg DESC;
GO
```
```
ERROR
```
Paso 2. El "truco" que circula por internet: añadir TOP (100) PERCENT.
```sql
CREATE OR ALTER VIEW dbo.vw_canciones_ordenadas
AS
SELECT TOP (100) PERCENT titulo, duracion_seg
FROM dbo.canciones
ORDER BY duracion_seg DESC;
GO
```
Paso 3. La forma correcta: la vista no ordena; ordena quien la consulta.
```sql
DROP VIEW IF EXISTS dbo.vw_canciones_ordenadas;
GO

SELECT titulo, duracion_seg
FROM dbo.canciones
ORDER BY duracion_seg DESC;
```
![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejemplo 6
**Vista con CTE recursiva: género principal de cada subgénero**<br>
Pregunta de negocio: cada subgénero, a cualquier profundidad, cuenta para su género principal (hijo directo de Música). La CTE recursiva que lo resuelve la hemos escrito varias veces. La guardamos como vista para no volver a escribirla.
Paso 1. Una vista puede contener CTE, incluidas las recursivas. La definición empieza directamente con WITH:
```sql
CREATE OR ALTER VIEW dbo.vw_genero_principal
AS
WITH arbol AS (
    SELECT genero_id, genero_id AS raiz_id
    FROM dbo.generos
    WHERE genero_padre_id = (SELECT genero_id FROM dbo.generos WHERE genero_padre_id IS NULL)

    UNION ALL

    SELECT g.genero_id, a.raiz_id
    FROM dbo.generos AS g
    JOIN arbol AS a ON g.genero_padre_id = a.genero_id
)
SELECT a.genero_id,
       g.nombre AS genero,
       r.nombre AS genero_principal
FROM arbol AS a
JOIN dbo.generos AS g ON g.genero_id = a.genero_id
JOIN dbo.generos AS r ON r.genero_id = a.raiz_id;
GO

SELECT genero_id, genero, genero_principal
FROM dbo.vw_genero_principal
ORDER BY genero_principal, genero;
```
Paso 2. Ahora la pregunta "reproducciones válidas por género principal" combina dos vistas y una tabla:
```sql
SELECT gp.genero_principal,
       COUNT(*) AS reproducciones_validas,
       CAST(SUM(v.segundos_escuchados) / 60.0 AS decimal(6,1)) AS minutos
FROM dbo.vw_reproducciones_validas AS v
JOIN dbo.canciones           AS c  ON c.cancion_id = v.cancion_id
JOIN dbo.vw_genero_principal AS gp ON gp.genero_id = c.genero_id
GROUP BY gp.genero_principal
ORDER BY reproducciones_validas DESC;
```
> La cláusula `OPTION (MAXRECURSION n)` no se puede escribir dentro de la vista. Si una jerarquía necesitara más de 100 niveles, el `OPTION` se añade al final de la consulta que **usa** la vista.
>
![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejemplo 7
**Consultar las vistas que existen y sus dependencias**<br>
Paso 1. Listar las vistas de la base de datos:
```sql
SELECT name AS vista
FROM sys.views
ORDER BY name;
```
Paso 2. Ver la definición de una vista:

```sql
EXEC sp_helptext N'dbo.vw_reproducciones_validas';
```
Devuelve, línea a línea, el texto completo del CREATE OR ALTER VIEW. En SSMS 22 también se obtiene con clic derecho sobre la vista → Script View as → CREATE To.

Paso 3. ¿Qué objetos dependen de la tabla `reproducciones`?
```sql
SELECT referencing_schema_name, referencing_entity_name
FROM sys.dm_sql_referencing_entities(N'dbo.reproducciones', N'OBJECT')
ORDER BY referencing_entity_name;
```
Paso 4. Solo aparecen las dependencias directas. Para seguir la cadena hay que preguntar por la vista:
```sql
SELECT referencing_schema_name, referencing_entity_name
FROM sys.dm_sql_referencing_entities(N'dbo.vw_reproducciones_validas', N'OBJECT')
ORDER BY referencing_entity_name;
```
![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejemplo 8
**La trampa de `SELECT *` en una vista**<br>
Contexto: SQL Server guarda la lista de columnas de la vista en el momento de crearla. Si después cambia la tabla, la vista no se entera.
Paso 1. Preparar una copia de `artistas` para no tocar las tablas del caso y crear sobre ella una vista con `SELECT *`:
```sql
DROP VIEW IF EXISTS dbo.vw_demo_artistas;
DROP TABLE IF EXISTS dbo.demo_artistas;

CREATE TABLE dbo.demo_artistas (
    artista_id  int            NOT NULL,
    nombre      nvarchar(100)  NOT NULL,
    pais        char(2)        NOT NULL
);

INSERT INTO dbo.demo_artistas (artista_id, nombre, pais)
SELECT artista_id, nombre, pais
FROM dbo.artistas;
GO

CREATE OR ALTER VIEW dbo.vw_demo_artistas
AS
SELECT * FROM dbo.demo_artistas;
GO

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;
```
Paso 2. Añadir una columna a la tabla y volver a consultar la vista:
```sql
ALTER TABLE dbo.demo_artistas ADD sello nvarchar(50) NULL;
GO

UPDATE dbo.demo_artistas SET sello = N'Sello Norte' WHERE artista_id = 1;

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;
```
**Salida esperada:** la misma de antes, **con tres columnas**. La columna `sello` no aparece aunque el `*` "debería" incluirla.<br>
Paso 3. Refrescar los metadatos de la vista:
```sql
EXEC sp_refreshview N'dbo.vw_demo_artistas';

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;
```
Paso 4. Limpiar los objetos de la demostración:
```sql
DROP VIEW IF EXISTS dbo.vw_demo_artistas;
DROP TABLE IF EXISTS dbo.demo_artistas;
```
![Captura Ejercicio 8](imagenes/08.png)<br>

---
## 2. Vistas actualizables y `WITH CHECK OPTION`

### Ejemplo 9
**Una vista de filas y el efecto de `WITH CHECK OPTION`**<br>
Pregunta de negocio: el equipo de conversión trabaja solo con usuarios Free.
Paso 1. Crear la vista sin CHECK OPTION y consultarla:
```sql
CREATE OR ALTER VIEW dbo.vw_usuarios_free
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM dbo.usuarios
WHERE plan_suscripcion = N'Free';
GO

SELECT usuario_id, nombre_usuario, pais, plan_suscripcion
FROM dbo.vw_usuarios_free
ORDER BY usuario_id;
```
Paso 2. Cambiar el plan de nachox a través de la vista, dentro de una transacción:
```sql
BEGIN TRAN;

UPDATE dbo.vw_usuarios_free
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'nachox';

SELECT COUNT(*) AS usuarios_free FROM dbo.vw_usuarios_free;

SELECT nombre_usuario, plan_suscripcion
FROM dbo.usuarios
WHERE nombre_usuario = N'nachox';

ROLLBACK;
```
El `UPDATE` ha cambiado la tabla `usuarios` y nachox ha "desaparecido" de la vista con la que se modificó. El `ROLLBACK` deshace el cambio.
Paso 3. Añadir WITH CHECK OPTION y repetir el mismo UPDATE:
```sql
CREATE OR ALTER VIEW dbo.vw_usuarios_free
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM dbo.usuarios
WHERE plan_suscripcion = N'Free'
WITH CHECK OPTION;
GO

UPDATE dbo.vw_usuarios_free
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'nachox';
```
```
ERROR
```
Paso 4. Los cambios que mantienen la fila dentro de la vista sí se permiten:
```sql
BEGIN TRAN;

UPDATE dbo.vw_usuarios_free
SET pais = 'AR'
WHERE nombre_usuario = N'nachox';

ROLLBACK;
```
![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejemplo 10
**Cuándo una vista no es actualizable**<br>
Paso 1. Intentar renombrar una canción a través de `vw_kpi_cancion`, que tiene `GROUP BY`:
```sql
UPDATE dbo.vw_kpi_cancion
SET titulo = N'Perreo Lunar (Remix)'
WHERE titulo = N'Perreo Lunar';
```
```
ERROR
```
Paso 2. Intentar cambiar a la vez el título (tabla `canciones`) y el artista (tabla `artistas`) a través de `vw_reproducciones_detalle`:
```sql
UPDATE dbo.vw_reproducciones_detalle
SET titulo  = N'Perreo Lunar (Remix)',
    artista = N'MC Brisa & Nébula'
WHERE reproduccion_id = 1;
```
```
ERROR
```
> Ninguna de las dos sentencias llega a ejecutarse: SQL Server las rechaza al compilarlas, así que no hace falta transacción. Que una vista **tenga** `JOIN` no la hace no actualizable: lo que no se permite es que **una misma sentencia** toque columnas de más de una tabla base. Lo comprobarás en los ejercicios.
>
![Captura Ejercicio 10](imagenes/10.png)<br>

---
## 3. Vistas con `SCHEMABINDING` y vistas materializadas (indexadas)

### Ejemplo 11
**Proteger una vista con SCHEMABINDING**<br>
Pregunta de negocio: el catálogo que consume la app de los sellos no puede romperse porque alguien cambie una tabla sin avisar.
Paso 1. Primer intento, con SELECT *:
```sql
CREATE OR ALTER VIEW dbo.vw_catalogo_canciones
WITH SCHEMABINDING
AS
SELECT * FROM dbo.canciones;
GO
```
```
ERROR
```
Paso 2. Segundo intento, con columnas explícitas pero el nombre de la tabla sin esquema:
```sql
CREATE OR ALTER VIEW dbo.vw_catalogo_canciones
WITH SCHEMABINDING
AS
SELECT cancion_id, titulo FROM canciones;
GO
```
```
ERROR
```
Paso 3. La versión correcta:
```sql
CREATE OR ALTER VIEW dbo.vw_catalogo_canciones
WITH SCHEMABINDING
AS
SELECT c.cancion_id,
       c.titulo,
       a.nombre AS artista,
       c.duracion_seg,
       c.fecha_lanzamiento
FROM dbo.canciones AS c
JOIN dbo.artistas  AS a ON a.artista_id = c.artista_id;
GO
```
Paso 4. Un compañero intenta ampliar la columna titulo:
```sql
ALTER TABLE dbo.canciones ALTER COLUMN titulo nvarchar(200) NOT NULL;
```
![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejemplo 12
**Vista materializada para el indicador más consultado**<br>
Pregunta de negocio: el contador de reproducciones válidas por canción aparece en la app, en la web y en los informes de los sellos. Se consulta miles de veces al día y hoy se recalcula en cada consulta.

Paso 1. Crear la vista con los requisitos de una vista indexada (tabla base, nombres de dos partes, COUNT_BIG(*) y SUM sobre una columna NOT NULL):
```sql
DROP VIEW IF EXISTS dbo.vw_ix_consumo_cancion;
GO

CREATE VIEW dbo.vw_ix_consumo_cancion
WITH SCHEMABINDING
AS
SELECT cancion_id,
       COUNT_BIG(*)             AS reproducciones_validas,
       SUM(segundos_escuchados) AS segundos
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30
GROUP BY cancion_id;
GO
```
Paso 2. Crear el índice clustered único. En este momento el resultado se calcula y se guarda:
```sql
CREATE UNIQUE CLUSTERED INDEX IX_vw_ix_consumo_cancion
    ON dbo.vw_ix_consumo_cancion (cancion_id);
GO

SELECT COUNT(*) AS filas_guardadas
FROM dbo.vw_ix_consumo_cancion WITH (NOEXPAND);
```
Hay 13 filas porque Latido y Sin Cobertura no tienen ninguna reproducción válida (una vista indexada no admite LEFT JOIN para incluirlas).

Paso 3. Consultarla con NOEXPAND:
```sql
SELECT TOP (5) c.titulo,
       v.reproducciones_validas,
       CAST(v.segundos / 60.0 AS decimal(6,1)) AS minutos
FROM dbo.vw_ix_consumo_cancion AS v WITH (NOEXPAND)
JOIN dbo.canciones AS c ON c.cancion_id = v.cancion_id
ORDER BY v.reproducciones_validas DESC, v.segundos DESC;
```
```La media y los minutos no se guardan (AVG y las expresiones sobre agregados no están permitidos), pero se calculan al consultar: segundos / 60.0 o segundos * 1.0 / reproducciones_validas. WITH (NOEXPAND) es una indicación para el optimizador que obliga a leer el resultado guardado. Sin la sugerencia, el optimizador puede decidir expandir la vista y recalcular desde reproducciones; en algunas ediciones de SQL Server nunca usa la vista indexada automáticamente, así que la práctica recomendada es indicar siempre NOEXPAND.```
Paso 4. Comprobar que el resultado guardado se mantiene solo. Latido no tiene reproducciones válidas; insertamos una dentro de una transacción:
```sql
BEGIN TRAN;

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (44, 8, 115, '2026-09-22 12:00', 330, N'Móvil', N'Canción');

SELECT cancion_id, reproducciones_validas, segundos
FROM dbo.vw_ix_consumo_cancion WITH (NOEXPAND)
WHERE cancion_id = 115;

ROLLBACK;
```
El INSERT en reproducciones ha actualizado también la vista indexada, en la misma transacción. Tras el ROLLBACK todo vuelve a su estado.

![Captura Ejercicio 12](imagenes/12.png)<br>
