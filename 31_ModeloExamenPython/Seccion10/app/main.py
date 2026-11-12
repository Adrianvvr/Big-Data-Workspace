# Importamos todas las funciones usando rutas absolutas desde el paquete raíz
from asistente.comunicacion.despedidas.adios import decir_adios
from asistente.comunicacion.saludos.hola import decir_hola
from asistente.sistema.config.preferencias import obtener_idioma
from asistente.sistema.info.datos import obtener_version
from asistente.utilidades.calculos.mates import sumar
from asistente.utilidades.textos.cadenas import a_mayusculas


def main():
    print("=== INICIANDO ASISTENTE ===")
    
    # 3. Uso del paquete SISTEMA
    print(f"Sistema: {obtener_version()} | Idioma: {obtener_idioma()}")
    print("-" * 30)
    
    # 1. Uso del paquete COMUNICACION
    print(decir_hola("Adrián"))
    
    # 2. Uso del paquete UTILIDADES
    resultado_suma = sumar(10, 15)
    texto_formateado = a_mayusculas("esto era minúscula")
    
    print(f"Cálculo rápido: 10 + 15 = {resultado_suma}")
    print(f"Texto transformado: {texto_formateado}")
    
    print("-" * 30)
    print(decir_adios("Adrián"))
    print("=== FIN ===")

if __name__ == "__main__":
    main()