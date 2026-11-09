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
