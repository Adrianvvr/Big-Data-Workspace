### Ejercicio 1
```sql
CREATE OR ALTER PROCEDURE dbo.usp_usuarios_por_plan
AS
BEGIN
    SET NOCOUNT ON;

    SELECT plan_suscripcion,
    COUNT(*) AS usuarios
    FROM dbo.usuarios
    GROUP BY plan_suscripcion
    ORDER BY usuarios DESC, plan_suscripcion;
END;
GO

EXEC dbo.usp_usuarios_por_plan;
```

![Captura Ejercicio 1](imagenes/01.png)<br>

---

### Ejercicio 2
```sql
CREATE OR ALTER PROCEDURE dbo.usp_canciones_de_artista
    @artista  nvarchar(100)
AS
BEGIN
    SET NOCOUNT ON;

    SELECT c.titulo,
    c.duracion_seg,
    c.fecha_lanzamiento
    FROM dbo.canciones AS c
    JOIN dbo.artistas AS a ON a.artista_id = c.artista_id
    WHERE a.nombre = @artista
    ORDER BY c.fecha_lanzamiento;
END;
GO

EXEC dbo.usp_canciones_de_artista @artista = N'MC Brisa';

EXEC dbo.usp_canciones_de_artista @artista = N'Los Planetas';
```

![Captura Ejercicio 2](imagenes/02.png)<br>

---

### Ejercicio 3
```sql
EXEC dbo.usp_top_canciones '2026-09-16';
GO

EXEC dbo.usp_top_canciones @plan = N'Familiar', @hasta = '2026-09-23', @desde = '2026-09-16';
GO

EXEC dbo.usp_top_canciones '2026-09-16', '2026-09-23', N'Free';
GO

EXEC dbo.usp_top_canciones @desde = '2026-09-16', '2026-09-23';
GO

EXEC dbo.usp_top_canciones '2026-09-23', '2026-09-16';
GO
```

![Captura Ejercicio 3](imagenes/03.png)<br>

---

### Ejercicio 4
```sql
CREATE OR ALTER PROCEDURE dbo.usp_altas_desde
    @desde  date,
    @pais   char(2) = NULL
AS
BEGIN
    SET NOCOUNT ON;

    SELECT nombre_usuario,
    pais,
    plan_suscripcion,
    fecha_alta
    FROM dbo.usuarios
    WHERE fecha_alta >= @desde
      AND (@pais IS NULL OR pais = @pais)
    ORDER BY fecha_alta, nombre_usuario;
END;
GO

EXEC dbo.usp_altas_desde @desde = '2026-01-01';

EXEC dbo.usp_altas_desde @desde = '2026-01-01', @pais = 'ES';
```

![Captura Ejercicio 4](imagenes/04.png)<br>

---

### Ejercicio 5
```sql
CREATE OR ALTER PROCEDURE dbo.usp_actividad_usuario
    @nombre_usuario  nvarchar(50),
    @reproducciones  int           OUTPUT,
    @minutos         decimal(8,1)  OUTPUT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT @reproducciones = COUNT(*),
    @minutos = CAST(COALESCE(SUM(r.segundos_escuchados), 0) / 60.0 AS decimal(8,1))
    FROM dbo.reproducciones AS r
    JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
    WHERE u.nombre_usuario = @nombre_usuario
      AND r.tipo_contenido = N'Canción'
      AND r.segundos_escuchados >= 30;
END;
GO

DECLARE @n int, @min decimal(8,1);

EXEC dbo.usp_actividad_usuario
     @nombre_usuario = N'alexbeats',
     @reproducciones = @n OUTPUT,
     @minutos = @min OUTPUT;

SELECT @n AS reproducciones, @min AS minutos;

EXEC dbo.usp_actividad_usuario
     @nombre_usuario = N'vale_indie',
     @reproducciones = @n OUTPUT,
     @minutos = @min OUTPUT;

SELECT @n AS reproducciones, @min AS minutos;

EXEC dbo.usp_actividad_usuario
     @nombre_usuario = N'fantasma',
     @reproducciones = @n OUTPUT,
     @minutos = @min OUTPUT;

SELECT @n AS reproducciones, @min AS minutos;
```

![Captura Ejercicio 5](imagenes/05.png)<br>

---

### Ejercicio 6
```sql
CREATE OR ALTER PROCEDURE dbo.usp_segmento_usuario
    @nombre_usuario  nvarchar(50),
    @desde           date,
    @hasta           date
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @minutos decimal(8,1), @segmento nvarchar(20);

    IF NOT EXISTS (SELECT 1 FROM dbo.usuarios WHERE nombre_usuario = @nombre_usuario)
    BEGIN
        PRINT N'Usuario no encontrado: ' + @nombre_usuario;
        RETURN 1;
    END;

    SET @minutos = (
        SELECT CAST(COALESCE(SUM(r.segundos_escuchados), 0) / 60.0 AS decimal(8,1))
        FROM dbo.reproducciones AS r
        JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id
        WHERE u.nombre_usuario = @nombre_usuario
          AND r.tipo_contenido = N'Canción'
          AND r.segundos_escuchados >= 30
          AND r.fecha_hora >= @desde
          AND r.fecha_hora <  @hasta
    );

    IF @minutos >= 10
        SET @segmento = N'Intensivo';
    ELSE IF @minutos >= 6
        SET @segmento = N'Habitual';
    ELSE IF @minutos > 0
        SET @segmento = N'Ocasional';
    ELSE
        SET @segmento = N'Sin actividad';

    SELECT @nombre_usuario AS nombre_usuario,
    @minutos AS minutos,
    @segmento AS segmento;

    RETURN 0;
END;
GO

DECLARE @estado int;

EXEC @estado = dbo.usp_segmento_usuario @nombre_usuario = N'lucia.m', @desde = '2026-09-16', @hasta = '2026-09-23';
SELECT @estado AS estado;

EXEC @estado = dbo.usp_segmento_usuario @nombre_usuario = N'marta_rock', @desde = '2026-09-16', @hasta = '2026-09-23';
SELECT @estado AS estado;

EXEC @estado = dbo.usp_segmento_usuario @nombre_usuario = N'sofi.trap', @desde = '2026-09-16', @hasta = '2026-09-23';
SELECT @estado AS estado;

EXEC @estado = dbo.usp_segmento_usuario @nombre_usuario = N'vale_indie', @desde = '2026-09-16', @hasta = '2026-09-23';
SELECT @estado AS estado;

EXEC @estado = dbo.usp_segmento_usuario @nombre_usuario = N'fantasma', @desde = '2026-09-16', @hasta = '2026-09-23';
SELECT @estado AS estado;
```

![Captura Ejercicio 6](imagenes/06.png)<br>

---

### Ejercicio 7
```sql
CREATE OR ALTER PROCEDURE dbo.usp_cifras_por_dia
    @desde  date,
    @hasta  date
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @dias TABLE (
        dia             date          NOT NULL,
        reproducciones  int           NOT NULL,
        minutos         decimal(8,1)  NOT NULL
    );

    DECLARE @dia date = @desde;
    DECLARE @dia_siguiente date;
    DECLARE @n int, @min decimal(8,1);

    WHILE @dia < @hasta
    BEGIN
        SET @dia_siguiente = DATEADD(DAY, 1, @dia);

        EXEC dbo.usp_cifras_periodo
             @desde = @dia,
             @hasta = @dia_siguiente,
             @reproducciones = @n OUTPUT,
             @minutos = @min OUTPUT;

        INSERT INTO @dias (dia, reproducciones, minutos)
        VALUES (@dia, @n, @min);

        SET @dia = @dia_siguiente;
    END;

    SELECT dia,
    reproducciones,
    minutos
    FROM @dias
    ORDER BY dia;
END;
GO

EXEC dbo.usp_cifras_por_dia @desde = '2026-09-20', @hasta = '2026-09-25';
```

![Captura Ejercicio 7](imagenes/07.png)<br>

---

### Ejercicio 8
```sql
DROP TABLE IF EXISTS #pasos;

CREATE TABLE #pasos (
    paso   int           NOT NULL PRIMARY KEY,
    texto  nvarchar(30)  NOT NULL
);

BEGIN TRY
    INSERT INTO #pasos (paso, texto) VALUES (1, N'inicio');
    INSERT INTO #pasos (paso, texto) VALUES (2, NULL);
    INSERT INTO #pasos (paso, texto) VALUES (3, N'después del fallo');
END TRY
BEGIN CATCH
    INSERT INTO #pasos (paso, texto) VALUES (4, N'en el CATCH');

    IF ERROR_NUMBER() = 2627
        INSERT INTO #pasos (paso, texto) VALUES (5, N'clave duplicada');
        INSERT INTO #pasos (paso, texto) VALUES (6, N'¿y esta?');
END CATCH;

INSERT INTO #pasos (paso, texto) VALUES (7, N'fin del script');

SELECT paso, texto FROM #pasos ORDER BY paso;
```

![Captura Ejercicio 8](imagenes/08.png)<br>

---

### Ejercicio 9
```sql
CREATE OR ALTER PROCEDURE dbo.usp_alta_artista
    @nombre      nvarchar(100),
    @pais        char(2),
    @genero      nvarchar(50),
    @artista_id  int OUTPUT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @genero_id int;

    SET @genero_id = (SELECT genero_id FROM dbo.generos WHERE nombre = @genero);

    IF @genero_id IS NULL
        THROW 50010, N'El género indicado no existe.', 1;

    IF EXISTS (SELECT 1 FROM dbo.artistas WHERE nombre = @nombre)
        THROW 50011, N'Ya existe un artista con ese nombre.', 1;

    SET @artista_id = (SELECT ISNULL(MAX(artista_id), 0) + 1 FROM dbo.artistas);

    INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id)
    VALUES (@artista_id, @nombre, @pais, @genero_id);
END;
GO

DECLARE @id int;

EXEC dbo.usp_alta_artista @nombre = N'Aurora Boreal', @pais = 'ES', @genero = N'Synthwave', @artista_id = @id OUTPUT;
GO

DECLARE @id int;

EXEC dbo.usp_alta_artista @nombre = N'Aurora Boreal', @pais = 'ES', @genero = N'House', @artista_id = @id OUTPUT;

SELECT @id AS artista_id;

SELECT artista_id,
nombre,
pais,
genero_id
FROM dbo.artistas
WHERE artista_id = @id;
GO

DECLARE @id int;

EXEC dbo.usp_alta_artista @nombre = N'Aurora Boreal', @pais = 'ES', @genero = N'House', @artista_id = @id OUTPUT;
GO

DELETE FROM dbo.artistas
WHERE nombre = N'Aurora Boreal';
```

![Captura Ejercicio 9](imagenes/09.png)<br>

---

### Ejercicio 10
```sql
DROP TABLE IF EXISTS dbo.bajas_usuarios;

CREATE TABLE dbo.bajas_usuarios (
    usuario_id      int           NOT NULL PRIMARY KEY,
    nombre_usuario  nvarchar(50)  NOT NULL,
    motivo          nvarchar(30)  NOT NULL,
    fecha_baja      datetime2(0)  NOT NULL DEFAULT SYSDATETIME(),
    CONSTRAINT CK_bajas_usuarios_motivo
        CHECK (motivo IN (N'Solicitud del usuario', N'Impago', N'Fraude'))
);
GO

CREATE OR ALTER PROCEDURE dbo.usp_baja_usuario
    @nombre_usuario  nvarchar(50),
    @motivo          nvarchar(30)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @usuario_id int;

    SET @usuario_id = (SELECT usuario_id FROM dbo.usuarios WHERE nombre_usuario = @nombre_usuario);

    BEGIN TRAN;

        DELETE FROM dbo.reproducciones
        WHERE usuario_id = @usuario_id;

        INSERT INTO dbo.bajas_usuarios (usuario_id, nombre_usuario, motivo)
        VALUES (@usuario_id, @nombre_usuario, @motivo);

        DELETE FROM dbo.usuarios
        WHERE usuario_id = @usuario_id;

    COMMIT;
END;
GO

EXEC dbo.usp_baja_usuario @nombre_usuario = N'pau.synth', @motivo = N'Se ha cansado';

SELECT (SELECT COUNT(*) FROM dbo.reproducciones) AS reproducciones,
(SELECT COUNT(*) FROM dbo.usuarios) AS usuarios,
(SELECT COUNT(*) FROM dbo.bajas_usuarios) AS bajas;
GO


CREATE OR ALTER PROCEDURE dbo.usp_baja_usuario
    @nombre_usuario  nvarchar(50),
    @motivo          nvarchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @usuario_id int;

    BEGIN TRY
        SET @usuario_id = (SELECT usuario_id FROM dbo.usuarios WHERE nombre_usuario = @nombre_usuario);

        IF @usuario_id IS NULL
            THROW 50020, N'El usuario no existe.', 1;

        BEGIN TRAN;

            DELETE FROM dbo.reproducciones
            WHERE usuario_id = @usuario_id;

            INSERT INTO dbo.bajas_usuarios (usuario_id, nombre_usuario, motivo)
            VALUES (@usuario_id, @nombre_usuario, @motivo);

            DELETE FROM dbo.usuarios
            WHERE usuario_id = @usuario_id;

        COMMIT;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;

        THROW;
    END CATCH;
END;
GO

EXEC dbo.usp_baja_usuario @nombre_usuario = N'pau.synth', @motivo = N'Se ha cansado';
GO

SELECT (SELECT COUNT(*) FROM dbo.reproducciones) AS reproducciones,
(SELECT COUNT(*) FROM dbo.usuarios) AS usuarios,
(SELECT COUNT(*) FROM dbo.bajas_usuarios) AS bajas;
GO


EXEC dbo.usp_baja_usuario @nombre_usuario = N'pau.synth', @motivo = N'Solicitud del usuario';

SELECT (SELECT COUNT(*) FROM dbo.reproducciones) AS reproducciones,
(SELECT COUNT(*) FROM dbo.usuarios) AS usuarios,
(SELECT COUNT(*) FROM dbo.bajas_usuarios) AS bajas;
```

![Captura Ejercicio 10](imagenes/10.png)<br>

---

### Ejercicio 11
```sql
CREATE OR ALTER PROCEDURE dbo.usp_refrescar_resumen_diario
    @desde  date,
    @hasta  date
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @log_id int, @insertadas int;

    INSERT INTO dbo.log_cargas (proceso, inicio, estado)
    VALUES (N'usp_refrescar_resumen_diario', SYSDATETIME(), N'En curso');

    SET @log_id = SCOPE_IDENTITY();

    BEGIN TRY
        IF @desde IS NULL OR @hasta IS NULL OR @desde >= @hasta
            THROW 50001, N'Periodo no válido: @desde debe ser anterior a @hasta.', 1;

        BEGIN TRAN;

            DELETE FROM dbo.resumen_diario
            WHERE dia >= @desde
              AND dia <  @hasta;

            INSERT INTO dbo.resumen_diario (dia, reproducciones, oyentes, minutos)
            SELECT CAST(r.fecha_hora AS date),
            COUNT(*),
            COUNT(DISTINCT r.usuario_id),
            CAST(SUM(r.segundos_escuchados) / 60.0 AS decimal(8,1))
            FROM dbo.reproducciones AS r
            WHERE r.tipo_contenido = N'Canción'
              AND r.segundos_escuchados >= 30
              AND r.fecha_hora >= @desde
              AND r.fecha_hora <  @hasta
            GROUP BY CAST(r.fecha_hora AS date);

            SET @insertadas = @@ROWCOUNT;

        COMMIT;

        UPDATE dbo.log_cargas
        SET fin = SYSDATETIME(),
        filas_insertadas = @insertadas,
        estado = N'OK'
        WHERE log_id = @log_id;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;

        UPDATE dbo.log_cargas
        SET fin = SYSDATETIME(),
        estado = N'Error',
        mensaje_error = ERROR_MESSAGE()
        WHERE log_id = @log_id;

        THROW;
    END CATCH;
END;
GO

EXEC dbo.usp_refrescar_resumen_diario @desde = '2026-09-16', @hasta = '2026-09-23';
GO

EXEC dbo.usp_refrescar_resumen_diario @desde = '2026-09-23', @hasta = '2026-09-16';
GO

SELECT TOP (2) proceso,
filas_insertadas,
estado,
mensaje_error
FROM dbo.log_cargas
ORDER BY log_id DESC;
```

![Captura Ejercicio 11](imagenes/11.png)<br>

---

### Ejercicio 12
```sql
DELETE FROM dbo.resumen_diario
WHERE dia >= '2026-09-16'
  AND dia <  '2026-09-23';

INSERT INTO dbo.resumen_diario (dia, reproducciones, oyentes, minutos)
SELECT CAST(fecha_hora AS date),
COUNT(*),
COUNT(DISTINCT usuario_id),
CAST(SUM(segundos_escuchados) / 60.0 AS decimal(8,1))
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30
  AND fecha_hora >= '2026-09-16'
  AND fecha_hora <  '2026-09-23'
GROUP BY CAST(fecha_hora AS date);


UPDATE dbo.canciones
SET duracion_seg = CASE cancion_id
    WHEN 106 THEN 239
    WHEN 107 THEN 203
END
WHERE cancion_id IN (106, 107);
```

![Captura Ejercicio 12](imagenes/12.png)<br>

---

### Ejercicio 13
```sql
DROP TABLE IF EXISTS dbo.rechazos_altas;

CREATE TABLE dbo.rechazos_altas (
    log_id          int           NOT NULL,
    usuario_id      int           NULL,
    nombre_usuario  nvarchar(50)  NULL,
    motivo          nvarchar(60)  NOT NULL
);
GO

CREATE OR ALTER PROCEDURE dbo.usp_cargar_usuarios
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @log_id int, @leidas int, @insertadas int, @rechazadas int;

    INSERT INTO dbo.log_cargas (proceso, inicio, estado)
    VALUES (N'usp_cargar_usuarios', SYSDATETIME(), N'En curso');

    SET @log_id = SCOPE_IDENTITY();

    BEGIN TRY
        SET @leidas = (SELECT COUNT(*) FROM dbo.stg_usuarios_2309);

        SELECT s.usuario_id,
        s.nombre_usuario,
        s.email,
        s.pais,
        CASE WHEN s.plan_suscripcion = N'Family' THEN N'Familiar' ELSE s.plan_suscripcion END AS plan_suscripcion,
        s.fecha_alta,
        CAST(NULL AS nvarchar(60)) AS motivo
        INTO #lote_carga
        FROM (
            SELECT DISTINCT usuario_id, nombre_usuario, email, pais, plan_suscripcion, fecha_alta
            FROM dbo.stg_usuarios_2309
        ) AS s
        WHERE NOT EXISTS (SELECT 1 FROM dbo.usuarios AS u WHERE u.usuario_id = s.usuario_id);

        UPDATE #lote_carga
        SET motivo = CASE
            WHEN email IS NULL OR LTRIM(RTRIM(email)) = N'' THEN N'Email vacío'
            WHEN plan_suscripcion NOT IN (N'Free', N'Premium', N'Familiar') THEN N'Plan no reconocido'
        END;

        BEGIN TRAN;

            INSERT INTO dbo.rechazos_altas (log_id, usuario_id, nombre_usuario, motivo)
            SELECT @log_id,
            usuario_id,
            nombre_usuario,
            motivo
            FROM #lote_carga
            WHERE motivo IS NOT NULL;

            SET @rechazadas = @@ROWCOUNT;

            INSERT INTO dbo.usuarios (usuario_id, nombre_usuario, email, pais, plan_suscripcion, fecha_alta)
            SELECT l.usuario_id,
            l.nombre_usuario,
            l.email,
            l.pais,
            l.plan_suscripcion,
            l.fecha_alta
            FROM #lote_carga AS l
            WHERE l.motivo IS NULL
              AND NOT EXISTS (SELECT 1 FROM dbo.usuarios AS u WHERE u.usuario_id = l.usuario_id);

            SET @insertadas = @@ROWCOUNT;

        COMMIT;

        UPDATE dbo.log_cargas
        SET fin = SYSDATETIME(),
        filas_leidas = @leidas,
        filas_insertadas = @insertadas,
        filas_rechazadas = @rechazadas,
        estado = N'OK'
        WHERE log_id = @log_id;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;

        UPDATE dbo.log_cargas
        SET fin = SYSDATETIME(),
        filas_leidas = @leidas,
        estado = N'Error',
        mensaje_error = ERROR_MESSAGE()
        WHERE log_id = @log_id;

        THROW;
    END CATCH;
END;
GO

EXEC dbo.usp_cargar_usuarios;

EXEC dbo.usp_cargar_usuarios;

SELECT proceso,
filas_leidas,
filas_insertadas,
filas_rechazadas,
estado
FROM (
    SELECT TOP (2) *
    FROM dbo.log_cargas
    ORDER BY log_id DESC
) AS ultimas
ORDER BY log_id;

SELECT usuario_id,
nombre_usuario,
motivo
FROM dbo.rechazos_altas
WHERE log_id = (SELECT MIN(log_id) FROM dbo.log_cargas WHERE proceso = N'usp_cargar_usuarios')
ORDER BY usuario_id;

SELECT COUNT(*) AS usuarios
FROM dbo.usuarios;

DELETE FROM dbo.usuarios
WHERE usuario_id > 10;
```

![Captura Ejercicio 13](imagenes/13.png)<br>

---