class Importe:
    def __init__(self, cantidad):
        self.cantidad = cantidad

    def __add__(self, otro):
        if isinstance(otro, Importe):
            return Importe(self.cantidad + otro.cantidad)
        return NotImplemented

    def __eq__(self, otro):
        if isinstance(otro, Importe):
            return self.cantidad == otro.cantidad
        return NotImplemented

    def __lt__(self, otro):
        if isinstance(otro, Importe):
            return self.cantidad < otro.cantidad
        return NotImplemented

    def __str__(self):
        return f'{round(self.cantidad, 2)} €'

    def __float__(self):
        return float(self.cantidad)

a = Importe(19.99)
b = Importe(5.01)
c = Importe(25)

total = a + b
print(total)
print(total == c)
print(a < b)
print(float(a) * 2)