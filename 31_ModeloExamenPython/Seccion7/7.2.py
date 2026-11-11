class Suscripcion:

    def __init__(self, usuario, cuota_base):
        self.usuario = usuario
        self.cuota_base = cuota_base

    def precio_mensual(self):
        return self.cuota_base

    def ficha(self):
        return f"{self.usuario} ({type(self).__name__}): {round(self.precio_mensual(), 2)}"

class Familiar(Suscripcion):

    def __init__(self, usuario, cuota_base, perfiles_extra):
        super().__init__(usuario, cuota_base + (3 * perfiles_extra))
        self.perfiles_extra = perfiles_extra

class Anual(Suscripcion):

    def __init__(self, usuario, cuota_base):
        super().__init__(usuario, cuota_base - ((cuota_base * 15) / 100))

class ConAnuncios(Suscripcion):

    def __init__(self, usuario, cuota_base):
        super().__init__(usuario, (cuota_base * 60) / 100)

suscripciones = [
    Suscripcion("Carlos", 12),
    Familiar("Lucía", 12, 2),
    Anual("Sergio", 12),
    ConAnuncios("Nerea", 12),
]
for i in suscripciones:
    print(f'{i.ficha()}')
    
ingresos_totales = sum(s.precio_mensual() for s in suscripciones)
print(f"Ingresos mensuales totales: {round(ingresos_totales, 2)} €")