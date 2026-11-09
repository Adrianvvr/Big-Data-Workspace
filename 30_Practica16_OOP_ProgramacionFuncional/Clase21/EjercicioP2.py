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
