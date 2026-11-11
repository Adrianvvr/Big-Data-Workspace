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

    
from functools import reduce


class Carrito:
    def __init__(self):
        self.lineas = []

    def agregar(self, articulo, cantidad):
        self.lineas.append((articulo, cantidad))

    def total(self):
        return reduce(
            lambda acc, linea: acc + (linea[0].precio * linea[1]),
            self.lineas,
            0
        )

    def resumen(self):
        for articulo, cantidad in self.lineas:
            print(f'{cantidad} * {articulo.nombre}')

carrito = Carrito()
carrito.agregar(Articulo("Balón de fútbol", 25.0, 10), 3)
carrito.agregar(Articulo("Cinta de pádel", 9.5, 20), 2)
carrito.agregar(Articulo("Botella deportiva", 15.0, 5), 1)
carrito.resumen()
print(f'TOTAL: {carrito.total()} €')