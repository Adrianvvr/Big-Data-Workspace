### Ejercicio 1
```sql
DROP TABLE IF EXISTS dbo.altas_artistas;

CREATE TABLE dbo.altas_artistas (
    artista_id  int            NOT NULL,
    nombre      nvarchar(100)  NOT NULL,
    fecha_alta  datetime2(0)   NOT NULL DEFAULT SYSDATETIME()
);
GO

CREATE OR ALTER TRIGGER dbo.trg_artistas_alta
ON dbo.artistas
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.altas_artistas (artista_id, nombre)
    SELECT artista_id,
    nombre
    FROM inserted;
END;
GO

INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id) VALUES
(10, N'Aurora Boreal',  'ES', 11),
(11, N'Trío Magnético', 'MX', 9);
GO

SELECT artista_id,
nombre
FROM dbo.altas_artistas
ORDER BY artista_id;

DELETE FROM dbo.artistas
WHERE artista_id IN (10, 11);
GO

SELECT artista_id,
nombre
FROM dbo.altas_artistas
ORDER BY artista_id;
GO

DROP TRIGGER IF EXISTS dbo.trg_artistas_alta;
```

![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejercicio 2
```sql
CREATE OR ALTER TRIGGER dbo.trg_canciones_aviso
ON dbo.canciones
AFTER UPDATE, DELETE
AS
BEGIN
    PRINT N'>> trg_canciones_aviso';
END;
GO

UPDATE dbo.canciones SET duracion_seg = duracion_seg WHERE artista_id = 2;
GO

UPDATE dbo.canciones SET titulo = N'Sin título' WHERE cancion_id = 500;
GO

INSERT INTO dbo.canciones (cancion_id, titulo, artista_id, genero_id, duracion_seg, fecha_lanzamiento)
VALUES (116, N'Prueba', 1, 2, 100, '2026-09-25');
GO

DELETE FROM dbo.canciones WHERE cancion_id = 103;
GO

DELETE FROM dbo.canciones WHERE cancion_id = 116;
GO

UPDATE dbo.artistas SET pais = pais WHERE artista_id = 2;
GO

DROP TRIGGER IF EXISTS dbo.trg_canciones_aviso;
```

![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
```sql
DROP TABLE IF EXISTS dbo.conteo_trigger;

CREATE TABLE dbo.conteo_trigger (
    filas_inserted  int NOT NULL,
    filas_deleted   int NOT NULL
);
GO

CREATE OR ALTER TRIGGER dbo.trg_usuarios_conteo
ON dbo.usuarios
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.conteo_trigger (filas_inserted, filas_deleted)
    SELECT (SELECT COUNT(*) FROM inserted),
    (SELECT COUNT(*) FROM deleted);
END;
GO

BEGIN TRAN;

    UPDATE dbo.usuarios SET pais = 'ES' WHERE pais = 'ES';

    SELECT filas_inserted, filas_deleted FROM dbo.conteo_trigger;

ROLLBACK;
GO

BEGIN TRAN;

    DELETE FROM dbo.usuarios WHERE usuario_id > 10;

    SELECT filas_inserted, filas_deleted FROM dbo.conteo_trigger;

ROLLBACK;
GO

BEGIN TRAN;

    INSERT INTO dbo.usuarios (usuario_id, nombre_usuario, email, pais, plan_suscripcion, fecha_alta) VALUES
    (11, N'teo.bass',  N'teo.bass@mail.com',  'ES', N'Free',    '2026-09-24'),
    (12, N'ines_wave', N'ines.wave@mail.com', 'CO', N'Premium', '2026-09-24');

    SELECT filas_inserted, filas_deleted FROM dbo.conteo_trigger;

ROLLBACK;
GO

BEGIN TRAN;

    UPDATE dbo.usuarios SET plan_suscripcion = N'Premium' WHERE plan_suscripcion = N'Free' AND pais = 'MX';

    SELECT filas_inserted, filas_deleted FROM dbo.conteo_trigger;

ROLLBACK;
GO

BEGIN TRAN;

    UPDATE dbo.usuarios SET email = email;

    SELECT filas_inserted, filas_deleted FROM dbo.conteo_trigger;

ROLLBACK;
GO

DROP TRIGGER IF EXISTS dbo.trg_usuarios_conteo;
DROP TABLE IF EXISTS dbo.conteo_trigger;
```

![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejercicio 4
```sql
DROP TABLE IF EXISTS dbo.historial_puestos;

CREATE TABLE dbo.historial_puestos (
    cambio_id        int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    empleado_id      int            NOT NULL,
    puesto_anterior  nvarchar(50)   NOT NULL,
    puesto_nuevo     nvarchar(50)   NOT NULL,
    fecha_cambio     datetime2(0)   NOT NULL DEFAULT SYSDATETIME()
);
GO

CREATE OR ALTER TRIGGER dbo.trg_empleados_historial_puestos
ON dbo.empleados
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF NOT UPDATE(puesto)
        RETURN;

    INSERT INTO dbo.historial_puestos (empleado_id, puesto_anterior, puesto_nuevo)
    SELECT i.empleado_id,
    d.puesto,
    i.puesto
    FROM inserted AS i
    JOIN deleted  AS d ON d.empleado_id = i.empleado_id
    WHERE i.puesto <> d.puesto;
END;
GO

UPDATE dbo.empleados SET puesto = N'Senior Data Engineer' WHERE puesto = N'Data Engineer';

UPDATE dbo.empleados SET jefe_id = 2 WHERE nombre = N'Carmen Lozano';

UPDATE dbo.empleados SET puesto = puesto;
GO

SELECT empleado_id,
puesto_anterior,
puesto_nuevo
FROM dbo.historial_puestos
ORDER BY empleado_id;
GO

DROP TRIGGER IF EXISTS dbo.trg_empleados_historial_puestos;

UPDATE dbo.empleados SET puesto = N'Data Engineer' WHERE empleado_id IN (5, 6);
UPDATE dbo.empleados SET jefe_id = 4 WHERE empleado_id = 7;
```

![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
```sql
DROP TABLE IF EXISTS dbo.contador_canciones;

SELECT c.cancion_id,
       (SELECT COUNT(*) FROM dbo.reproducciones AS r WHERE r.cancion_id = c.cancion_id) AS total
INTO dbo.contador_canciones
FROM dbo.canciones AS c;
GO

CREATE OR ALTER TRIGGER dbo.trg_reproducciones_contador
ON dbo.reproducciones
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;

    UPDATE dbo.contador_canciones
    SET total = total + 1
    WHERE cancion_id = (SELECT cancion_id FROM inserted);
END;
GO

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (44, 1, 103, '2026-09-23 08:00', 176, N'Móvil', N'Canción');
GO

SELECT cancion_id, total
FROM dbo.contador_canciones
WHERE cancion_id IN (103, 108)
ORDER BY cancion_id;
GO


INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido) VALUES
(45, 4, 103,  '2026-09-23 09:00', 176, N'Móvil',      N'Canción'),
(46, 6, 103,  '2026-09-23 09:30', 176, N'Smart TV',   N'Canción'),
(47, 3, 108,  '2026-09-23 10:00', 167, N'Escritorio', N'Canción'),
(48, 5, NULL, '2026-09-23 10:05', 30,  N'Móvil',      N'Anuncio');
GO

SELECT cancion_id, total
FROM dbo.contador_canciones
WHERE cancion_id IN (103, 108)
ORDER BY cancion_id;

SELECT COUNT(*) AS filas_reproducciones
FROM dbo.reproducciones;
GO


CREATE OR ALTER TRIGGER dbo.trg_reproducciones_contador
ON dbo.reproducciones
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;

    UPDATE c
    SET c.total = c.total + n.veces
    FROM dbo.contador_canciones AS c
    JOIN (
        SELECT cancion_id,
        COUNT(*) AS veces
        FROM inserted
        WHERE cancion_id IS NOT NULL
        GROUP BY cancion_id
    ) AS n ON n.cancion_id = c.cancion_id;
END;
GO

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido) VALUES
(45, 4, 103,  '2026-09-23 09:00', 176, N'Móvil',      N'Canción'),
(46, 6, 103,  '2026-09-23 09:30', 176, N'Smart TV',   N'Canción'),
(47, 3, 108,  '2026-09-23 10:00', 167, N'Escritorio', N'Canción'),
(48, 5, NULL, '2026-09-23 10:05', 30,  N'Móvil',      N'Anuncio');
GO

SELECT cancion_id, total
FROM dbo.contador_canciones
WHERE cancion_id IN (103, 108)
ORDER BY cancion_id;

SELECT COUNT(*) AS filas_reproducciones
FROM dbo.reproducciones;
GO


DELETE FROM dbo.reproducciones
WHERE reproduccion_id > 43;
GO

SELECT (SELECT total FROM dbo.contador_canciones WHERE cancion_id = 103) AS contador,
(SELECT COUNT(*) FROM dbo.reproducciones WHERE cancion_id = 103) AS reales,
(SELECT COUNT(*) FROM dbo.reproducciones) AS filas_reproducciones;
GO

DROP TRIGGER IF EXISTS dbo.trg_reproducciones_contador;
DROP TABLE IF EXISTS dbo.contador_canciones;
```

![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
```sql
DROP TABLE IF EXISTS dbo.aud_artistas;

CREATE TABLE dbo.aud_artistas (
    auditoria_id  int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    operacion     char(1)        NOT NULL CHECK (operacion IN ('I', 'U', 'D')),
    artista_id    int            NOT NULL,
    nombre        nvarchar(100)  NOT NULL,
    fecha         datetime2(0)   NOT NULL DEFAULT SYSDATETIME(),
    usuario_bd    nvarchar(128)  NOT NULL DEFAULT USER_NAME()
);
GO

CREATE OR ALTER TRIGGER dbo.trg_artistas_auditoria
ON dbo.artistas
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)
    SELECT 'I',
    i.artista_id,
    i.nombre
    FROM inserted AS i
    WHERE NOT EXISTS (SELECT 1 FROM deleted);

    INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)
    SELECT 'D',
    d.artista_id,
    d.nombre
    FROM deleted AS d
    WHERE NOT EXISTS (SELECT 1 FROM inserted);

    INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)
    SELECT 'U',
    i.artista_id,
    i.nombre
    FROM inserted AS i
    JOIN deleted  AS d ON d.artista_id = i.artista_id;
END;
GO

INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id) VALUES
(10, N'Aurora Boreal',  'ES', 11),
(11, N'Trío Magnético', 'MX', 9);
GO

UPDATE dbo.artistas SET nombre = N'Aurora Boreal & Cía' WHERE artista_id = 10;
GO

UPDATE dbo.artistas SET pais = 'PT' WHERE artista_id = 999;
GO

DELETE FROM dbo.artistas WHERE artista_id IN (10, 11);
GO

SELECT operacion,
artista_id,
nombre
FROM dbo.aud_artistas
ORDER BY operacion, artista_id;
GO

DROP TRIGGER IF EXISTS dbo.trg_artistas_auditoria;
```

![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejercicio 7
```sql
CREATE OR ALTER TRIGGER dbo.trg_reproducciones_fecha_alta
ON dbo.reproducciones
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (SELECT 1
               FROM inserted AS i
               JOIN dbo.usuarios AS u ON u.usuario_id = i.usuario_id
               WHERE i.fecha_hora < u.fecha_alta)
        THROW 50130, N'Hay reproducciones anteriores a la fecha de alta de su usuario.', 1;
END;
GO

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (44, 9, 103, '2026-09-20 10:00', 176, N'Web', N'Canción');
GO

SELECT COUNT(*) AS reproducciones FROM dbo.reproducciones;
GO


INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido) VALUES
(44, 6,  101, '2026-09-23 09:00', 185, N'Smart TV', N'Canción'),
(45, 10, 113, '2026-09-20 23:50', 158, N'Móvil',    N'Canción'),
(46, 2,  107, '2026-09-23 10:00', 198, N'Web',      N'Canción');
GO

SELECT COUNT(*) AS reproducciones FROM dbo.reproducciones;
GO


INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido) VALUES
(44, 6,  101, '2026-09-23 09:00', 185, N'Smart TV', N'Canción'),
(46, 2,  107, '2026-09-23 10:00', 198, N'Web',      N'Canción');
GO

SELECT COUNT(*) AS reproducciones FROM dbo.reproducciones;
```

![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
a)	Restricción: CHECK (segundos_escuchados >= 0)	Solo mira la propia fila
b)	Restricción: UNIQUE sobre email	Es una unicidad
c)	Restricción: FOREIGN KEY hacia artistas	Ya existe (FK_canciones_artistas)
d)	Trigger AFTER	Compara con otra tabla (usuarios)
e)	Restricción: CHECK (plan_suscripcion IN (...))	Una lista de valores
f)	Trigger AFTER	Necesita el valor anterior, la fecha y el autor
g)	Trigger AFTER	Compara el valor nuevo con el antiguo
h)	Restricción: NOT NULL	Ya está en la definición de titulo

---

### Ejercicio 9
```sql
BEGIN TRAN;

    INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id)
    VALUES (10, N'Aurora Boreal', 'ES', 11);

    INSERT INTO dbo.reproducciones
        (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
    VALUES (47, 9, 103, '2026-09-20 10:00', 176, N'Web', N'Canción');

    INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id)
    VALUES (11, N'Trío Magnético', 'MX', 9);

COMMIT;
GO

SELECT @@TRANCOUNT AS transacciones_abiertas,
(SELECT COUNT(*) FROM dbo.artistas) AS artistas;
GO


INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id)
VALUES (10, N'Aurora Boreal', 'ES', 11);

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (47, 9, 103, '2026-09-20 10:00', 176, N'Web', N'Canción');

INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id)
VALUES (11, N'Trío Magnético', 'MX', 9);
GO

SELECT COUNT(*) AS artistas FROM dbo.artistas;
GO

DELETE FROM dbo.artistas
WHERE artista_id > 9;
GO


BEGIN TRY
    INSERT INTO dbo.reproducciones
        (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
    VALUES (47, 9, 103, '2026-09-20 10:00', 176, N'Web', N'Canción');
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK;

    SELECT ERROR_NUMBER()    AS numero,
    ERROR_PROCEDURE() AS origen,
    ERROR_MESSAGE()   AS mensaje;
END CATCH;
```

![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejercicio 10
```sql
DROP TABLE IF EXISTS dbo.altas_web;
DROP TABLE IF EXISTS dbo.altas_web_rechazadas;

CREATE TABLE dbo.altas_web (
    email             nvarchar(150)  NOT NULL PRIMARY KEY,
    pais              char(2)        NOT NULL,
    plan_suscripcion  nvarchar(20)   NOT NULL
        CHECK (plan_suscripcion IN (N'Free', N'Premium', N'Familiar')),
    fecha_registro    datetime2(0)   NOT NULL DEFAULT SYSDATETIME()
);

CREATE TABLE dbo.altas_web_rechazadas (
    email             nvarchar(150)  NULL,
    pais              char(2)        NULL,
    plan_suscripcion  nvarchar(20)   NULL,
    motivo            nvarchar(60)   NOT NULL,
    fecha             datetime2(0)   NOT NULL DEFAULT SYSDATETIME()
);
GO

INSERT INTO dbo.altas_web (email, pais, plan_suscripcion) VALUES
(N'teo.bass@mail.com',  'ES', N'Free'),
(N'ines.wave@mail.com', 'CO', N'Family'),
(N'rober.mx@mail.com',  'MX', N'Premiun');
GO

SELECT COUNT(*) AS filas FROM dbo.altas_web;
GO


CREATE OR ALTER TRIGGER dbo.trg_altas_web_entrada
ON dbo.altas_web
INSTEAD OF INSERT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT email,
    pais,
    CASE plan_suscripcion
        WHEN N'Family' THEN N'Familiar'
        WHEN N'Gratis' THEN N'Free'
        ELSE plan_suscripcion
    END AS plan_suscripcion
    INTO #lote
    FROM inserted;

    INSERT INTO dbo.altas_web_rechazadas (email, pais, plan_suscripcion, motivo)
    SELECT email,
    pais,
    plan_suscripcion,
    N'Plan no reconocido'
    FROM #lote
    WHERE plan_suscripcion NOT IN (N'Free', N'Premium', N'Familiar');

    INSERT INTO dbo.altas_web_rechazadas (email, pais, plan_suscripcion, motivo)
    SELECT l.email,
    l.pais,
    l.plan_suscripcion,
    N'Email ya registrado'
    FROM #lote AS l
    WHERE l.plan_suscripcion IN (N'Free', N'Premium', N'Familiar')
      AND EXISTS (SELECT 1 FROM dbo.altas_web AS a WHERE a.email = l.email);

    INSERT INTO dbo.altas_web (email, pais, plan_suscripcion)
    SELECT l.email,
    l.pais,
    l.plan_suscripcion
    FROM #lote AS l
    WHERE l.plan_suscripcion IN (N'Free', N'Premium', N'Familiar')
      AND NOT EXISTS (SELECT 1 FROM dbo.altas_web AS a WHERE a.email = l.email);
END;
GO


INSERT INTO dbo.altas_web (email, pais, plan_suscripcion) VALUES
(N'teo.bass@mail.com',  'ES', N'Free'),
(N'ines.wave@mail.com', 'CO', N'Family'),
(N'rober.mx@mail.com',  'MX', N'Premiun');
GO

INSERT INTO dbo.altas_web (email, pais, plan_suscripcion) VALUES
(N'teo.bass@mail.com', 'ES', N'Premium'),
(N'lola.pop@mail.com', 'ES', N'Gratis');
GO

SELECT email,
pais,
plan_suscripcion
FROM dbo.altas_web
ORDER BY email;

SELECT email,
pais,
plan_suscripcion,
motivo
FROM dbo.altas_web_rechazadas
ORDER BY email;
```

![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
```sql
DROP TABLE IF EXISTS dbo.log_vistas;

CREATE TABLE dbo.log_vistas (
    cambio_id   int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    fecha       datetime2(0)   NOT NULL DEFAULT SYSDATETIME(),
    usuario_bd  nvarchar(128)  NOT NULL DEFAULT USER_NAME(),
    evento      nvarchar(100)  NOT NULL,
    vista       nvarchar(128)  NULL
);
GO

CREATE OR ALTER TRIGGER trg_ddl_vistas
ON DATABASE
AFTER CREATE_VIEW, ALTER_VIEW, DROP_VIEW
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @datos xml = EVENTDATA();

    INSERT INTO dbo.log_vistas (evento, vista)
    VALUES (@datos.value('(/EVENT_INSTANCE/EventType)[1]', 'nvarchar(100)'),
            @datos.value('(/EVENT_INSTANCE/ObjectName)[1]', 'nvarchar(128)'));
END;
GO

CREATE VIEW dbo.v_prueba_ddl
AS
SELECT usuario_id, nombre_usuario FROM dbo.usuarios;
GO

CREATE OR ALTER VIEW dbo.v_prueba_ddl
AS
SELECT usuario_id, nombre_usuario, pais FROM dbo.usuarios;
GO

DROP VIEW dbo.v_prueba_ddl;
GO

SELECT cambio_id,
usuario_bd,
evento,
vista
FROM dbo.log_vistas
ORDER BY cambio_id;
GO

DROP TRIGGER IF EXISTS trg_ddl_vistas ON DATABASE;
```

![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejercicio 12
```sql
SELECT name,
OBJECT_NAME(parent_id) AS sobre,
is_disabled
FROM sys.triggers
WHERE parent_id = OBJECT_ID(N'dbo.reproducciones');
GO

DISABLE TRIGGER dbo.trg_reproducciones_fecha_alta ON dbo.reproducciones;
GO

SELECT name,
OBJECT_NAME(parent_id) AS sobre,
is_disabled
FROM sys.triggers
WHERE name = N'trg_reproducciones_fecha_alta';
GO

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido) VALUES
(51, 6,  102, '2026-08-15 21:00', 201, N'Smart TV', N'Canción'),
(52, 10, 103, '2026-09-10 18:00', 176, N'Móvil',    N'Canción');
GO

ENABLE TRIGGER dbo.trg_reproducciones_fecha_alta ON dbo.reproducciones;
GO

SELECT name,
OBJECT_NAME(parent_id) AS sobre,
is_disabled
FROM sys.triggers
WHERE name = N'trg_reproducciones_fecha_alta';
GO

SELECT r.reproduccion_id,
u.nombre_usuario,
r.fecha_hora,
u.fecha_alta
FROM dbo.reproducciones AS r
JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
WHERE r.fecha_hora < u.fecha_alta
ORDER BY r.reproduccion_id;
GO

DELETE FROM dbo.reproducciones
WHERE reproduccion_id > 43;
GO

DROP TRIGGER IF EXISTS dbo.trg_reproducciones_fecha_alta;
```

![Captura Ejercicio 12](imagenes/12.png)<br>

---