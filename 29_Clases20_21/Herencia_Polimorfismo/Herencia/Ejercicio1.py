class Vehiculo:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

class Coche(Vehiculo):
    puertas = 0
    
    def __str__(self):
        return f"MARCA\t\t {self.marca}\n" \
               f"MODELO\t\t {self.modelo}\n" \
               f"COLOR\t\t {self.color}\n" \
               f"PUERTAS\t\t {self.puertas}\n"

class Moto(Vehiculo):
    cilindrada = ""
    
    def __str__(self):
        return f"MARCA\t\t {self.marca}\n" \
               f"MODELO\t\t {self.modelo}\n" \
               f"COLOR\t\t {self.color}\n" \
               f"CILINDRADA\t {self.cilindrada}\n"

class Camion(Vehiculo):
    carga_maxima = ""
    
    def __str__(self):
        return f"MARCA\t\t {self.marca}\n" \
               f"MODELO\t\t {self.modelo}\n" \
               f"COLOR\t\t {self.color}\n" \
               f"CARGA MÁXIMA\t {self.carga_maxima}\n"

coche = Coche("Toyota", "Corolla", "Rojo")
coche.puertas = 4
print(coche)

moto = Moto("Yamaha", "MT-07", "Negro")
moto.cilindrada = "689 cc"
print(moto)

camion = Camion("Volvo", "FH16", "Blanco")
camion.carga_maxima = "20 toneladas"
print(camion)