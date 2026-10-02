### Ejemplo 1
**Subconsulta**   
El sello de Luna Roja quiere saber qué canciones del catálogo duran más que la canción más larga de Luna Roja. Resuélvelo con una subconsulta escalar que obtenga esa duración máxima a partir del nombre del artista. Ordena de mayor a menor duración.
```sql
SELECT 
c.titulo,
duracion_seg
FROM canciones c
WHERE c.duracion_seg > (
	SELECT MAX(duracion_seg)
	FROM canciones c
	INNER JOIN artistas a ON c.artista_id = a.artista_id
	WHERE a.nombre = N'Luna Roja'
)
ORDER BY duracion_seg DESC;
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejemplo 2
**Subconsulta**   
El equipo de producto está diseñando una nueva interfaz para televisores. Obtén, con una subconsulta de lista (`IN`), los títulos de las canciones que se han reproducido alguna vez desde un dispositivo `Smart TV`. Ordena alfabéticamente.
```sql
SELECT c.titulo
FROM canciones c
WHERE c.cancion_id IN (
	SELECT cancion_id
	FROM reproducciones
	WHERE tipo_contenido = N'Canción'
	AND segundos_escuchados >= 30
	AND dispositivo = N'Smart TV'
)
ORDER BY c.titulo DESC;
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejemplo 3
**Subconsulta** 
El equipo de catálogo necesita detectar artistas fichados que todavía no tienen ninguna canción publicada. Resuélvelo con `NOT EXISTS`.  
```sql
SELECT nombre
FROM artistas a
WHERE NOT EXISTS (
	SELECT 1
	FROM canciones c
	WHERE c.artista_id = a.artista_id
)
ORDER BY a.nombre;
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejemplo 4
**Subconsulta** 
El equipo comercial quiere ofrecer un descuento en Premium a los usuarios que han escuchado al menos un anuncio. Obtén su nombre de usuario y su plan con `EXISTS`. Ordena por nombre de usuario.
```sql
SELECT u.nombre_usuario, u.plan_suscripcion
FROM usuarios u
WHERE EXISTS(
	SELECT 1
	FROM reproducciones r
	WHERE r.usuario_id = u.usuario_id
	AND tipo_contenido = N'Anuncio'
)
ORDER BY u.nombre_usuario
```
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejemplo 5
**Subconsulta y CTE**  
Obtén los usuarios con 4 o más reproducciones válidas, mostrando cuántas tienen. Resuélvelo dos veces: primero con una tabla derivada en `FROM` y después reescríbelo con una CTE. Ordena por número de reproducciones descendente y, en caso de empate, por nombre de usuario.
Subconsulta 
```sql
SELECT u.nombre_usuario, t.reproducciones
FROM (
	SELECT 
	r.usuario_id,
	COUNT(*) AS reproducciones
	FROM reproducciones r
	WHERE r.tipo_contenido = N'Canción'
      AND r.segundos_escuchados >= 30
	GROUP BY r.usuario_id
	HAVING COUNT(*) >= 4
) AS t
JOIN dbo.usuarios u ON u.usuario_id = t.usuario_id
ORDER BY reproducciones DESC, nombre_usuario
```
CTE
```sql
WITH filtrar AS(
	SELECT 
	r.usuario_id,
	COUNT(*) AS reproducciones
	FROM reproducciones r
	WHERE r.tipo_contenido = N'Canción'
      AND r.segundos_escuchados >= 30
	GROUP BY r.usuario_id
	HAVING COUNT(*) >= 4
)
SELECT u.nombre_usuario, filtrar.reproducciones
FROM filtrar
JOIN dbo.usuarios u ON u.usuario_id = filtrar.usuario_id
ORDER BY reproducciones DESC, nombre_usuario
```
![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejemplo 6
**Subconsulta**
Para las canciones de Nébula y DJ Coral, muestra el título y el número total de reproducciones (válidas o no) de cada una, incluidas las que no tienen ninguna. Usa una subconsulta correlacionada en el `SELECT` para el conteo y una subconsulta de lista para filtrar los artistas por nombre. Ordena por número de reproducciones descendente y por título.   
```sql
SELECT c.titulo,
(SELECT COUNT(*) FROM reproducciones r WHERE r.cancion_id = c.cancion_id) AS reproducciones
FROM canciones c
WHERE c.artista_id IN (
	SELECT a.artista_id
	FROM artistas a
	WHERE a.nombre IN (N'Nébula', N'DJ Coral')
)
ORDER BY reproducciones DESC, c.titulo
```
![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejemplo 7
**Subconsulta**   
Un compañero ha escrito esta consulta para encontrar las canciones que ningún usuario Free ha escuchado nunca, pero devuelve 0 filas:
```sql
SELECT titulo
FROM dbo.canciones c
WHERE NOT EXISTS (
    SELECT r.cancion_id
    FROM dbo.reproducciones AS r
    JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
    WHERE u.plan_suscripcion = N'Free'
    AND r.cancion_id = c.cancion_id
);
```
![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejemplo 8
**Subconsulta** 
La tabla `stg_usuarios` contiene el último lote de altas. Algunos usuarios ya existen en `usuarios`. Primero, escribe la consulta que identifica los usuarios del staging que aún no están cargados. Después, conviértela en un `INSERT ... SELECT` idempotente y comprueba que una segunda ejecución no inserta nada.  
```sql
INSERT INTO dbo.usuarios (usuario_id, nombre_usuario, email, pais, plan_suscripcion, fecha_alta)
(SELECT usuario_id, nombre_usuario, email, pais, plan_suscripcion, fecha_alta
FROM stg_usuarios
WHERE usuario_id NOT IN (
	SELECT usuario_id
	FROM usuarios
))
```
![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejemplo 9
El equipo de finanzas quiere saber cuánta música válida se consume según el país del usuario y su plan. Escribe un pipeline de tres CTE encadenadas (limpiar → enriquecer → agregar) que devuelva el país, el plan, el número de reproducciones válidas y los minutos escuchados con un decimal. Ordena por minutos de mayor a menor.
**Subconsulta**   
```sql

```
![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejemplo 10
**Subconsulta** 
Recursos Humanos necesita el organigrama completo de Sonora. Con una CTE recursiva sobre `empleados`, muestra el nombre, el puesto, el nivel (el CEO es nivel 0) y la ruta desde el CEO con el formato `Irene Salas > Tomás Vidal > ....` Ordena por la ruta.  
```sql

```
![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejemplo 11
**Subconsulta**  
El equipo editorial prepara una playlist “Todo Urbano”. Obtén todas las canciones del género `Urbano` y de cualquiera de sus subgéneros, a cualquier profundidad, con su género concreto y su artista. La CTE recursiva debe partir del nombre del género, no de su id. Ordena por género y título. 
```sql

```
![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejemplo 12
**Subconsulta**
El CTO, Tomás Vidal, quiere saber quién forma parte de su área, directa o indirectamente. Con una CTE recursiva que parta de Tomás Vidal, muestra el nombre, el puesto y el nivel relativo (sus subordinados directos son nivel 1). No incluyas al propio CTO. Ordena por nivel y nombre.   
```sql

```
![Captura Ejercicio 12](imagenes/12.png)<br>

---