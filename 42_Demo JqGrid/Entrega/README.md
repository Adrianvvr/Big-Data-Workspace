## Capturas

![Texto alternativo](imagenes/01.png)

![Texto alternativo](imagenes/02.png)

![Texto alternativo](imagenes/03.png)

![Texto alternativo](imagenes/04.png)

![Texto alternativo](imagenes/05.png)

![Texto alternativo](imagenes/06.png)

![Texto alternativo](imagenes/07.png)

![Texto alternativo](imagenes/08.png)


### Respuestas a las cuestiones planteadas

1. **Configuración de origen y lectura:** Se modifica el parámetro `datatype` (pasando de `jsonstring` a `xmlstring`) junto con la definición del lector correspondiente (empleando `xmlReader` en sustitución de `jsonReader`).
2. **Métricas previas a las modificaciones:** Antes de aplicar los cambios, se contabilizan un total de 18 clientes, 199 pedidos registrados y una facturación acumulada de 35.420,45 €.
3. **Mapeo de estructuras complejas:** Sirven para especificar la ruta exacta de extracción cuando los datos de entrada tienen jerarquía:
   * `jsonmap` utiliza notación de puntos para acceder a propiedades internas en objetos JSON anidados (por ejemplo, `cliente.nombre`).
   * `xmlmap` emplea una función personalizada encargada de leer directamente los atributos dentro de las etiquetas del XML proporcionado por el *partner*.
4. **Distribución geográfica y facturación destacada:** La ciudad con mayor volumen es **Madrid**, alcanzando los 14.846,90 € repartidos entre 6 clientes. Asimismo, hay un total de 8 clientes cuya facturación individual rebasa los 2.000 €.
5. **Persistencia de la información:** Al recargar o cerrar la sesión, las modificaciones se pierden, ya que la tabla opera exclusivamente en la memoria del navegador (`editurl: 'clientArray'`). Para conservar el estado actual es imprescindible exportar y almacenar los ficheros en formatos JSON, XML y CSV.

---

### Resumen de resultados tras las operaciones CRUD
*(Resultados consolidados después de registrar el alta de Marina y tramitar las bajas de Pedro y Sara)*

#### Desglose por delegación

| Ciudad | N.º Clientes | Total Pedidos | Facturación (€) |
| :--- | :---: | :---: | :---: |
| Bilbao | 2 | 15 | 1.806,05 |
| Madrid | 6 | 72 | 14.846,90 |
| Málaga | 2 | 20 | 3.405,40 |
| Sevilla | 3 | 32 | 5.050,20 |
| Valencia | 2 | 37 | 7.095,90 |
| Zaragoza | 2 | 24 | 4.220,75 |
| **Total global** | **17** | **200** | **36.425,20** |

#### Indicadores clave de control
* **Importe medio por pedido (ticket medio):** 182,13 € (calculado sobre 36.425,20 € entre un total de 200 pedidos).
* **Clientes con facturación superior a 2.000 €:** 8 registros en total (correspondientes a los identificadores `3`, `6`, `12`, `21`, `22`, `24`, `33` y `34`).
* **Evolución de registros durante la carga:** Se verifican 6, 10, 14 y 18 clientes consecutivamente tras completar cada fase de importación.

> **Aviso sobre el entorno:** Tanto la compañía como los datos personales y cuantitativos mostrados son simulados con fines exclusivamente didácticos. Todas las operaciones de edición se ejecutan localmente en el cliente; en un entorno de producción real, *jqGrid* delegaría la persistencia enviando las peticiones a un *backend*.