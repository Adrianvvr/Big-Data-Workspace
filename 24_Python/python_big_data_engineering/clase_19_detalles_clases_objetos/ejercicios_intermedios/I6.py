class Precio:
    TASAS_A_EUR = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}

    def __init__(self, cantidad , divisa = 'EUR'):
        self.cantidad = round(cantidad, 2)
        self.divisa = divisa

    def en_euros(self):
        return self.cantidad * Precio.TASAS_A_EUR[self.divisa]

    def convertir_a(self, divisa):
        nueva_cantidad = self.en_euros() / self.TASAS_A_EUR[divisa]
        return Precio(nueva_cantidad, divisa)

    def __add__(self, otro):
        total_euros = self.en_euros() + otro.en_euros()
        nueva_cantidad = total_euros / self.TASAS_A_EUR[self.divisa]
        return Precio(nueva_cantidad, self.divisa)

    def __mul__(self, n):
        return Precio(self.cantidad * n, self.divisa)

    def __eq__(self, otro):
        if not isinstance(otro, Precio):
            return False
        return round(self.en_euros(), 2) == round(otro.en_euros(), 2)

    def __lt__(self, otro):
        return self.en_euros() < otro.en_euros()

    def float(self, precio):
        return float(round(precio.en_euros(), 2))

    @classmethod
    def actualizar_tasa(divisa, tasa):
        Precio.TASAS_A_EUR[divisa] = tasa

    def __str__(self):
        return f'{self.cantidad} {self.divisa}'


