### Ejemplo 9. CTE simple
Pregunta de negocio: ¿Cuáles son las 3 canciones con más reproducciones válidas?

CTE:
```sql
WITH validas AS (
    SELECT cancion_id
    FROM dbo.reproducciones
    WHERE tipo_contenido = N'Canción'
      AND segundos_escuchados >= 30
)
SELECT TOP (3) c.titulo, COUNT(*) AS reproducciones_validas
FROM validas AS v
JOIN dbo.canciones AS c ON c.cancion_id = v.cancion_id
GROUP BY c.titulo
ORDER BY reproducciones_validas DESC, c.titulo;
```

Subquerie en FROM:
```sql
SELECT TOP (3) 
c.titulo,
COUNT(*) AS reproducciones_validas
FROM (
	SELECT cancion_id
	FROM reproducciones
	WHERE tipo_contenido = N'Canción'
	AND segundos_escuchados >= 30
) AS v
INNER JOIN canciones c
ON v.cancion_id = c.cancion_id
GROUP BY c.titulo
ORDER BY reproducciones_validas DESC, c.titulo
```
![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejemplo 10. CTE encadenadas como pipeline
Pregunta de negocio: ¿Cuántos minutos válidos se han escuchado por género?

CTE:
```sql
WITH limpias AS (          -- 1. Limpiar: solo reproducciones válidas
    SELECT cancion_id, segundos_escuchados
    FROM dbo.reproducciones
    WHERE tipo_contenido = N'Canción'
      AND segundos_escuchados >= 30
),
enriquecidas AS (          -- 2. Enriquecer: añadir el género
    SELECT l.segundos_escuchados, g.nombre AS genero
    FROM limpias AS l
    JOIN dbo.canciones AS c ON c.cancion_id = l.cancion_id
    JOIN dbo.generos   AS g ON g.genero_id  = c.genero_id
),
agregadas AS (             -- 3. Agregar: totales por género
    SELECT genero,
           COUNT(*) AS reproducciones,
           CAST(SUM(segundos_escuchados) / 60.0 AS decimal(6,1)) AS minutos
    FROM enriquecidas
    GROUP BY genero
)
SELECT genero, reproducciones, minutos
FROM agregadas
ORDER BY minutos DESC, genero;
```

Subquerie:
```sql
SELECT genero, minutos
FROM (
	SELECT
	genero,
	CAST(SUM(segundos_escuchados)/60.0 AS DECIMAL(10,1)) AS minutos
	FROM(
		SELECT 
		g.nombre AS genero,
		limpia.segundos_escuchados AS segundos_escuchados
		FROM(
			SELECT cancion_id, segundos_escuchados
			FROM reproducciones
			WHERE tipo_contenido = N'Canción'
			AND segundos_escuchados >= 30
		) AS limpia
		INNER JOIN canciones c ON limpia.cancion_id = c.cancion_id
		INNER JOIN generos g ON c.genero_id = g.genero_id
		) AS unida
	GROUP BY genero
	) AS agregados
	ORDER BY minutos DESC, genero;
```
![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejemplo 11. CTE recursiva: árbol de géneros
Pregunta de negocio: mostrar el árbol completo de géneros con su nivel de profundidad y su ruta.

CTE:
```sql
WITH arbol AS (
    SELECT genero_id, nombre, genero_padre_id,
           0 AS nivel,
           CAST(nombre AS nvarchar(200)) AS ruta
    FROM dbo.generos
    WHERE genero_padre_id IS NULL

    UNION ALL

    SELECT g.genero_id, g.nombre, g.genero_padre_id,
           a.nivel + 1,
           CAST(a.ruta + N' > ' + g.nombre AS nvarchar(200))
    FROM dbo.generos AS g
    JOIN arbol AS a ON g.genero_padre_id = a.genero_id
)
SELECT genero_id, nombre, nivel, ruta
FROM arbol
ORDER BY ruta;
```

Subquerie:
```sql
-- No se puede hacer con subconsultas
```
![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejemplo 12. CTE recursiva combinada con agregación
Pregunta de negocio: ¿cuántas reproducciones válidas tiene cada género principal, contando todos sus subgéneros? Por ejemplo, Urbano debe sumar Reguetón, Trap, Hip Hop y también Dembow, que cuelga de Reguetón.

CTE:
```sql
WITH arbol AS (
    SELECT genero_id, genero_id AS raiz_id
    FROM dbo.generos
    WHERE genero_padre_id = (SELECT genero_id FROM dbo.generos WHERE genero_padre_id IS NULL)

    UNION ALL

    SELECT g.genero_id, a.raiz_id
    FROM dbo.generos AS g
    JOIN arbol AS a ON g.genero_padre_id = a.genero_id
)
SELECT gr.nombre AS genero_principal,
       COUNT(r.reproduccion_id) AS reproducciones_validas
FROM arbol AS a
JOIN dbo.generos AS gr ON gr.genero_id = a.raiz_id
LEFT JOIN dbo.canciones AS c ON c.genero_id = a.genero_id
LEFT JOIN dbo.reproducciones AS r
       ON r.cancion_id = c.cancion_id
      AND r.tipo_contenido = N'Canción'
      AND r.segundos_escuchados >= 30
GROUP BY gr.nombre
ORDER BY reproducciones_validas DESC;
```

Subquerie:
```sql
-- No se puede hacer con subconsultas
```
![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejemplo 13. CTE recursiva para generar fechas y MAXRECURSION
Pregunta de negocio: reproducciones de canciones por día entre el 14/09 y el 22/09, incluidos los días sin actividad.

CTE:
```sql
WITH dias AS (
    SELECT CAST('2026-09-14' AS date) AS dia
    UNION ALL
    SELECT DATEADD(DAY, 1, dia)
    FROM dias
    WHERE dia < '2026-09-22'
)
SELECT d.dia, COUNT(r.reproduccion_id) AS reproducciones
FROM dias AS d
LEFT JOIN dbo.reproducciones AS r
       ON CAST(r.fecha_hora AS date) = d.dia
      AND r.tipo_contenido = N'Canción'
GROUP BY d.dia
ORDER BY d.dia
OPTION (MAXRECURSION 400);
```

Subquerie:
```sql
-- No se puede hacer con subconsultas
```
![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejemplo 14. CTE frente a subconsulta: reutilizar un resultado
Pregunta de negocio: ¿Qué usuarios han escuchado más segundos de música que la media de los usuarios?

CTE:
```sql
WITH dias AS (
    SELECT CAST('2026-09-14' AS date) AS dia
    UNION ALL
    SELECT DATEADD(DAY, 1, dia)
    FROM dias
    WHERE dia < '2026-09-22'
)
SELECT d.dia, COUNT(r.reproduccion_id) AS reproducciones
FROM dias AS d
LEFT JOIN dbo.reproducciones AS r
       ON CAST(r.fecha_hora AS date) = d.dia
      AND r.tipo_contenido = N'Canción'
GROUP BY d.dia
ORDER BY d.dia
OPTION (MAXRECURSION 400);
```

Subquerie:
```sql
SELECT u.nombre_usuario, t.segundos
FROM (SELECT usuario_id, SUM(segundos_escuchados) AS segundos
      FROM dbo.reproducciones
      WHERE tipo_contenido = N'Canción'
      GROUP BY usuario_id) AS t
JOIN dbo.usuarios AS u ON u.usuario_id = t.usuario_id
WHERE t.segundos > (SELECT AVG(t2.segundos)
                    FROM (SELECT usuario_id, SUM(segundos_escuchados) AS segundos
                          FROM dbo.reproducciones
                          WHERE tipo_contenido = N'Canción'
                          GROUP BY usuario_id) AS t2)
ORDER BY t.segundos DESC;
```
![Captura Ejercicio 6](imagenes/06.png)<br>

---