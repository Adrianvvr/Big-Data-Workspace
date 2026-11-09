# Clase 21
## Ejercicio Propuesto P1: Sistema de análisis de envíos logísticos 
Una empresa de logística recibe diariamente pedidos de envío. Cada pedido tiene un identificador, un destino y un peso, pero **el coste de transporte depende del tipo de envío**.

El equipo de Ingeniería de Datos quiere analizar estos pedidos sin modificar los registros originales. Para ello, debes construir un programa que combine:

- **Programación orientada a objetos:** para representar los envíos.
- **Herencia y polimorfismo:** para calcular sus costes según el tipo.
- **Comprehensions:** para filtrar y transformar colecciones de objetos.
- **Programación funcional:** para pasar funciones como argumentos y crear funciones que devuelvan otras funciones.

El resultado será un pequeño informe con los envíos caros, los tipos de envío disponibles y los importes finales tras aplicar un descuento.
```python
class Envio:
    def __init__(self, envio_id, destino, peso):
        self.envio_id = envio_id
        self.destino = destino
        self.peso = peso

    def calcular_coste(self):
        return self.peso * 2

    def mostrar_informacion(self):
         return f'ID: {self.envio_id} | Destino: {self.destino} | Peso: {self.peso}'

class EnvioNacional(Envio):
    def calcular_coste(self):
            return super().calcular_coste() + 3

class EnvioInternacional(Envio):
    def calcular_coste(self):
            return super().calcular_coste() + 15

class EnvioUrgente(Envio):
    def calcular_coste(self):
            return (super().calcular_coste()) * 1.5

# Ejecuta este bloque después de definir las cuatro clases.
envios = [
    EnvioNacional("E01", "Madrid", 2),
    EnvioInternacional("E02", "París", 3),
    EnvioUrgente("E03", "Sevilla", 4),
    EnvioNacional("E04", "Valencia", 5),
    EnvioInternacional("E05", "Roma", 1),
    EnvioUrgente("E06", "Bilbao", 2),
    EnvioNacional("E07", "Málaga", 1),
]

for envio in envios:
     print(f'ID: {envio.envio_id} | Coste: {float(envio.calcular_coste())}')
#Ejecuta versiones diferentes porque debido al poliformismo, ejecuta el método de una clase u otra según de que clase sea el objeto.

envios_caros = [envio.envio_id for envio in envios if envio.calcular_coste() >= 12]
print(envios_caros)

tipos_envio = {type(objeto).__name__ for objeto in envios}
print(tipos_envio)

costes_por_envio = {envio.envio_id: envio.calcular_coste() for envio in envios}
print(costes_por_envio)

def aplicar_operacion(funcion, valor):
    return funcion(valor)

def redondear_euros(importe):
     return round(importe, 2)

print(aplicar_operacion(redondear_euros, 12.345))

def crear_descuento(porcentaje):
    def descontar(importe):
        return importe - ((importe * porcentaje) / 100)
    return descontar
descontar_10 = crear_descuento(10)
print(descontar_10(100))  


descontar_10 = crear_descuento(10)
costes_con_descuento = {
    envio.envio_id: aplicar_operacion(
        redondear_euros,
        aplicar_operacion(descontar_10, envio.calcular_coste()),
    )
    for envio in envios
    if envio.calcular_coste() >= 12
}
```

## Ejercicio propuesto P2. Procesamiento de pedidos de una tienda online
Una tienda online almacena los pedidos recibidos durante una jornada en una lista de diccionarios. El departamento de análisis necesita seleccionar los pedidos completados, calcular su importe con impuestos y obtener el total de facturación correspondiente.

Desarrolla un programa en Python utilizando **funciones `lambda` y las funciones de orden superior `filter()`, `map()` y `reduce()`**.
```Python
from functools import reduce

pedidos = [
    {"pedido_id": "P001", "cliente": "Ana", "importe": 120.0, "estado": "completado"},
    {"pedido_id": "P002", "cliente": "Luis", "importe": 80.0, "estado": "pendiente"},
    {"pedido_id": "P003", "cliente": "Marta", "importe": 250.0, "estado": "completado"},
    {"pedido_id": "P004", "cliente": "Pedro", "importe": 60.0, "estado": "cancelado"},
    {"pedido_id": "P005", "cliente": "Lucía", "importe": 150.0, "estado": "completado"},
]

pedidos_completados = list(
    filter(lambda pedido: pedido["estado"] == "completado", pedidos)
)

pedidos_modificados = list(map(  # noqa: C417
    lambda pedido: {
        "pedido_id": pedido["pedido_id"],
        "cliente": pedido["cliente"],
        "importe_final": round(pedido["importe"] * 1.21, 2),
}, pedidos_completados))

suma_importes = reduce(
    lambda acumulador, pedido: acumulador + pedido["importe_final"],
    pedidos_modificados,
    0
)

clasificar_importe = lambda importe: "Alto" if importe >= 200 else "Normal"

lista_clasificaciones = list(map(  # noqa: C417
    lambda pedido : clasificar_importe(pedido[ "importe_final"]),
    pedidos_modificados
))

print(f'Completados: {pedidos_completados}')
print(f'Transformados: {pedidos_modificados}')
print(f'Clasificación: {lista_clasificaciones}')
print(f'Facturación total: {suma_importes}')
```

## Ejercicio propuesto P3. Análisis de ejecuciones de pipelines de datos
Un equipo de ingeniería de datos registra la duración, el volumen procesado y el resultado de las ejecuciones de varios pipelines ETL. El objetivo es elaborar un pequeño informe con las ejecuciones correctas, los datos procesados y el consumo de tiempo de ejecución.

Desarrolla el procesamiento utilizando **`lambda`, `filter()`, `map()`, `reduce()` y `sorted()`**, evitando modificar los registros originales.
```python
from functools import reduce

ejecuciones = [
    {"pipeline": "ventas", "duracion_min": 18, "registros": 12000, "estado": "ok"},
    {"pipeline": "clientes", "duracion_min": 32, "registros": 8000, "estado": "ok"},
    {"pipeline": "inventario", "duracion_min": 12, "registros": 0, "estado": "error"},
    {"pipeline": "facturas", "duracion_min": 45, "registros": 15000, "estado": "ok"},
    {"pipeline": "devoluciones", "duracion_min": 26, "registros": 4000, "estado": "ok"},
    {"pipeline": "proveedores", "duracion_min": 15, "registros": 0, "estado": "error"},
]

ejecuciones_exitosas = list(
    filter(
        lambda ejecucion: ejecucion["estado"] == "ok",
        ejecuciones
    )
)
print(f'Ejecuciones exitosas: {ejecuciones_exitosas}')

ejecuciones_lentas = list(
    filter(
        lambda ejecucion: ejecucion["duracion_min"] > 25,
        ejecuciones_exitosas
    )
)
print(f'Ejecuciones lentas: {ejecuciones_lentas}')

ejecuciones_detalle = list(  # noqa: C417
    map(
        lambda ejecucion:{
            "pipeline": ejecucion["pipeline"],
            "duracion_min": ejecucion["duracion_min"],
            "duracion_seg": round(ejecucion["duracion_min"] / 60, 2),
            "registros": ejecucion["registros"]
            },
        ejecuciones
    )
)
print(f'Lista transformada: {ejecuciones_detalle}')

total_registros_procesados = reduce(
    lambda acc, ejecucion: acc + ejecucion["registros"],
    ejecuciones_exitosas,
    0
)
print(f'Total registros procesados = {total_registros_procesados}')

total_tiempo = reduce(
    lambda acc, ejecucion: acc + ejecucion["duracion_min"],
    ejecuciones_exitosas,
    0
)
print(f'Total tiempo procesamiento = {total_tiempo}')

pipelines_ordenados = sorted(ejecuciones_exitosas, key=lambda x: x['duracion_min'], reverse=True)
print(f'Pipelines exitosos ordenados: {pipelines_ordenados}')
```
```python
d = {'Aceite': 230, 'Pan': 150, 'Salmón': 175, 'Jamón': 35}
d1 = sorted(d.items(), key = lambda a: a[1])
print(d1)
```