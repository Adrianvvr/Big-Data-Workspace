# DP-800 LAB 06: Monitor and Optimize Azure SQL Database Performance

![](./media/image37.png)

## Provision an Azure SQL Database

- Crear la base de datos Azure SQL Database:
  ![](./media/image23.png)
  ![](./media/image13.png)
  ![](./media/image5.png)
  ![](./media/image9.png)

---

## Create the test workload

- Conectarse al servidor desde SSMS:
  ![](./media/image17.png)
  ![](./media/image43.png)

- Ejecutar el script para poblar las tablas:
  ![](./media/image19.png)

- Verificar los datos en la tabla:
  ![](./media/image44.png)

---

## Enable and configure Query Store

- Habilitar Query Store en la base de datos:
  ![](./media/image6.png)

- Verificar la configuración del Query Store:
  ![](./media/image30.png)

---

## Analyze execution plans and add a missing index

- Incluir el plan de ejecución real (Ctrl+M) y ejecutar la consulta de prueba:
  ![](./media/image14.png)
  ![](./media/image7.png)

- Consultar el plan de ejecución generado:
  ![](./media/image28.png)

- Revisar los detalles y la advertencia de índices faltantes (*Missing Index*):
  ![](./media/image42.png)
  ![](./media/image46.png)

- Crear un índice de cobertura (*Covering Index*):
  ![](./media/image1.png)

- Verificar el impacto y uso del nuevo índice:
  ![](./media/image20.png)

---

## Use DMVs to find the most expensive queries

- Consultar las vistas de administración dinámica (DMV) para identificar el tiempo medio de CPU:
  ![](./media/image31.png)

- Optimizar y buscar registros por los índices faltantes:
  ![](./media/image21.png)

- Consultar las DMVs de recomendaciones de índices faltantes:
  ![](./media/image4.png)

---

## Simulate and detect a plan regression with Query Store

- Configurar el escenario de regresión de plan:
  ![](./media/image26.png)

- Reemplazar el índice existente:
  ![](./media/image49.png)
  ![](./media/image18.png)

- Insertar datos sesgados (*Skewed Data*):
  ![](./media/image12.png)

- Actualizar las estadísticas de la tabla (`UPDATE STATISTICS`):
  ![](./media/image45.png)

- Crear el procedimiento almacenado de prueba:
  ![](./media/image48.png)

- Limpiar la caché de planes y compilar el plan rápido:
  ![](./media/image38.png)

- Limpiar la caché y compilar el plan lento invocando con `@CustomerID = 1`:
  ![](./media/image29.png)

- Volver a ejecutar el procedimiento con `@CustomerID = 29485`:
  ![](./media/image15.png)

- Forzar el volcado de memoria de Query Store a disco:
  ![](./media/image40.png)

- Analizar las consultas con mayor consumo de recursos en el panel de Query Store:
  ![](./media/image33.png)

- Forzar el plan de ejecución deseado (*Force Plan*):
  ![](./media/image35.png)

- Probar y verificar el plan forzado:
  ![](./media/image25.png)

- Ejecutar el procedimiento con el otro parámetro para confirmar el uso del plan de búsqueda (*Seek Plan*):
  ![](./media/image11.png)

- Analizar las advertencias en los operadores `SELECT` (exceso de concesión de memoria) y `Sort` (desbordamiento a `tempdb`):
  ![](./media/image41.png)

---

## Apply a Query Store hint

- Habilitar el plan real, ejecutar la consulta con funciones de ventana particionadas y revisar el coste:
  ![](./media/image16.png)
  ![](./media/image24.png)

- Obtener el identificador de consulta (`query_id`) en Query Store:
  ![](./media/image8.png)

- Aplicar una sugerencia (*Hint*) `MAXDOP 1` para limitar la ejecución a un solo hilo:
  ![](./media/image27.png)

- Eliminar la sugerencia aplicada una vez terminada la prueba:
  ![](./media/image39.png)

---

## Investigate and resolve blocking issues

- Abrir tres conexiones independientes en SSMS (Ventana 1, Ventana 2 y Ventana 3):
  ![](./media/image2.png)

- Iniciar una transacción sin confirmar (`BEGIN TRAN`) en la Ventana 1:
  ![](./media/image22.png)

- Intentar modificar el mismo registro en la Ventana 2 para provocar el bloqueo:
  ![](./media/image47.png)

- Analizar la cadena de bloqueos e identificar la sesión del bloqueador principal (*Head Blocker*) desde la Ventana 3:
  ![](./media/image10.png)
  ![](./media/image36.png)

- Resolver el bloqueo revirtiendo la transacción (`ROLLBACK TRAN`) en la Ventana 1:
  ![](./media/image34.png)

---

## Cleanup

- Eliminar la base de datos y los recursos creados para la práctica:
  ![](./media/image3.png)
  ![](./media/image32.png)