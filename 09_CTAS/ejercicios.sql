--EJERCICIO 1

DROP TABLE IF EXISTS artistas_copia;

SELECT *
INTO artistas_copia
FROM artistas;

SELECT COUNT(*) AS filas_totales
FROM artistas;

--EJERCICIO 2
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

--EJERCICIO 3
DROP TABLE IF EXISTS stg_usuarios_2309;

SELECT *
INTO stg_usuarios_2309
FROM usuarios
WHERE 1 = 0;

SELECT COUNT(*) AS filas
FROM dbo.stg_usuarios_2309;

--EJERCICIO 4
