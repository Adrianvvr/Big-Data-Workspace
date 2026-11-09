# Clase 20

## Ejercicio 1
Tomando como referencia el ejemplo anterior crear una Superclase llamada Vehículo con sus respectivos atributos comunes. Luego crear al menos tres subclases (con sus atributos adicionales) del tipo: Coche, Moto, Camión, Autobús. Crear por lo menos un objeto de cada subclase y muestra en pantalla los resultados.
```python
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
```

## Ejercicio P1. Sistema de gestión de empleados
Una empresa tecnológica necesita desarrollar un programa para gestionar la información de sus empleados. Actualmente cuenta con tres tipos de trabajadores: desarrolladores, analistas de datos y administradores de sistemas.
```python
class Empleado:

    def __init__(self, id_empleado, nombre, salario_base, departamento):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self. departamento = departamento

    def mostrar_informacion(self):
        print(f"ID: {self.id_empleado} | Nombre: {self.nombre}")
        print(
        f"Departamento: {self.departamento} | Salario Base:"
        f" {self.salario_base} €"
        )

class Desarrollador(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, lenguaje_principal, nivel):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.lenguaje_principal = lenguaje_principal
        self.nivel = nivel

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Rol: Desarrollador ({self.nivel})")
        print(f"Lenguaje Principal: {self.lenguaje_principal}")

class AnalistaDatos(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, herramienta_bi, especialidad):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.herramienta_bi = herramienta_bi
        self.especialidad = especialidad

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Rol: Analista de Datos")
        print(
            f"Herramienta BI: {self.herramienta_bi} | Especialidad:"
            f" {self.especialidad}"
    )

class AdministradorSistemas(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, sistema_operativo, certificacion):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.sistema_operativo = sistema_operativo
        self.certificacion = certificacion

    def mostrar_informacion(self) -> None:
        super().mostrar_informacion()
        print("Rol: Administrador de Sistemas")
        print(
            f"SO Principal: {self.sistema_operativo} | Certificación:"
            f" {self.certificacion}"
        )




dev1 = Desarrollador(
    "DEV-01", "Lucía Santos", 38000.0, "Ingeniería", "Python", "Senior"
)
dev2 = Desarrollador(
    "DEV-02", "Carlos Vera", 28000.0, "Ingeniería", "TypeScript", "Junior"
)

analista1 = AnalistaDatos(
    "DAT-01",
    "Elena Morales",
    35000.0,
    "Business Intelligence",
    "Power BI",
    "Finanzas",
)
analista2 = AnalistaDatos(
    "DAT-02",
    "Javier Ruiz",
    42000.0,
    "Business Intelligence",
    "Tableau",
    "Machine Learning",
)

sysadmin1 = AdministradorSistemas(
    "SYS-01",
    "Marcos Gil",
    36000.0,
    "Infraestructura",
    "Linux / Debian",
    "RHCE",
)
sysadmin2 = AdministradorSistemas(
    "SYS-02",
    "Sara Ortega",
    40000.0,
    "Infraestructura",
    "Windows Server / Azure",
    "AZ-104",
)

empleados = [dev1, dev2, analista1, analista2, sysadmin1, sysadmin2]

print("=== REGISTRO GENERAL DE EMPLEADOS ===")
for empleado in empleados:
  empleado.mostrar_informacion()
  print("-" * 40)
```

## Ejercicio P2. Refactorización de un sistema de dispositivos IoT
Una empresa especializada en soluciones de *Smart Agriculture* ha desarrollado un programa para gestionar los dispositivos IoT instalados en diferentes explotaciones agrícolas.

El programa funciona, pero presenta un problema de diseño: **todos los tipos de sensores se representan mediante una única clase**, que contiene atributos que no corresponden a todos los dispositivos.

Tu tarea consiste en **refactorizar el código utilizando herencia**, creando una superclase y cuatro clases hijas.
```python
class DispositivoIoT:
    def __init__(self, device_id, nombre, ubicacion, valor, unidad):
        self.device_id = device_id
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.valor = valor
        self.unidad = unidad

    def mostrar_informacion(self):
        print("ID:", self.device_id)
        print("Nombre:", self.nombre)
        print("Ubicación:", self.ubicacion)
        print("Valor:", self.valor, self.unidad)


class SensorHumedad(DispositivoIoT):
    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 profundidad, calibracion):
        super().__init__(device_id, nombre, ubicacion, valor, unidad)
        self.profundidad = profundidad
        self.calibracion = calibracion

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Profundidad:", self.profundidad, "cm")
        print("Calibración:", self.calibracion)


class SensorTemperatura(DispositivoIoT):
    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 altitud, precision):
        super().__init__(device_id, nombre, ubicacion, valor, unidad)
        self.altitud = altitud
        self.precision = precision

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Altitud:", self.altitud, "m")
        print("Precisión:", self.precision, self.unidad)


class SensorViento(DispositivoIoT):
    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 orientacion, velocidad_maxima):
        super().__init__(device_id, nombre, ubicacion, valor, unidad)
        self.orientacion = orientacion
        self.velocidad_maxima = velocidad_maxima

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Orientación:", self.orientacion)
        print("Velocidad máxima:", self.velocidad_maxima, self.unidad)


class SensorTanque(DispositivoIoT):
    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 capacidad, nivel_bateria):
        super().__init__(device_id, nombre, ubicacion, valor, unidad)
        self.capacidad = capacidad
        self.nivel_bateria = nivel_bateria

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Capacidad:", self.capacidad, "L")
        print("Nivel de batería:", self.nivel_bateria, "%")


sensor1 = SensorHumedad(
    "DEV001", "Sensor de suelo", "Parcela A", 45, "%",
    30, "Automática"
)
sensor2 = SensorHumedad(
    "DEV005", "Sensor de humedad 2", "Parcela B", 52, "%",
    20, "Manual"
)

sensor3 = SensorTemperatura(
    "DEV002", "Sensor ambiental", "Parcela B", 26, "°C",
    650, 0.5
)
sensor4 = SensorTemperatura(
    "DEV006", "Sensor térmico", "Parcela C", 23, "°C",
    720, 0.3
)

sensor5 = SensorViento(
    "DEV003", "Anemómetro", "Parcela C", 18, "km/h",
    "Norte", 80
)
sensor6 = SensorViento(
    "DEV007", "Anemómetro 2", "Parcela D", 12, "km/h",
    "Este", 70
)

sensor7 = SensorTanque(
    "DEV004", "Tanque principal", "Parcela A", 75, "%",
    5000, 90
)
sensor8 = SensorTanque(
    "DEV008", "Tanque secundario", "Parcela B", 60, "%",
    3000, 85
)

dispositivos = [
    sensor1, sensor2, sensor3, sensor4,
    sensor5, sensor6, sensor7, sensor8
]

for dispositivo in dispositivos:
    dispositivo.mostrar_informacion()

    if isinstance(dispositivo, SensorHumedad):
        print("Categoría: Sensor de humedad")
    elif isinstance(dispositivo, SensorTemperatura):
        print("Categoría: Sensor de temperatura")
    elif isinstance(dispositivo, SensorViento):
        print("Categoría: Sensor de viento")
    elif isinstance(dispositivo, SensorTanque):
        print("Categoría: Sensor de tanque")

    print("Atributos del objeto:", vars(dispositivo))
    print("-" * 40)
```

## Ejercicio P3. Gestión de recursos de un laboratorio de Big Data
Un centro de formación tecnológica necesita desarrollar una aplicación para gestionar los recursos informáticos utilizados en sus laboratorios de Big Data e Inteligencia Artificial.

El laboratorio dispone de ordenadores, servidores y dispositivos de procesamiento Edge AI.

Debes implementar un sistema basado en herencia para organizar estos recursos, consultar su información y calcular su consumo eléctrico.
```python

class RecursoComputacional:
    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso):
        self.id_recurso = id_recurso
        self.nombre = nombre
        self.fabricante = fabricante
        self.potencia_w = potencia_w
        self.horas_uso = horas_uso

    def mostrar_informacion(self):
        print("Recurso:", self.id_recurso)
        print("Nombre:", self.nombre)
        print("Fabricante:", self.fabricante)
        print("Potencia:", self.potencia_w, "W")
        print("Horas de uso:", self.horas_uso)

    def calcular_consumo(self):
        return (self.potencia_w * self.horas_uso) / 1000


class Ordenador(RecursoComputacional):
    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso,
                 procesador, ram_gb, sistema_operativo):
        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)
        self.procesador = procesador
        self.ram_gb = ram_gb
        self.sistema_operativo = sistema_operativo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Tipo: Ordenador")
        print("Procesador:", self.procesador)
        print("RAM:", self.ram_gb, "GB")
        print("Sistema operativo:", self.sistema_operativo)


class Servidor(RecursoComputacional):
    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso,
                 num_cpu, ram_gb, almacenamiento_tb):
        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)
        self.num_cpu = num_cpu
        self.ram_gb = ram_gb
        self.almacenamiento_tb = almacenamiento_tb

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Tipo: Servidor")
        print("Número de CPU:", self.num_cpu)
        print("RAM:", self.ram_gb, "GB")
        print("Almacenamiento:", self.almacenamiento_tb, "TB")


class DispositivoEdge(RecursoComputacional):
    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso,
                 modelo_gpu, memoria_gpu_gb, tipo_inferencia):
        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)
        self.modelo_gpu = modelo_gpu
        self.memoria_gpu_gb = memoria_gpu_gb
        self.tipo_inferencia = tipo_inferencia

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Tipo: Dispositivo Edge")
        print("Modelo GPU:", self.modelo_gpu)
        print("Memoria GPU:", self.memoria_gpu_gb, "GB")
        print("Tipo de inferencia:", self.tipo_inferencia)



pc1 = Ordenador(
    "PC-01", "Ordenador de desarrollo", "Dell", 250, 50,
    "Intel Core i7", 32, "Windows 11"
)

pc2 = Ordenador(
    "PC-02", "Ordenador de análisis", "HP", 300, 40,
    "AMD Ryzen 7", 64, "Ubuntu"
)

srv1 = Servidor(
    "SRV-01", "Servidor principal", "HPE", 1000, 42,
    2, 128, 4
)

srv2 = Servidor(
    "SRV-02", "Servidor secundario", "Dell", 800, 30,
    2, 64, 8
)

edge1 = DispositivoEdge(
    "EDGE-01", "Edge AI agrícola", "NVIDIA", 150, 60,
    "Jetson Orin Nano", 8, "Tiempo real"
)

edge2 = DispositivoEdge(
    "EDGE-02", "Edge AI industrial", "NVIDIA", 200, 45,
    "Jetson Orin NX", 16, "Batch"
)



recursos = [pc1, pc2, srv1, srv2, edge1, edge2]


print("========== LABORATORIO BIG DATA ==========")

consumo_total = 0

for recurso in recursos:
    recurso.mostrar_informacion()

    consumo = recurso.calcular_consumo()
    print("Consumo acumulado:", consumo, "kWh")

    consumo_total = consumo_total + consumo

    print("-" * 40)



ordenadores = 0
servidores = 0
dispositivos_edge = 0

for recurso in recursos:
    if isinstance(recurso, Ordenador):
        ordenadores += 1
    elif isinstance(recurso, Servidor):
        servidores += 1
    elif isinstance(recurso, DispositivoEdge):
        dispositivos_edge += 1



mayor_consumo = recursos[0]

for recurso in recursos:
    if recurso.calcular_consumo() > mayor_consumo.calcular_consumo():
        mayor_consumo = recurso


print()
print("========== RESUMEN DEL LABORATORIO ==========")

print("Ordenadores:", ordenadores)
print("Servidores:", servidores)
print("Dispositivos Edge:", dispositivos_edge)

print("Consumo total:", consumo_total, "kWh")

print("Dispositivo de mayor consumo:", mayor_consumo.id_recurso)
print("Consumo máximo:", mayor_consumo.calcular_consumo(), "kWh")
```

## Ejercicio 2
Crea 2 ejemplos de polimorfismo mediante duck typing.
```python
class Perro:
    def hacer_sonido(self):
        print("Guau")


class Gato:
    def hacer_sonido(self):
        print("Miau")


class Vaca:
    def hacer_sonido(self):
        print("Muuu")


def escuchar(animal):
    animal.hacer_sonido()


perro = Perro()
gato = Gato()
vaca = Vaca()

escuchar(perro)
escuchar(gato)
escuchar(vaca)


class MP3:
    def reproducir(self):
        print("Reproduciendo música")


class Video:
    def reproducir(self):
        print("Reproduciendo vídeo")


class Podcast:
    def reproducir(self):
        print("Reproduciendo podcast")


def reproducir_contenido(contenido):
    contenido.reproducir()


mp3 = MP3()
video = Video()
podcast = Podcast()

reproducir_contenido(mp3)
reproducir_contenido(video)
reproducir_contenido(podcast)
```

## Ejercicio P4: Polimorfismo en un sistema de procesamiento de datos
Una empresa de Ingeniería de Datos necesita desarrollar una aplicación que permita procesar archivos procedentes de diferentes fuentes.

Actualmente, la empresa trabaja con tres formatos de archivos: **CSV, JSON y TXT**.

Cada tipo de archivo requiere un procesamiento diferente, pero todos deben permitir ejecutar una misma acción: `procesar()`.

Debes desarrollar una solución utilizando **programación orientada a objetos, herencia simple y polimorfismo**, sin utilizar `super()` ni herencia múltiple.
```python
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
```
### Preguntas Ejercicio P4
1. ¿Qué métodos heredan las clases hijas de `ArchivoDatos`?<br>
Heredan todos sus métodos: el constructor __init__(), mostrar_informacion() y procesar(). (Aunque luego cada hija decida cambiar el comportamiento de procesar(), originalmente lo heredan de la clase padre).<br>
2. ¿Por qué las subclases sobrescriben el método `procesar()`?<br>
Porque cada tipo de archivo funciona de forma diferente. Leer las comas de un CSV no tiene nada que ver con leer las llaves de un JSON o las etiquetas de un XML. Sobrescribiéndolo, cada subclase adapta ese método para hacer exactamente lo que necesita su tipo de archivo.<br>
3. ¿Dónde se aplica exactamente el polimorfismo en este ejercicio?<br>
Se aplica en la función ejecutar_procesamiento(archivo) y dentro del bucle for. Cuando escribes archivo.procesar(), estás usando la misma instrucción para todos, pero Python es lo bastante listo para ejecutar la versión correcta del método dependiendo de si el objeto que pasa por ahí es un CSV, un TXT o un JSON.<br>
4. ¿Por qué no necesitamos utilizar `if` o `elif` para identificar cada tipo de archivo?<br>
Porque gracias al polimorfismo, el código se vuelve "automático". Como todos los objetos (CSV, JSON, etc.) tienen un método que se llama exactamente igual (procesar()), no hace falta ir preguntando: "¿Eres un CSV? Entonces haz esto. ¿Eres un JSON? Haz lo otro". Simplemente le dices "procesa" y el propio objeto ya sabe lo que tiene que hacer.<br>
5. ¿Qué ventaja ofrece el polimorfismo cuando incorporamos la clase `ArchivoXML`?<br>
La ventaja brutal de que no tienes que tocar el código principal que ya funcionaba. Al añadir la clase ArchivoXML, solo hay que crear la clase y meterla en la lista. No hay que ir a la función ejecutar_procesamiento a añadir un elif tipo == 'xml' para que lo reconociera. Esto hace que el código sea súper fácil de escalar.