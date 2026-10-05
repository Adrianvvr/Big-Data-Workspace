<img src="media/image37.png" id="image1">

DP-800 LAB 06

Provision an Azure SQL Database

-Creamos la Azure SQL database

<img src="media/image23.png" id="image2">

<img src="media/image13.png" id="image3"><img src="media/image5.png" id="image4">

<img src="media/image9.png" id="image5">

<div class="page"></div>

Create the test workload

-Nos conectamos al server desde SSMS22

<img src="media/image17.png" id="image6">

<img src="media/image43.png" id="image7">

-Ejecutamos un script para poblar las tablas:

<img src="media/image19.png" id="image8">

-Verificamos la tabla

<img src="media/image44.png" id="image9">

Enable and configure Query Store

-Habilitamos el Query Store

<img src="media/image6.png" id="image10">

-Verificamos

<img src="media/image30.png" id="image11">

Analyze execution plans and add a missing index

-Incluimos el plan de ejecución actual

<img src="media/image14.png" id="image12">

-Ejecutamos el siguiente script:

<img src="media/image7.png" id="image13">

-Consultamos en plan de ejecución<img src="media/image28.png" id="image14">

-Buscamos los detalles de los índices que faltan

<img src="media/image42.png" id="image15">

<img src="media/image46.png" id="image16">

-Creamos un índice de cobertura

<img src="media/image1.png" id="image17">

-Verificamos el índice:

<img src="media/image20.png" id="image18">

Use DMVs to find the most expensive queries

-Ver el tiempo media de ejecución de CPU

<img src="media/image31.png" id="image19">

-Optimizamos registros por los índices que faltan

<img src="media/image21.png" id="image20">

Consultar las DMV de índices faltantes

<img src="media/image4.png" id="image21">

Simulate and detect a plan regression with Query Store

-Escenario de regresión

<img src="media/image26.png" id="image22">

-Reemplazamos el índice

<img src="media/image49.png" id="image23">

<img src="media/image18.png" id="image24">

-Añadir datos sesgados<div class="page"></div>

<img src="media/image12.png" id="image25">

-Actualizar STATISTICS

<img src="media/image45.png" id="image26">

-Creamos un procedimiento almacenado

<img src="media/image48.png" id="image27">

-Borre la caché de procedimientos y compile el plan rápido.

<img src="media/image38.png" id="image28">

-Ahora, borrar la caché y compila el plan lento invocándolo con CustomerID 1.

<img src="media/image29.png" id="image29">

Vuelva a ejecutar el procedimiento con el CustomerID 29485.

<img src="media/image15.png" id="image30">

-Volcar los datos del Almacén de consultas al disco para que la interfaz gráfica pueda mostrar los resultados inmediatamente.

<img src="media/image40.png" id="image31">

-Consultas que más consumen

<img src="media/image33.png" id="image32">

-Verificar forzado de plan:

<img src="media/image35.png" id="image33">

Lo testeamos:

<img src="media/image25.png" id="image34">

-Ejecutar el procedimiento con el otro valor de parámetro para confirmar el uso del plan de búsqueda (seek plan).

<img src="media/image11.png" id="image35">

-Revisar el plan de ejecución para ambos valores de parámetro, observar la advertencia de exceso de memoria asignada en el operador SELECT para @CustomerID = 29485 y detectar el desbordamiento temporal a disco (spill to disk) en el operador Sort para @CustomerID = 1.

<img src="media/image41.png" id="image36">

Apply a Query Store hint

-Habilitar el plan de ejecución real en SSMS (Ctrl+M), ejecutar la consulta para agrupar pedidos por cliente, producto, categoría y estado, y aplicar funciones de ventana con distintas particiones que requerir ordenaciones independientes e incrementar el coste de la consulta.

<img src="media/image16.png" id="image37">

-Revisamos plan de ejecución

<img src="media/image24.png" id="image38">

-Buscamos el query_id

<img src="media/image8.png" id="image39">

-Aplicar una sugerencia MAXDOP 1 para forzar la ejecución de la consulta en un solo hilo.

<img src="media/image27.png" id="image40">

-Quitar la sugerencia (hint) al terminar la prueba.

<img src="media/image39.png" id="image41">

-Abrir tres ventanas de consulta independientes en SSMS conectadas a la misma base de datos e identificarlas como Ventana 1, Ventana 2 y Ventana 3.

<img src="media/image2.png" id="image42">

-Iniciar una transacción en la Ventana 1 para actualizar el estado de un pedido sin confirmar (commit), simulando el fallo de una aplicación de almacén a mitad de transacción.

<img src="media/image22.png" id="image43">

Intentar actualizar la misma fila en la Ventana 2, simulando a otro trabajador del almacén al procesar el mismo pedido.

<img src="media/image47.png" id="image44">

Identificar la cadena de bloqueos en la Ventana 3 e investigar la actividad del bloqueador principal (head blocker).

<img src="media/image10.png" id="image45">

Continuar en la Ventana 3 e investigar la actividad de la sesión del bloqueador principal (head blocker).

<img src="media/image36.png" id="image46">

Resolver el bloqueo en la Ventana 1 al revertir (rollback) la transacción.

<img src="media/image34.png" id="image47">

Cleanup

<img src="media/image3.png" id="image48">

<img src="media/image32.png" id="image49">