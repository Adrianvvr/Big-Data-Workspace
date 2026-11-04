# 1. Por qué cada línea de la salida original es incorrecta:
# - Líneas 1 y 2 (Mismos miembros en ambos equipos): 'miembros' era un atributo de clase (lista compartida). 
#   Al hacer self.miembros.append(), se añadían las personas a la misma lista global para todos los equipos.
# - Línea 3 ("0 0"): Los contadores globales de la empresa nunca se actualizaron porque las operaciones '+=' 
#   sobre 'self' crearon copias locales (atributos de instancia) en lugar de modificar los atributos de clase.
# - Línea 4 ("True"): Al ser 'miembros' un atributo de clase, las propiedades 'miembros' de ambas 
#   instancias apuntaban exactamente al mismo objeto en memoria.
#
# 2. Por qué vars(datos) contenía 'equipos_creados' y 'horas_empresa':
# - La sintaxis 'self.equipos_creados += 1' se expande a 'self.equipos_creados = self.equipos_creados + 1'. 
#   Python lee el valor del atributo de clase (0), le suma 1, y la asignación (=) final crea un nuevo 
#   atributo de instancia en ese objeto específico. Esto hace sombra (shadowing) a la variable de clase 
#   y provoca que aparezcan en el diccionario interno del objeto devuelto por vars().


class EquipoProyecto:
    equipos_creados = 0
    horas_empresa = 0

    def __init__(self, nombre):
        self.nombre = nombre
        self.horas = 0
        EquipoProyecto.equipos_creados += 1
        self.miembros = []
        EquipoProyecto.horas_empresa += self.horas_empresa


    def incorporar(self, persona, horas):
        self.miembros.append(persona)
        self.horas += horas
        EquipoProyecto.horas_empresa += horas

    def __str__(self):
        return f"{self.nombre}:{self.miembros} ·{self.horas} h"


datos = EquipoProyecto("Data Lake")
ml = EquipoProyecto("Churn ML")
datos.incorporar("Ana", 120)
datos.incorporar("Luis", 80)
ml.incorporar("Sara", 60)
print(datos)
print(ml)
print(EquipoProyecto.equipos_creados, EquipoProyecto.horas_empresa)
print(datos.miembros is ml.miembros)
print(vars(datos))