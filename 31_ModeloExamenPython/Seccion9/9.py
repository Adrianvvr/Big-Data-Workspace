class Plato:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def precio_final(self):
        return self.precio

    def __str__(self):
        return f"{self.nombre} - {self.precio_final()} €"

class PlatoVegano(Plato):
    def __init__(self, nombre, precio):
        super().__init__(nombre, precio * 0.9)

class PlatoGourmet(Plato):
    def __init__(self, nombre, precio):
        super().__init__(nombre, precio + 3)


#Datos del día
pedidos = [
    {"cliente": "Ana",   "plato": PlatoVegano("Ensalada quinoa", 11.0),  "unidades": 2},
    {"cliente": "Luis",  "plato": Plato("Hamburguesa", 9.5),             "unidades": 1},
    {"cliente": "Marta", "plato": PlatoGourmet("Risotto trufa", 18.0),   "unidades": 1},
    {"cliente": "Ana",   "plato": Plato("Pizza margarita", 10.0),        "unidades": 3},
    {"cliente": "Pablo", "plato": PlatoVegano("Curry garbanzos", 12.0),  "unidades": 1},
]

#Comprehensions
importe_por_pedido = [round(pedido["plato"].precio_final() * pedido["unidades"], 2) for pedido in pedidos]

clientes_distintos = {pedido["cliente"] for pedido in pedidos}

precio_plato = {pedido["plato"].nombre: pedido["plato"].precio_final()  for pedido in pedidos}


#Programación funcional
pedidos_veganos = list(  # noqa: C417
    map(
        lambda pedido: pedido["plato"]. nombre
        ,
        filter(
            lambda pedido: isinstance(pedido["plato"], PlatoVegano),
            pedidos
        )
    )
)

from functools import reduce

facturacion_total = reduce(
    lambda acc, precio: acc + precio,
    map(  # noqa: C417
        lambda pedido: pedido["plato"].precio_final() * pedido["unidades"],
        pedidos
    ),
    0
)

def crear_filtro_minimo(minimo):
    return lambda pedidos: [pedido for pedido in pedidos if pedido["plato"].precio_final() * pedido["unidades"] >= minimo]


#Recursion
def contar_unidades(pedidos):
    if not pedidos:
        return 0
    return pedidos[0]["unidades"] + contar_unidades(pedidos[1:])


#Informe final
print("=== CARTA DEL DÍA ===")
for pedido in pedidos:
    print(pedido["plato"])

print(f"\nImportes por pedido: {importe_por_pedido}")
print(f"Clientes distintos: {clientes_distintos}")
print(f"Precios finales: {precio_plato}")
print(f"Platos veganos pedidos: {pedidos_veganos}")
print(f"Facturación total: {facturacion_total} €")
pedidos_minimo_20_filtro = crear_filtro_minimo(20)
pedidos_minimo_20 = [pedido["cliente"] for pedido in pedidos_minimo_20_filtro(pedidos)]
print(pedidos_minimo_20)
print(f"Unidades vendidas: {contar_unidades(pedidos)}")