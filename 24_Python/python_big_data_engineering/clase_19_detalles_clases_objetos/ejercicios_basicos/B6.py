class PesoEnvio:
    def __init__(self, gramos:int):
        self.gramos = max(0, int(gramos))



    def __add__(self, otro):
        if isinstance(otro, PesoEnvio):
            return PesoEnvio(self.gramos + otro.gramos)
        return NotImplemented

    def __eq__(self, otro):
        if isinstance(otro, PesoEnvio):
            return self.gramos == otro.gramos
        return False


    def __lt__(self, otro):
        if isinstance(otro, PesoEnvio):
            return self.gramos < otro.gramos
        return NotImplemented

    def __str__(self):
        if self.gramos >= 1000:
            return f"{self.gramos / 1000:.2f} kg"
        return f"{self.gramos} g"

    def __repr__(self):
        return f"PesoEnvio({self.gramos})"



paquetes = [
    PesoEnvio(850),
    PesoEnvio(1250),
    PesoEnvio(400),
    PesoEnvio(-30),
    PesoEnvio(2300),
]

print(paquetes[0] + paquetes[2])
print(paquetes[0] + paquetes[1])

pale = PesoEnvio(0)
for p in paquetes:
    pale = pale + p
print("Palé:", pale)

print(sorted(paquetes))
print("Más pesado:", max(paquetes))
print(PesoEnvio(1250) == paquetes[1], PesoEnvio(1250) is paquetes[1])
