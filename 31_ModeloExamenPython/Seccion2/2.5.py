cestas = [["pan", "leche"], ["huevos"], [], ["leche", "café", "pan"]]

productos_unificados = [producto for cesta in cestas for producto in cesta]
print(productos_unificados)

cantidad_por_producto = {producto: productos_unificados.count(producto) for producto in productos_unificados}
print(cantidad_por_producto)