class Articulo:
    def __init__(self, nombre, precio, stock = 0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def valor_inventario(self):
        return self.precio * self.stock

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        return False

    def reponer(self, cantidad):
        self.stock += cantidad

    def __str__(self):
        return f'{self.nombre} | {self.precio} € | {self.stock} uds.'

catalogo = [
    Articulo("Esterilla", 30.0, 12),
    Articulo("Comba", 12.0, 0),
    Articulo("Bicicleta estática", 180.0, 3),
    Articulo("Mancuernas", 45.0, 0),
]

articulos_sin_stock = [articulo.nombre for articulo in catalogo if articulo.stock <= 0]
print(articulos_sin_stock)

valor_por_articulo = {articulo.nombre: articulo.valor_inventario() for articulo in catalogo}
print(valor_por_articulo)

for i in sorted(catalogo, key=lambda x: x.precio):
    print(i)