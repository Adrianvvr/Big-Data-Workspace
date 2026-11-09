
class ArchivoDatos:
    def __init__(self, nombre, tamano):
        self.nombre = nombre
        self.tamano = tamano

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Tamaño:", self.tamano, "MB")

    def procesar(self):
        print("Procesamiento genérico de archivo")


class ArchivoCSV(ArchivoDatos):
    def procesar(self):
        print("Procesando archivo CSV:", self.nombre)
        print("Leyendo registros separados por comas...")


class ArchivoJSON(ArchivoDatos):
    def procesar(self):
        print("Procesando archivo JSON:", self.nombre)
        print("Extrayendo propiedades de los objetos JSON...")


class ArchivoTXT(ArchivoDatos):
    def procesar(self):
        print("Procesando archivo TXT:", self.nombre)
        print("Leyendo líneas y realizando limpieza básica...")


class ArchivoXML(ArchivoDatos):
    def procesar(self):
        print("Procesando archivo XML:", self.nombre)
        print("Analizando etiquetas y atributos XML...")


def ejecutar_procesamiento(archivo):
    archivo.mostrar_informacion()
    archivo.procesar()
    print()


archivo1 = ArchivoCSV("ventas.csv", 15)
archivo2 = ArchivoJSON("sensores.json", 8)
archivo3 = ArchivoTXT("logs.txt", 25)
archivo4 = ArchivoXML("configuracion.xml", 12)


archivos = [archivo1, archivo2, archivo3, archivo4]


for archivo in archivos:
    ejecutar_procesamiento(archivo)
