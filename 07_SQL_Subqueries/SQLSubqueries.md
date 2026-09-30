### Ejemplo 1
Subconsulta escalar en WHERE.
Pregunta de negocio: ¿Qué canciones del catálogo duran más que la media?
```sql
SELECT titulo, duracion_seg
FROM dbo.canciones
WHERE duracion_seg > (SELECT AVG(duracion_seg) FROM dbo.canciones)
ORDER BY duracion_seg DESC;
```
![Captura Ejercicio 1](imagenes/01.png)<br>
**Observaciones:** -

---

### Ejemplo 2
Subconsulta escalar en SELECT
Pregunta de negocio: para las canciones de Luna Roja (artista 1), ¿Cuánto se desvía su duración de la media del catálogo?
```sql
SELECT titulo,
       duracion_seg,
       (SELECT AVG(duracion_seg) FROM dbo.canciones) AS media_catalogo,
       duracion_seg - (SELECT AVG(duracion_seg) FROM dbo.canciones) AS diferencia
FROM dbo.canciones
WHERE artista_id = 1;
```
![Captura Ejercicio 2](imagenes/02.png)<br>
**Observaciones:**

---

### Ejemplo 3
Subconsulta de lista con IN (y subconsultas anidadas)
Pregunta de negocio: Marketing quiere enviar una notificación a los usuarios que han escuchado alguna canción de Nébula.
```sql
SELECT nombre_usuario, plan_suscripcion
FROM dbo.usuarios
WHERE usuario_id IN (
    SELECT usuario_id
    FROM dbo.reproducciones
    WHERE cancion_id IN (
        SELECT cancion_id
        FROM dbo.canciones
        WHERE artista_id = (SELECT artista_id FROM dbo.artistas WHERE nombre = N'Nébula')
    )
)
ORDER BY nombre_usuario;
```
![Captura Ejercicio 3](imagenes/03.png)<br>
**Observaciones:**

---

### Ejemplo 4
 Tabla derivada en FROM
 Pregunta de negocio: ¿qué usuarios han reproducido 5 o más canciones?
```sql
SELECT u.nombre_usuario, u.plan_suscripcion, t.num_reproducciones
FROM (
    SELECT usuario_id, COUNT(*) AS num_reproducciones
    FROM dbo.reproducciones
    WHERE tipo_contenido = N'Canción'
    GROUP BY usuario_id
) AS t
JOIN dbo.usuarios AS u ON u.usuario_id = t.usuario_id
WHERE t.num_reproducciones >= 5
ORDER BY t.num_reproducciones DESC, u.nombre_usuario;
```
![Captura Ejercicio 4](imagenes/04png)<br>
**Observaciones:**

---

### Ejemplo 5
Subconsulta correlacionada
Pregunta de negocio: Para cada usuario, ¿cuál fue su última reproducción?
```sql
SELECT u.nombre_usuario, r.fecha_hora, c.titulo
FROM dbo.reproducciones AS r
JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
LEFT JOIN dbo.canciones AS c ON c.cancion_id = r.cancion_id
WHERE r.fecha_hora = (
    SELECT MAX(r2.fecha_hora)
    FROM dbo.reproducciones AS r2
    WHERE r2.usuario_id = r.usuario_id
)
ORDER BY r.fecha_hora;
```
![Captura Ejercicio 5](imagenes/05.png)<br>
**Observaciones:**

---
### Ejemplo 6
EXISTS
Pregunta de negocio: ¿qué artistas han publicado al menos una canción en 2026?
```sql
SELECT a.nombre, a.pais
FROM dbo.artistas AS a
WHERE EXISTS (
    SELECT 1
    FROM dbo.canciones AS c
    WHERE c.artista_id = a.artista_id
      AND c.fecha_lanzamiento >= '2026-01-01'
)
ORDER BY a.nombre;
```
![Captura Ejercicio 6](imagenes/06.png)<br>
**Observaciones:**

---
### Ejemplo 7
La trampa de NOT IN con valores NULL
Pregunta de negocio: ¿Qué canciones del catálogo no se han reproducido nunca?
```sql
SELECT c.cancion_id, c.titulo
FROM dbo.canciones AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM dbo.reproducciones AS r
    WHERE r.cancion_id = c.cancion_id
);
```
![Captura Ejercicio 7](imagenes/07png)<br>
**Observaciones:**

---
### Ejemplo 8
NOT EXISTS como anti-join para la carga incremental
Contexto de ingeniería de datos: el lote del 21/09 está en stg_reproducciones. La app reenvía a veces filas que ya se cargaron (las 32 y 33). Hay que cargar solo las nuevas y que la carga pueda repetirse sin duplicar.
```sql
SELECT s.reproduccion_id, s.usuario_id, s.cancion_id, s.fecha_hora
FROM dbo.stg_reproducciones AS s
WHERE NOT EXISTS (
    SELECT 1
    FROM dbo.reproducciones AS r
    WHERE r.reproduccion_id = s.reproduccion_id
)
ORDER BY s.reproduccion_id;
```
![Captura Ejercicio 8](imagenes/08.png)<br>
**Observaciones:**

---