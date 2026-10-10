### Ejercicio 1
```sql
DROP TABLE IF EXISTS artistas_copia;

SELECT *
INTO artistas_copia
FROM artistas;

SELECT COUNT(*) AS filas_totales
FROM artistas;
```

![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejercicio 2
```sql
DROP TABLE IF EXISTS usuarios_latam;

SELECT usuario_id, 
nombre_usuario,
pais,
plan_suscripcion
INTO usuarios_latam
FROM usuarios
WHERE pais IN ('MX', 'AR', 'CO', 'PR');

SELECT *
FROM usuarios_latam
ORDER BY pais, nombre_usuario;
```

![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
```sql
DROP TABLE IF EXISTS stg_usuarios_2309;

SELECT *
INTO stg_usuarios_2309
FROM usuarios
WHERE 1 = 0;

SELECT COUNT(*) AS filas
FROM dbo.stg_usuarios_2309;
```

![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejercicio 4
```sql
DROP TABLE IF EXISTS anuncios_emitidos;

SELECT reproduccion_id,
usuario_id,
fecha_hora,
dispositivo
INTO anuncios_emitidos
FROM reproducciones
WHERE tipo_contenido = N'Anuncio';

SELECT *
FROM anuncios_emitidos
ORDER BY reproduccion_id;
```

![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
```sql
DROP TABLE IF EXISTS cruce_paises;

SELECT u.pais AS pais_usuario,
a.pais AS pais_artista,
COUNT(*) AS reproducciones
INTO cruce_paises
FROM reproducciones AS r
JOIN usuarios  AS u ON u.usuario_id = r.usuario_id
JOIN canciones AS c ON c.cancion_id = r.cancion_id
JOIN artistas  AS a ON a.artista_id = c.artista_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
GROUP BY u.pais, a.pais;

SELECT TOP 5 *
FROM cruce_paises
ORDER BY reproducciones DESC, pais_usuario, pais_artista;
```

![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
```sql
DROP TABLE IF EXISTS canciones_ficha;

SELECT cancion_id,
titulo,
CAST(duracion_seg / 60.0 AS decimal(4,1)) AS duracion_min,
CAST(CASE
    WHEN duracion_seg >= 300 THEN N'Larga'
    WHEN duracion_seg >= 180 THEN N'Media'
    ELSE N'Corta'
END AS nvarchar(10)) AS categoria
INTO canciones_ficha
FROM canciones;

SELECT COLUMN_NAME,
DATA_TYPE,
CHARACTER_MAXIMUM_LENGTH,
NUMERIC_PRECISION,
NUMERIC_SCALE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'canciones_ficha'
ORDER BY ORDINAL_POSITION;

SELECT categoria,
COUNT(*) AS canciones
FROM canciones_ficha
GROUP BY categoria
ORDER BY categoria;
```

![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejercicio 7
```sql
DROP TABLE IF EXISTS seguimiento_lanzamientos;

SELECT cancion_id,
titulo,
fecha_lanzamiento,
CAST(N'Sin revisar' AS nvarchar(30)) AS estado,
CAST(NULL AS nvarchar(100)) AS revisado_por,
CAST(NULL AS date) AS fecha_revision
INTO seguimiento_lanzamientos
FROM canciones
WHERE fecha_lanzamiento >= '2026-08-01';

UPDATE seguimiento_lanzamientos
SET estado = N'Revisado: apta para portada',
revisado_por = N'Carmen Lozano',
fecha_revision = '2026-09-23'
WHERE cancion_id = 113;

SELECT *
FROM seguimiento_lanzamientos
ORDER BY fecha_lanzamiento;
```

![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
```sql
DROP TABLE IF EXISTS catalogo_completo;

SELECT c.cancion_id,
c.titulo,
a.nombre AS artista,
a.pais AS pais_artista,
g.nombre AS genero,
gp.nombre AS genero_padre
INTO catalogo_completo
FROM canciones AS c
JOIN artistas AS a ON a.artista_id = c.artista_id
JOIN generos AS g ON g.genero_id = c.genero_id
JOIN generos AS gp ON gp.genero_id = g.genero_padre_id;

SELECT genero_padre,
COUNT(*) AS canciones
FROM catalogo_completo
GROUP BY genero_padre
ORDER BY canciones DESC, genero_padre;
```

![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejercicio 9
```sql
DROP TABLE IF EXISTS actividad_usuarios;

WITH recuentos AS (
    SELECT usuario_id,
    SUM(CASE WHEN tipo_contenido = N'Canción' AND segundos_escuchados >= 30 THEN 1 ELSE 0 END) AS validas,
    SUM(CASE WHEN tipo_contenido = N'Canción' AND segundos_escuchados < 30 THEN 1 ELSE 0 END) AS saltos,
    SUM(CASE WHEN tipo_contenido = N'Anuncio' THEN 1 ELSE 0 END) AS anuncios
    FROM reproducciones
    GROUP BY usuario_id
)
SELECT u.usuario_id,
u.nombre_usuario,
u.plan_suscripcion,
ISNULL(r.validas, 0) AS validas,
ISNULL(r.saltos, 0) AS saltos,
ISNULL(r.anuncios, 0) AS anuncios
INTO actividad_usuarios
FROM usuarios AS u
LEFT JOIN recuentos AS r ON r.usuario_id = u.usuario_id;

SELECT *
FROM actividad_usuarios
ORDER BY usuario_id;
```

![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejercicio 10
```sql
DROP TABLE IF EXISTS organigrama_plano;

WITH jerarquia AS (
    SELECT empleado_id,
    nombre,
    puesto,
    0 AS nivel,
    CAST(nombre AS nvarchar(500)) AS ruta
    FROM empleados
    WHERE jefe_id IS NULL

    UNION ALL

    SELECT e.empleado_id,
    e.nombre,
    e.puesto,
    j.nivel + 1,
    CAST(j.ruta + N' > ' + e.nombre AS nvarchar(500))
    FROM empleados AS e
    JOIN jerarquia AS j ON e.jefe_id = j.empleado_id
)
SELECT empleado_id,
nombre,
puesto,
nivel,
ruta
INTO organigrama_plano
FROM jerarquia;


SELECT nivel,
COUNT(*) AS empleados
FROM organigrama_plano
GROUP BY nivel
ORDER BY nivel;


SELECT nombre,
puesto,
nivel
FROM organigrama_plano
WHERE ruta LIKE N'%Raúl Benet%'
ORDER BY nivel, nombre;
```

![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
```sql
DROP TABLE IF EXISTS personas_por_pais;

SELECT pais,
CAST(N'Usuario' AS nvarchar(10)) AS tipo,
nombre_usuario AS nombre
INTO personas_por_pais
FROM usuarios

UNION ALL

SELECT pais,
N'Artista',
nombre
FROM artistas;

SELECT pais,
SUM(CASE WHEN tipo = N'Usuario' THEN 1 ELSE 0 END) AS usuarios,
SUM(CASE WHEN tipo = N'Artista' THEN 1 ELSE 0 END) AS artistas
FROM personas_por_pais
GROUP BY pais
ORDER BY usuarios DESC, pais;
```

![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejercicio 12
```sql
DROP TABLE IF EXISTS foto_usuarios_plan;

SELECT plan_suscripcion,
COUNT(*) AS usuarios
INTO foto_usuarios_plan
FROM usuarios
GROUP BY plan_suscripcion;

SELECT *
FROM foto_usuarios_plan
ORDER BY usuarios DESC;


BEGIN TRANSACTION;

UPDATE usuarios
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'nachox';

SELECT f.plan_suscripcion,
f.usuarios AS usuarios_foto,
a.usuarios AS usuarios_ahora
FROM foto_usuarios_plan AS f
JOIN (
    SELECT plan_suscripcion,
    COUNT(*) AS usuarios
    FROM usuarios
    GROUP BY plan_suscripcion
) AS a ON a.plan_suscripcion = f.plan_suscripcion
WHERE f.usuarios <> a.usuarios
ORDER BY f.plan_suscripcion;

ROLLBACK TRANSACTION;
```

![Captura Ejercicio 12](imagenes/12.png)<br>

---

### Ejercicio 13
```sql
SET XACT_ABORT ON;

DROP TABLE IF EXISTS ranking_artistas_nueva;

SELECT a.artista_id,
a.nombre AS artista,
COUNT(*) AS reproducciones_validas,
COUNT(DISTINCT r.usuario_id) AS oyentes
INTO ranking_artistas_nueva
FROM reproducciones AS r
JOIN canciones AS c ON c.cancion_id = r.cancion_id
JOIN artistas AS a ON a.artista_id = c.artista_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
GROUP BY a.artista_id, a.nombre;


SELECT COUNT(*) AS filas,
COUNT(*) - COUNT(DISTINCT artista_id) AS ids_repetidos
FROM ranking_artistas_nueva;

IF NOT EXISTS (SELECT 1 FROM ranking_artistas_nueva)
OR EXISTS (
    SELECT artista_id
    FROM ranking_artistas_nueva
    GROUP BY artista_id
    HAVING COUNT(*) > 1
)
BEGIN
    THROW 50001, N'Validación fallida: tabla vacía o con artista_id repetidos', 1;
END;


BEGIN TRANSACTION;

DROP TABLE IF EXISTS ranking_artistas;

EXEC sp_rename 'ranking_artistas_nueva', 'ranking_artistas';

ALTER TABLE ranking_artistas
ADD CONSTRAINT PK_ranking_artistas PRIMARY KEY (artista_id);

COMMIT TRANSACTION;


SELECT artista,
reproducciones_validas,
oyentes
FROM ranking_artistas
ORDER BY reproducciones_validas DESC, artista;
```

![Captura Ejercicio 13](imagenes/13.png)<br>

---