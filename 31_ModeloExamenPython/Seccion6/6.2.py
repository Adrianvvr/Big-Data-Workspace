class ListaReproduccion:

    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    def __len__(self):
        return len(self.canciones)

    def __contains__(self, item):
        return  item in self.canciones

    def __iadd__(self, cancion):
        self.canciones.append(cancion)
        return self
    
    def __str__(self):
        return f"{self.nombre} ({len(self)} canciones)"

    
viaje = ListaReproduccion("Viaje")
viaje += "Canción A"
viaje += "Canción B"
viaje += "Canción C"

print(viaje)
print(len(viaje))
print("Canción B" in viaje)
print("Canción Z" in viaje)