class Envio:
    def __init__(self, envio_id, destino, peso):
        self.envio_id = envio_id
        self.destino = destino
        self.peso = peso

    def calcular_coste(self):
        return self.peso * 2

    def mostrar_informacion(self):
         return f'ID: {self.envio_id} | Destino: {self.destino} | Peso: {self.peso}'

class EnvioNacional(Envio):
    def calcular_coste(self):
            return super().calcular_coste() + 3

class EnvioInternacional(Envio):
    def calcular_coste(self):
            return super().calcular_coste() + 15

class EnvioUrgente(Envio):
    def calcular_coste(self):
            return (super().calcular_coste()) * 1.5

# Ejecuta este bloque después de definir las cuatro clases.
envios = [
    EnvioNacional("E01", "Madrid", 2),
    EnvioInternacional("E02", "París", 3),
    EnvioUrgente("E03", "Sevilla", 4),
    EnvioNacional("E04", "Valencia", 5),
    EnvioInternacional("E05", "Roma", 1),
    EnvioUrgente("E06", "Bilbao", 2),
    EnvioNacional("E07", "Málaga", 1),
]

for envio in envios:
     print(f'ID: {envio.envio_id} | Coste: {float(envio.calcular_coste())}')
#Ejecuta versiones diferentes porque debido al poliformismo, ejecuta el método de una clase u otra según de que clase sea el objeto.

envios_caros = [envio.envio_id for envio in envios if envio.calcular_coste() >= 12]
print(envios_caros)

tipos_envio = {type(objeto).__name__ for objeto in envios}
print(tipos_envio)

costes_por_envio = {envio.envio_id: envio.calcular_coste() for envio in envios}
print(costes_por_envio)

def aplicar_operacion(funcion, valor):
    return funcion(valor)

def redondear_euros(importe):
     return round(importe, 2)

print(aplicar_operacion(redondear_euros, 12.345))

def crear_descuento(porcentaje):
    def descontar(importe):
        return importe - ((importe * porcentaje) / 100)
    return descontar
descontar_10 = crear_descuento(10)
print(descontar_10(100))  


descontar_10 = crear_descuento(10)
costes_con_descuento = {
    envio.envio_id: aplicar_operacion(
        redondear_euros,
        aplicar_operacion(descontar_10, envio.calcular_coste()),
    )
    for envio in envios
    if envio.calcular_coste() >= 12
}

print(costes_con_descuento)