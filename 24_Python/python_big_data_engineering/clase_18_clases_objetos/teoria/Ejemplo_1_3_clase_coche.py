class Coche:
    total_coches = 0  # Variable de clase

    def __init__(self, marca):
        self.marca = marca  # Variable de instancia
        Coche.total_coches += 1  # Incrementa la variable de clase

# Creando instancias
coche1 = Coche("Toyota")
coche2 = Coche("Honda")

# Accediendo a la variable de clase
print(Coche.total_coches)  # Salida: 2
