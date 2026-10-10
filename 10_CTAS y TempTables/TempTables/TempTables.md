### Ejercicio 1
```sql
DROP TABLE IF EXISTS #lanzamientos_2026;

SELECT c.cancion_id,
c.titulo,
a.nombre AS artista,
c.fecha_lanzamiento
INTO #lanzamientos_2026
FROM canciones AS c
JOIN artistas AS a ON a.artista_id = c.artista_id
WHERE c.fecha_lanzamiento >= '2026-01-01'
  AND c.fecha_lanzamiento < '2027-01-01';

SELECT artista,
COUNT(*) AS lanzamientos
FROM #lanzamientos_2026
GROUP BY artista
ORDER BY lanzamientos DESC, artista;
```

![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejercicio 2
```sql
DROP TABLE IF EXISTS #usuarios_pago;

CREATE TABLE #usuarios_pago (
    usuario_id        int           NOT NULL PRIMARY KEY,
    nombre_usuario    nvarchar(50)  NOT NULL,
    pais              char(2)       NOT NULL,
    plan_suscripcion  nvarchar(20)  NOT NULL
);

INSERT INTO #usuarios_pago (usuario_id, nombre_usuario, pais, plan_suscripcion)
SELECT usuario_id,
nombre_usuario,
pais,
plan_suscripcion
FROM usuarios
WHERE plan_suscripcion IN (N'Premium', N'Familiar');

SELECT pais,
COUNT(*) AS usuarios_pago
FROM #usuarios_pago
GROUP BY pais
ORDER BY usuarios_pago DESC, pais;


INSERT INTO #usuarios_pago (usuario_id, nombre_usuario, pais, plan_suscripcion)
SELECT usuario_id,
nombre_usuario,
pais,
plan_suscripcion
FROM usuarios
WHERE plan_suscripcion IN (N'Premium', N'Familiar');
```

![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
```sql
DROP TABLE IF EXISTS #largas;

SELECT cancion_id,
titulo,
duracion_seg
INTO #largas
FROM canciones
WHERE duracion_seg > 300;

SELECT COUNT(*) AS canciones_largas
FROM #largas;
```

![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejercicio 4
```sql
DROP TABLE IF EXISTS #paises;

CREATE TABLE #paises (pais char(2) NOT NULL);
DECLARE @paises TABLE (pais char(2) NOT NULL);

INSERT INTO #paises (pais) VALUES ('ES'), ('MX');
INSERT INTO @paises (pais) VALUES ('ES'), ('MX');

SELECT COUNT(*) AS a FROM #paises;
SELECT COUNT(*) AS b FROM @paises;
GO

SELECT COUNT(*) AS c FROM #paises;
SELECT COUNT(*) AS d FROM @paises;
GO

SELECT COUNT(*) AS e FROM #paises;
GO
```

![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
```sql
DROP TABLE IF EXISTS #validas;

CREATE TABLE #validas (
    reproduccion_id      int          NOT NULL PRIMARY KEY,
    usuario_id           int          NOT NULL,
    cancion_id           int          NOT NULL,
    segundos_escuchados  int          NOT NULL,
    dispositivo          nvarchar(20) NOT NULL
);

INSERT INTO #validas (reproduccion_id, usuario_id, cancion_id, segundos_escuchados, dispositivo)
SELECT reproduccion_id,
usuario_id,
cancion_id,
segundos_escuchados,
dispositivo
FROM reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30;


SELECT u.pais,
COUNT(*) AS reproducciones,
CAST(SUM(v.segundos_escuchados) / 60.0 AS decimal(10,1)) AS minutos
FROM #validas AS v
JOIN usuarios AS u ON u.usuario_id = v.usuario_id
GROUP BY u.pais
ORDER BY reproducciones DESC, u.pais;


SELECT c.titulo
FROM canciones AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM #validas AS v
    WHERE v.cancion_id = c.cancion_id
)
ORDER BY c.titulo;


SELECT u.nombre_usuario,
u.plan_suscripcion
FROM usuarios AS u
WHERE u.usuario_id NOT IN (SELECT usuario_id FROM #validas)
ORDER BY u.nombre_usuario;
```

![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
```sql
DROP TABLE IF EXISTS #validas_semana;

CREATE TABLE #validas_semana (
    reproduccion_id      int          NOT NULL PRIMARY KEY,
    usuario_id           int          NOT NULL,
    cancion_id           int          NOT NULL,
    segundos_escuchados  int          NOT NULL,
    dispositivo          nvarchar(20) NOT NULL
);

INSERT INTO #validas_semana (reproduccion_id, usuario_id, cancion_id, segundos_escuchados, dispositivo)
SELECT reproduccion_id,
usuario_id,
cancion_id,
segundos_escuchados,
dispositivo
FROM reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30
  AND fecha_hora >= '2026-09-16'
  AND fecha_hora < '2026-09-23';

DECLARE @tarifas TABLE (
    plan_suscripcion  nvarchar(20)  NOT NULL,
    euros_minuto      decimal(4,2)  NOT NULL
);

INSERT INTO @tarifas (plan_suscripcion, euros_minuto)
VALUES (N'Premium', 0.08),
(N'Familiar', 0.08),
(N'Free', 0.02);

SELECT u.plan_suscripcion,
CAST(SUM(v.segundos_escuchados) / 60.0 AS decimal(10,1)) AS minutos,
t.euros_minuto,
CAST(SUM(v.segundos_escuchados) / 60.0 * t.euros_minuto AS decimal(10,2)) AS importe
FROM #validas_semana AS v
JOIN usuarios AS u ON u.usuario_id = v.usuario_id
JOIN @tarifas AS t ON t.plan_suscripcion = u.plan_suscripcion
GROUP BY u.plan_suscripcion, t.euros_minuto
ORDER BY importe DESC;
```

![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejercicio 7
```sql
DROP TABLE IF EXISTS #catalogo;

CREATE TABLE #catalogo (
    cancion_id    int            NOT NULL PRIMARY KEY,
    titulo        nvarchar(150)  NOT NULL,
    duracion_seg  int            NOT NULL,
    formato       nvarchar(10)   NULL
);

INSERT INTO #catalogo (cancion_id, titulo, duracion_seg)
SELECT cancion_id,
titulo,
duracion_seg
FROM canciones;

UPDATE #catalogo
SET formato = CASE
    WHEN duracion_seg < 180 THEN N'Corta'
    WHEN duracion_seg <= 300 THEN N'Estándar'
    ELSE N'Larga'
END;

SELECT formato,
COUNT(*) AS canciones
FROM #catalogo
GROUP BY formato
ORDER BY canciones DESC, formato;


DELETE FROM #catalogo
WHERE formato = N'Corta';

SELECT (SELECT COUNT(*) FROM #catalogo) AS filas_catalogo_temporal,
(SELECT COUNT(*) FROM canciones) AS filas_canciones;
```

![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
```sql
DROP TABLE IF EXISTS ##artistas_semana;

CREATE TABLE ##artistas_semana (
    artista         nvarchar(100)  NOT NULL PRIMARY KEY,
    reproducciones  int            NOT NULL,
    minutos         decimal(10,1)  NOT NULL
);

INSERT INTO ##artistas_semana (artista, reproducciones, minutos)
SELECT a.nombre,
COUNT(*),
CAST(SUM(r.segundos_escuchados) / 60.0 AS decimal(10,1))
FROM reproducciones AS r
JOIN canciones AS c ON c.cancion_id = r.cancion_id
JOIN artistas AS a ON a.artista_id = c.artista_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
  AND r.fecha_hora >= '2026-09-16'
  AND r.fecha_hora < '2026-09-23'
GROUP BY a.nombre;


SELECT artista,
reproducciones,
minutos
FROM ##artistas_semana
WHERE reproducciones > 1
ORDER BY reproducciones DESC, artista;
```

![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejercicio 9
```sql
DROP TABLE IF EXISTS #precios;

CREATE TABLE #precios (
    plan_suscripcion  nvarchar(20)  NOT NULL PRIMARY KEY,
    precio_mes        decimal(5,2)  NOT NULL
);

INSERT INTO #precios (plan_suscripcion, precio_mes)
VALUES (N'Premium', 10.99), (N'Familiar', 17.99);

DECLARE @cambios TABLE (
    plan_suscripcion  nvarchar(20)  NOT NULL,
    precio_nuevo      decimal(5,2)  NOT NULL
);

BEGIN TRAN;

    UPDATE #precios
    SET precio_mes = 11.99
    WHERE plan_suscripcion = N'Premium';

    INSERT INTO @cambios (plan_suscripcion, precio_nuevo)
    VALUES (N'Premium', 11.99);

ROLLBACK;

SELECT plan_suscripcion, precio_mes FROM #precios ORDER BY plan_suscripcion;

SELECT plan_suscripcion, precio_nuevo FROM @cambios;
```

![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejercicio 10
```sql
DROP TABLE IF EXISTS #arbol_generos;

CREATE TABLE #arbol_generos (
    genero_id         int           NOT NULL PRIMARY KEY,
    genero_principal  nvarchar(50)  NOT NULL
);

WITH arbol AS (
    SELECT g.genero_id,
    g.nombre AS genero_principal
    FROM generos AS g
    JOIN generos AS raiz ON raiz.genero_id = g.genero_padre_id
    WHERE raiz.nombre = N'Música'

    UNION ALL

    SELECT g.genero_id,
    a.genero_principal
    FROM generos AS g
    JOIN arbol AS a ON g.genero_padre_id = a.genero_id
)
INSERT INTO #arbol_generos (genero_id, genero_principal)
SELECT genero_id,
genero_principal
FROM arbol;


SELECT t.genero_principal,
COUNT(*) AS canciones
FROM canciones AS c
JOIN #arbol_generos AS t ON t.genero_id = c.genero_id
GROUP BY t.genero_principal
ORDER BY canciones DESC, t.genero_principal;


SELECT t.genero_principal,
COUNT(*) AS reproducciones,
CAST(SUM(r.segundos_escuchados) / 60.0 AS decimal(10,1)) AS minutos
FROM reproducciones AS r
JOIN canciones AS c ON c.cancion_id = r.cancion_id
JOIN #arbol_generos AS t ON t.genero_id = c.genero_id
WHERE r.tipo_contenido = N'Canción'
  AND r.segundos_escuchados >= 30
GROUP BY t.genero_principal
ORDER BY reproducciones DESC, t.genero_principal;
```

![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
```sql
DROP TABLE IF EXISTS #novedades;

CREATE TABLE #novedades (
    cancion_id         int            NULL,
    titulo             nvarchar(150)  NULL,
    artista_id         int            NULL,
    genero_id          int            NULL,
    duracion_seg       int            NULL,
    fecha_lanzamiento  date           NULL
);

INSERT INTO #novedades (cancion_id, titulo, artista_id, genero_id, duracion_seg, fecha_lanzamiento)
SELECT DISTINCT cancion_id,
titulo,
artista_id,
genero_id,
duracion_seg,
fecha_lanzamiento
FROM dbo.stg_canciones_2509;


SELECT cancion_id,
COUNT(*) AS veces
FROM #novedades
GROUP BY cancion_id
HAVING COUNT(*) > 1;


DELETE FROM #novedades
WHERE cancion_id IN (SELECT cancion_id FROM canciones);


SELECT cancion_id,
titulo,
artista_id,
duracion_seg
FROM #novedades
ORDER BY cancion_id;
```

![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejercicio 12
```sql
DROP TABLE IF EXISTS #novedades_rechazadas;

CREATE TABLE #novedades_rechazadas (
    cancion_id  int            NULL,
    titulo      nvarchar(150)  NULL,
    motivo      nvarchar(30)   NOT NULL
);

INSERT INTO #novedades_rechazadas (cancion_id, titulo, motivo)
SELECT cancion_id,
titulo,
N'Artista inexistente'
FROM #novedades
WHERE artista_id NOT IN (SELECT artista_id FROM artistas);

DELETE FROM #novedades
WHERE artista_id NOT IN (SELECT artista_id FROM artistas);


INSERT INTO #novedades_rechazadas (cancion_id, titulo, motivo)
SELECT cancion_id,
titulo,
N'Duración no válida'
FROM #novedades
WHERE duracion_seg <= 0;

DELETE FROM #novedades
WHERE duracion_seg <= 0;


SELECT cancion_id,
titulo,
motivo
FROM #novedades_rechazadas
ORDER BY cancion_id;


BEGIN TRANSACTION;

INSERT INTO canciones (cancion_id, titulo, artista_id, genero_id, duracion_seg, fecha_lanzamiento)
SELECT cancion_id,
titulo,
artista_id,
genero_id,
duracion_seg,
fecha_lanzamiento
FROM #novedades;

SELECT COUNT(*) AS filas_canciones
FROM canciones;

ROLLBACK TRANSACTION;

SELECT COUNT(*) AS filas_canciones_tras_rollback
FROM canciones;
```

![Captura Ejercicio 12](imagenes/12.png)<br>

---