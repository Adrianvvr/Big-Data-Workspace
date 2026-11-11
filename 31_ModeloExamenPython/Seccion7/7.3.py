class EquipoOficina:
    def __init__(self, modelo ):
        self.modelo = modelo 

    def encender(self):
        print(f'{self.modelo}: encendido')

    def descripcion(self):
        return f"Equipo: {self.modelo}"

class Impresora(EquipoOficina):

    def imprimir(self, documento):
        print(f'Imprimiendo {documento}')

    def descripcion(self):
        return f"{super().descripcion()} + Impresora"

class Escaner(EquipoOficina):
    def escanear(self, documento):
        print(f'Escaneando {documento}')

    def descripcion(self):
        return f"{super().descripcion()} + Escáner"

class Multifuncion(Impresora, Escaner):

    def fotocopiar(self, documento):
        super().imprimir(documento)
        super().escanear(documento)

    def descripcion(self):
        return f"{super().descripcion()} (Multifunción)"

equipo = Multifuncion("OfiPro 300")
equipo.encender()
equipo.fotocopiar("contrato.pdf")
print(equipo.descripcion())
print([clase.__name__ for clase in Multifuncion.__mro__])