from functools import reduce


class Vehiculo:

    def __init__(self, matricula, kilometros):
        self.matricula = matricula
        self.kilometros = kilometros

    def peaje(self):
        return 0.10 * self.kilometros

class Moto(Vehiculo):
    def peaje(self):
            return super().peaje() / 2

class Camion(Vehiculo):
    def __init__(self, matricula, kilometros, ejes):
        super().__init__(matricula, kilometros)
        self.ejes= ejes

    def peaje(self):
        return super().peaje() + 2 * self.ejes
         

vehiculos = [
    Vehiculo("1234-ABC", 100),
    Moto("5678-DEF", 100),
    Camion("9012-GHI", 100, 4),
]

for i in vehiculos:
     print(f'{i.matricula} -> {i.peaje()} €')
total_recaudado = reduce (
     lambda acc, vehiculo: acc + vehiculo.peaje(),
     vehiculos,
     0
)
print(f'Total recaudado: {total_recaudado} €')