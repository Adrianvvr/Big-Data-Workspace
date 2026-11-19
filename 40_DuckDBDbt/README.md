![Texto alternativo](imagenes/01.png)

![Texto alternativo](imagenes/02.png)
Hay problemas de limpieza (espacios en blanco, mezcla de mayúsculas/minúsculas en country y device) y problemas de integridad (una fila no tiene artista y hay reproducciones de duración ilógica). No se tratan igual: los problemas de formato se estandarizan (usando trim, upper, lower), pero los problemas críticos de integridad a menudo requieren descartar la fila o imputar un valor por defecto

![Texto alternativo](imagenes/03.png)
Eliminamos la fila sin artista mediante la cláusula WHERE, ya que el objetivo final es un mart de métricas por artista; sin ese dato, el registro es inútil. Sí conservamos país o dispositivo desconocido porque la reproducción sigue siendo válida y suma minutos/oyentes al artista, independientemente de si sabemos desde qué dispositivo lo escucharon.

![Texto alternativo](imagenes/04.png)
Desaparecieron una reproducción menor a 30 segundos (considerada skip/inválida) y otra donde los segundos reproducidos superaban la duración total de la canción (dato anómalo). completion_pct representa el porcentaje real de la canción que el usuario ha escuchado antes de quitarla.

![Texto alternativo](imagenes/05.png)
La diferencia principal es la granularidad. Las capas anteriores eran transaccionales (un registro = una reproducción), mientras que este mart es una tabla agregada (GROUP BY artist). Sería útil para analistas de negocio, mánagers discográficos o usuarios de BI que necesitan ver el rendimiento global de los artistas sin procesar el detalle evento a evento.

![Texto alternativo](imagenes/06.png)
No, que pasen los tests no significa que los datos sean perfectos, solo certifica que cumplen las reglas lógicas específicas que hemos programado (ausencia de nulos en columnas clave, unicidad de IDs, valores dentro del 0 al 100%, y dispositivos predefinidos). Podría seguir habiendo errores de origen que no hemos testeado.

