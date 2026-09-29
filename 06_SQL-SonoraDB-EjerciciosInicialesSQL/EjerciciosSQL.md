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

```
![Captura Ejercicio 21](imagenes/21.png)

---

### Ejercicio 22
```sql

```
![Captura Ejercicio 22](imagenes/22.png)

---

### Ejercicio 23
```sql

```
![Captura Ejercicio 23](imagenes/23.png)

---

### Ejercicio 24
```sql

```
![Captura Ejercicio 24](imagenes/24.png)

---

### Ejercicio 25
```sql

```
![Captura Ejercicio 25](imagenes/25.png)

---

### Ejercicio 26
```sql

```
![Captura Ejercicio 26](imagenes/26.png)

---

### Ejercicio 27
```sql

```
![Captura Ejercicio 27](imagenes/27.png)

---

### Ejercicio 28
```sql

```
![Captura Ejercicio 28](imagenes/28.png)

---

# 6. DDL: crear y modificar tablas

### Ejercicio 29
```sql

```
![Captura Ejercicio 29](imagenes/29.png)

---

### Ejercicio 30
```sql

```
![Captura Ejercicio 30](imagenes/30.png)

---

### Ejercicio 31
```sql

```
![Captura Ejercicio 31](imagenes/31.png)

---

# 7. DML: insertar, actualizar y borrar

### Ejercicio 32
```sql

```
![Captura Ejercicio 32](imagenes/32.png)

---

### Ejercicio 33
```sql

```
![Captura Ejercicio 33](imagenes/33.png)

---

### Ejercicio 34
```sql

```
![Captura Ejercicio 34](imagenes/34.png)

---

### Ejercicio 35
```sql

```
![Captura Ejercicio 35](imagenes/35.png)

---

### Ejercicio 36
```sql

```
![Captura Ejercicio 36](imagenes/36.png)

---

### Ejercicio 37
```sql

```
![Captura Ejercicio 37](imagenes/37.png)

---

### Ejercicio 38
```sql

```
![Captura Ejercicio 38](imagenes/38.png)

---

### Ejercicio 39
```sql

```
![Captura Ejercicio 39](imagenes/39.png)