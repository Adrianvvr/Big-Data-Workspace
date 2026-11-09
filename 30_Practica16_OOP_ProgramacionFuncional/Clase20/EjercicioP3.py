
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
