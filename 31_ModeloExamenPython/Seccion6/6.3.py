class Precio:

    def __init__(self, valor):
        self.valor = valor

    @classmethod
    def desde_texto(cls, texto):
        precio = texto[:-2].replace(',', '.')
        return Precio(precio)

    def __float__(self):
        return float(self.valor)

    def __bool__(self):
        return self.valor != 0

    def __str__(self):
        return f"{self.valor} €"

carta = ["12,50 €", "0,00 €", "7,25 €", "18,00 €"]
precios = [Precio.desde_texto(t) for t in carta]

print([float(p) for p in precios])
print("Total carta:", sum(float(p) for p in precios))
print("Platos gratuitos:", len([p for p in precios if not p]))
print(precios[2])