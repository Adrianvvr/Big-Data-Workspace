"""Recepción del paquete ETL."""

# Traemos las funciones clave y la constante del archivo de salida
from .carga import exportar_csv
from .config import ARCHIVO_SALIDA
from .orquestador import ejecutar_pipeline

__version__ = "1.0.0"

# __all__ define qué se exporta cuando alguien hace: from etl import *
__all__ = ["ejecutar_pipeline", "exportar_csv", "ARCHIVO_SALIDA"]  # noqa: RUF022
