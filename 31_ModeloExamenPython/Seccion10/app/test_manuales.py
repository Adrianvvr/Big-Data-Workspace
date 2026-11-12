"""Pruebas manuales para comprobar los módulos del asistente por separado."""

from asistente.comunicacion.saludos.hola import decir_hola
from asistente.sistema.info.datos import obtener_version
from asistente.utilidades.calculos.mates import sumar


def ejecutar_pruebas():
    print("--- INICIANDO PRUEBAS MANUALES ---")
    
    # Prueba 1: Módulo de saludos
    resultado_saludo = decir_hola("Tester")
    print(f"Prueba Saludo: {resultado_saludo} (Esperado: ¡Hola, Tester! Bienvenido.)")
    
    # Prueba 2: Módulo de matemáticas
    resultado_suma = sumar(50, 25)
    print(f"Prueba Suma: {resultado_suma} (Esperado: 75)")
    
    # Prueba 3: Módulo de sistema
    resultado_version = obtener_version()
    print(f"Prueba Versión: {resultado_version} (Esperado: v1.0.0)")
    
    print("--- PRUEBAS FINALIZADAS ---")

if __name__ == "__main__":
    ejecutar_pruebas()