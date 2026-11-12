"""Orquestador: une E, T y L en el orden correcto."""

# Imports relativos dentro del paquete
from .extraccion import leer_lineas
from .transformacion import transformar
from .carga import InformeHoteles

def ejecutar_pipeline(texto):
    # 1. Extracción (E)
    lineas = leer_lineas(texto)
    
    # 2. Transformación (T)
    activas, errores, anuladas = transformar(lineas)
    
    # 3. Carga (L)
    informe = InformeHoteles()
    informe.cargar(activas)
    
    # Devolvemos exactamente el diccionario que pide el enunciado
    return {
        "leidas": len(lineas),
        "errores": errores,
        "anuladas": anuladas,
        "informe": informe
    }