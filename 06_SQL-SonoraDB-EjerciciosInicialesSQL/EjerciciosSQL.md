# 1. Exploración de la base de datos

### Ejercicio 1
```sql
SELECT @@VERSION AS version_completa,
       SERVERPROPERTY('ProductMajorVersion') AS version_principal;
```
![Captura Ejercicio 1](imagenes/01.png)

---

### Ejercicio 2
```sql
SELECT name 
FROM sys.tables
ORDER BY name ASC
```
![Captura Ejercicio 2](imagenes/02.png)

---

### Ejercicio 3
```sql
SELECT 
    COLUMN_NAME, 
    DATA_TYPE, 
    CHARACTER_MAXIMUM_LENGTH, 
    IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'reproducciones';
```
![Captura Ejercicio 3](imagenes/03.png)

---

# 2. Consultas básicas: SELECT, WHERE y ORDER BY

### Ejercicio 4
```sql
SELECT nombre_usuario, plan_suscripcion, fecha_alta
FROM usuarios
WHERE pais = 'ES'
ORDER BY fecha_alta ASC
```
![Captura Ejercicio 4](imagenes/04.png)

---

### Ejercicio 5
```sql
SELECT titulo, duracion_seg, fecha_lanzamiento
FROM canciones
WHERE (fecha_lanzamiento BETWEEN '2026-01-01' AND '2026-12-31')
AND (duracion_seg BETWEEN 170 AND 200)
ORDER BY fecha_lanzamiento
```
![Captura Ejercicio 5](imagenes/05.png)

---

### Ejercicio 6
LIKE '%_%' devuelve todos los usuarios porque la expresión representa cualquier carater una vez (_) después de cualquier cadena y seguido de cualquier cadena, por lo que no filtra nada
```sql
SELECT nombre_usuario
FROM usuarios
WHERE nombre_usuario LIKE '%\_%' ESCAPE '\'
```
![Captura Ejercicio 6](imagenes/06.png)

---

### Ejercicio 7
```sql
SELECT DISTINCT dispositivo
FROM reproducciones
```
![Captura Ejercicio 7](imagenes/07.png)

---

### Ejercicio 8
El operador = NULL devuelve 0 filas pq no es válido, hay que usar IS NULL
```sql
SELECT reproduccion_id, usuario_id, fecha_hora
FROM reproducciones
WHERE cancion_id IS NULL
```
![Captura Ejercicio 8](imagenes/08.png)

---

### Ejercicio 9
```sql
SELECT TOP (2) WITH TIES 
    reproduccion_id, 
    usuario_id, 
    cancion_id, 
    segundos_escuchados
FROM reproducciones
ORDER BY segundos_escuchados DESC;
```
![Captura Ejercicio 9](imagenes/09.png)

---

### Ejercicio 10
```sql
SELECT titulo
FROM canciones
ORDER BY titulo ASC
OFFSET 5 ROWS
FETCH NEXT 5 ROWS ONLY;
```
![Captura Ejercicio 10](imagenes/10.png)

---

# 3. Expresiones y funciones

### Ejercicio 11
```sql
SELECT titulo,
duracion_seg,
CASE WHEN(duracion_seg < 180) THEN 'Corta'
WHEN (duracion_seg BETWEEN 180 AND 240) THEN 'MEDIA'  
WHEN (duracion_seg > 240) THEN 'LARGA'
END AS categoria
FROM canciones
WHERE artista_id = 5
ORDER BY titulo;
```
![Captura Ejercicio 11](imagenes/11.png)

---

### Ejercicio 12
```sql
SELECT 
nombre,
CONCAT(nombre, ' ', '(', pais, ')') AS etiqueta,
LEN(nombre) AS longitud
FROM artistas
ORDER BY nombre;
```
```sql
SELECT 
nombre,
nombre || ' ' || '(' || pais || ')' AS etiqueta,
LEN(nombre) AS longitud
FROM artistas
ORDER BY nombre;
```
![Captura Ejercicio 12](imagenes/12.png)

---

### Ejercicio 13
```sql
SELECT 
nombre_usuario,
fecha_alta,
DATEDIFF(day, fecha_alta, '2026-09-24') AS dias_antiguedad
FROM usuarios
ORDER BY dias_antiguedad DESC
```
![Captura Ejercicio 13](imagenes/13.png)

---

### Ejercicio 14
```sql
SELECT 
reproduccion_id,
CAST(fecha_hora AS date) AS fecha,
CAST(fecha_hora AS time(0)) AS hora,
segundos_escuchados
FROM reproducciones
WHERE usuario_id = 3
ORDER BY fecha, hora;
```
![Captura Ejercicio 14](imagenes/14.png)

---

# 4. Funciones de agregación, GROUP BY y HAVING

### Ejercicio 15
```sql
SELECT 
COUNT(DISTINCT cancion_id) AS num_canciones,
MIN(duracion_seg) AS duracion_min,
MAX(duracion_seg) AS duracion_max,
ROUND(AVG(duracion_seg),0) AS media_entera,
AVG(duracion_seg) AS media_decimal
FROM canciones
```
![Captura Ejercicio 15](imagenes/15.png)

---

### Ejercicio 16
COUNT(cancion_id): Cuenta únicamente las filas donde la columna cancion_id tiene un valor válido (no es NULL) y COUNT(*) cuenta todo
```sql
SELECT 
COUNT(*) AS total_filas,
COUNT(cancion_id) AS con_cancion,
COUNT(DISTINCT cancion_id) AS canciones_distintas,
COUNT(DISTINCT usuario_id) AS usuarios_distintos
FROM reproducciones
```
![Captura Ejercicio 16](imagenes/16.png)

---

### Ejercicio 17
```sql
SELECT 
dispositivo,
COUNT(*) AS reproducciones,
SUM(segundos_escuchados) AS segundos, 
ROUND(SUM(segundos_escuchados) / 60.0, 1) AS minutos
FROM reproducciones
GROUP BY dispositivo
ORDER BY reproducciones DESC
```
![Captura Ejercicio 17](imagenes/17.png)

---

### Ejercicio 18
```sql
SELECT
CASE WHEN(duracion_seg < 180) THEN 'Corta'
WHEN (duracion_seg BETWEEN 180 AND 240) THEN 'MEDIA'  
WHEN (duracion_seg > 240) THEN 'LARGA'
END AS categoria,
ROUND(AVG(duracion_seg),0),
COUNT(cancion_id) AS num_canciones
FROM canciones
GROUP BY 
	CASE 
	WHEN(duracion_seg < 180) THEN 'Corta'
	WHEN (duracion_seg BETWEEN 180 AND 240) THEN 'MEDIA'  
	WHEN (duracion_seg > 240) THEN 'LARGA'
	END
ORDER BY num_canciones DESC, categoria;
```
![Captura Ejercicio 18](imagenes/18.png)

---

# 5. JOIN y UNION

### Ejercicio 19
```sql
SELECT u.nombre_usuario,
COUNT(r.reproduccion_id) AS num_reproducciones,
SUM(r.segundos_escuchados) AS total_segundos
FROM usuarios u
INNER JOIN reproducciones r
ON u.usuario_id = r.usuario_id
WHERE tipo_contenido = 'Canción'
GROUP BY u.nombre_usuario
HAVING COUNT(r.reproduccion_id) > 3
AND SUM(segundos_escuchados) > 800
ORDER BY total_segundos DESC;

```
![Captura Ejercicio 19](imagenes/19.png)

---

### Ejercicio 20
```sql
SELECT u.plan_suscripcion, 
r.tipo_contenido,
COUNT(r.reproduccion_id) AS reproducciones
FROM usuarios u
INNER JOIN reproducciones r
ON u.usuario_id = r.usuario_id
GROUP BY u.plan_suscripcion, r.tipo_contenido
ORDER BY u.plan_suscripcion, r.tipo_contenido
```
![Captura Ejercicio 20](imagenes/20.png)

---


### Ejercicio 21
```sql
SELECT a.nombre, c.titulo, g.nombre
FROM canciones c
INNER JOIN artistas a
ON c.artista_id = a.artista_id
INNER JOIN generos g
ON c.genero_id = g.genero_id
WHERE a.pais = 'ES'
ORDER BY a.nombre, c.titulo;
```
![Captura Ejercicio 21](imagenes/21.png)

---

### Ejercicio 22
```sql
SELECT 
r.fecha_hora,
u.nombre_usuario,
c.titulo,
a.nombre
FROM reproducciones r
INNER JOIN usuarios u
ON r.usuario_id = u.usuario_id
INNER JOIN canciones c
ON r.cancion_id = c.cancion_id
INNER JOIN artistas a
ON c.artista_id = a.artista_id
WHERE fecha_hora BETWEEN '2026-09-16 00:00:00' AND '2026-09-17 00:00:00'
ORDER BY r.fecha_hora;
```
![Captura Ejercicio 22](imagenes/22.png)

---

### Ejercicio 23
Faltaba aplicar LEFT JOIN ambas tablas para traer el resto de datos aunque no haya registros
```sql
SELECT 
r.fecha_hora,
u.nombre_usuario,
COALESCE(c.titulo, '(Anuncio)') AS titulo,
COALESCE(a.nombre, '-') AS artista
FROM reproducciones r
INNER JOIN usuarios u
ON r.usuario_id = u.usuario_id
LEFT JOIN canciones c
ON r.cancion_id = c.cancion_id
LEFT JOIN artistas a
ON c.artista_id = a.artista_id
WHERE fecha_hora BETWEEN '2026-09-16 00:00:00' AND '2026-09-17 00:00:00'
ORDER BY r.fecha_hora;
```
![Captura Ejercicio 23](imagenes/23.png)

---

### Ejercicio 24
```sql
SELECT 
u.nombre_usuario,
u.plan_suscripcion,
u.fecha_alta
FROM usuarios u
LEFT JOIN reproducciones r
ON u.usuario_id = r.usuario_id
WHERE r.usuario_id IS NULL
```
![Captura Ejercicio 24](imagenes/24.png)

---

### Ejercicio 25
```sql
SELECT 
a.nombre,
COALESCE(COUNT(r.reproduccion_id), 0) AS reproducciones
FROM artistas a
LEFT JOIN  canciones c
ON a.artista_id = c.artista_id
LEFT JOIN reproducciones r
ON c.cancion_id = r.cancion_id
GROUP BY a.nombre
ORDER BY reproducciones DESC, a.nombre
```
![Captura Ejercicio 25](imagenes/25.png)

---

### Ejercicio 26
```sql
SELECT 
e.nombre AS empleado,
e.puesto,
COALESCE(j.nombre, '(sin jefe)') AS jefe
FROM empleados e
LEFT JOIN empleados j
ON e.jefe_id = j.empleado_id
ORDER BY e.empleado_id
```
![Captura Ejercicio 26](imagenes/26.png)

---

### Ejercicio 27
```sql
SELECT 
g.nombre,
COUNT(r.reproduccion_id) AS reproducciones_validas,
ROUND(SUM(r.segundos_escuchados/60.0),1) AS minutos
FROM generos g
INNER JOIN canciones c
ON g.genero_id = c.genero_id
INNER JOIN reproducciones r
ON c.cancion_id = r.cancion_id
WHERE r.tipo_contenido = 'Canción' 
AND r.segundos_escuchados > 30
GROUP BY g.nombre
HAVING COUNT(r.reproduccion_id) > 3
ORDER BY reproducciones_validas DESC
```
![Captura Ejercicio 27](imagenes/27.png)

---

### Ejercicio 28
Con UNION ALL salen más registros ya que con que el país este en una de las 2 tablas ya cuenta
```sql
SELECT DISTINCT pais
FROM usuarios
UNION
SELECT DISTINCT pais
FROM artistas
```
```sql
SELECT DISTINCT pais
FROM usuarios
UNION ALL
SELECT DISTINCT pais
FROM artistas
```
![Captura Ejercicio 28](imagenes/28.png)

---

# 6. DDL: crear y modificar tablas

### Ejercicio 29
```sql
CREATE TABLE dbo.playlists (
    playlist_id     int           IDENTITY(1,1) NOT NULL,
    usuario_id      int           NOT NULL,
    nombre          nvarchar(100) NOT NULL,
    es_publica      bit           NOT NULL CONSTRAINT DF_playlists_es_publica DEFAULT 0,
    fecha_creacion  datetime2(0)  NOT NULL CONSTRAINT DF_playlists_fecha_creacion DEFAULT SYSDATETIME(),
    CONSTRAINT PK_playlists PRIMARY KEY (playlist_id),
    CONSTRAINT FK_playlists_usuarios FOREIGN KEY (usuario_id)
        REFERENCES dbo.usuarios (usuario_id)
);
```
![Captura Ejercicio 29](imagenes/29.png)

---

### Ejercicio 30
```sql
CREATE TABLE dbo.playlist_canciones (
    playlist_id     int           NOT NULL,
    cancion_id      int           NOT NULL,
    fecha_agregada  datetime2(0)  NOT NULL CONSTRAINT DF_playlist_canciones_fecha_agregada DEFAULT SYSDATETIME(),
    CONSTRAINT PK_playlist_canciones PRIMARY KEY (playlist_id, cancion_id),
    CONSTRAINT FK_playlist_canciones_playlists FOREIGN KEY (playlist_id)
        REFERENCES dbo.playlists (playlist_id),
    CONSTRAINT FK_playlist_canciones_canciones FOREIGN KEY (cancion_id)
        REFERENCES dbo.canciones (cancion_id)
);
```
![Captura Ejercicio 30](imagenes/30.png)

---

### Ejercicio 31
```sql
ALTER TABLE dbo.playlists 
ADD descripcion nvarchar(200) NULL;

ALTER TABLE dbo.playlists 
ADD CONSTRAINT CK_playlists_nombre_min_length CHECK (LEN(nombre) >= 3);

SELECT 
    COLUMN_NAME, 
    DATA_TYPE, 
    CHARACTER_MAXIMUM_LENGTH, 
    IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'playlists'
ORDER BY ORDINAL_POSITION ASC;
```
![Captura Ejercicio 31](imagenes/31.png)

---

# 7. DML: insertar, actualizar y borrar

### Ejercicio 32
```sql
INSERT INTO dbo.playlists (usuario_id, nombre) VALUES
(1, N'Perreo Mañanero'),
(2, N'Rock para currar'),
(3, N'Code & Techno');

SELECT 
    playlist_id, 
    usuario_id, 
    nombre, 
    es_publica, 
    fecha_creacion, 
    descripcion
FROM dbo.playlists;
```
![Captura Ejercicio 32](imagenes/32.png)

---

### Ejercicio 33
```sql
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id) VALUES
(1, 103),
(1, 104),
(1, 113);


INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id) VALUES
(2, 106),
(2, 107),
(2, 110);

INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
SELECT 
    3 AS playlist_id, 
    c.cancion_id
FROM dbo.canciones c
INNER JOIN dbo.generos g 
    ON c.genero_id = g.genero_id
WHERE g.nombre IN ('House', 'Techno');
```
![Captura Ejercicio 33](imagenes/33.png)

---

### Ejercicio 34
```sql
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES (1, 103);

INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES (1, 999);

INSERT INTO dbo.playlists (usuario_id, nombre)
VALUES (1, 'AB');

INSERT INTO dbo.playlists (usuario_id, nombre)
VALUES (1, N'Perreo Mañanero');
```
![Captura Ejercicio 34](imagenes/34.png)

---

### Ejercicio 35
```sql
UPDATE dbo.playlists
SET descripcion = N'Guitarras para la oficina'
WHERE playlist_id = 2;

UPDATE p
SET p.es_publica = 1
FROM dbo.playlists p
INNER JOIN dbo.usuarios u 
    ON p.usuario_id = u.usuario_id
WHERE u.plan_suscripcion = 'Premium';
```
![Captura Ejercicio 35](imagenes/35.png)

---

### Ejercicio 36
```sql
SELECT 
    p.playlist_id,
    u.nombre_usuario AS dueno,
    p.nombre,
    p.es_publica,
    COUNT(pc.cancion_id) AS numero_canciones
FROM dbo.playlists p
INNER JOIN dbo.usuarios u 
    ON p.usuario_id = u.usuario_id
INNER JOIN dbo.playlist_canciones pc 
    ON p.playlist_id = pc.playlist_id
GROUP BY 
    p.playlist_id, 
    u.nombre_usuario, 
    p.nombre, 
    p.es_publica
ORDER BY p.playlist_id ASC;
```
![Captura Ejercicio 36](imagenes/36.png)

---

### Ejercicio 37
```sql
DELETE FROM dbo.playlist_canciones
WHERE playlist_id = 2 AND cancion_id = 110;

DELETE FROM dbo.playlists
WHERE playlist_id = 3;


DELETE FROM dbo.playlist_canciones
WHERE playlist_id = 3;

DELETE FROM dbo.playlists
WHERE playlist_id = 3;
```
![Captura Ejercicio 37](imagenes/37.png)

---

### Ejercicio 38
```sql
BEGIN TRANSACTION;

UPDATE dbo.usuarios
SET plan_suscripcion = 'Premium'
WHERE usuario_id = 2;

SELECT usuario_id, nombre_usuario, plan_suscripcion
FROM dbo.usuarios
WHERE usuario_id = 2;

ROLLBACK TRANSACTION;

SELECT usuario_id, nombre_usuario, plan_suscripcion
FROM dbo.usuarios
WHERE usuario_id = 2;
```
![Captura Ejercicio 38](imagenes/38.png)

---

### Ejercicio 39
```sql
DROP TABLE IF EXISTS dbo.playlist_canciones;
DROP TABLE IF EXISTS dbo.playlists;

SELECT name
FROM sys.tables
WHERE schema_id = SCHEMA_ID('dbo')
ORDER BY name ASC;
```
![Captura Ejercicio 39](imagenes/39.png)