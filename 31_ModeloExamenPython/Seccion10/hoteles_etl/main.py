"""Punto de entrada del pipeline de hoteles."""

# Importamos solo del paquete, nunca de los internos
from etl import ejecutar_pipeline, exportar_csv, ARCHIVO_SALIDA

# Los datos en bruto simulan lo que llegaría de una API o base de datos
DATOS = """id,cliente,hotel,tipo,noches,precio_noche,estado
R001, Carmen Vidal ,costa azul,socio,3,95.00,confirmada
R002,Andrés Molina,SIERRA NEVADA,general,2,120.00,anulada
R003,Lucía Ferrer,Costa Azul,general,5,95.00,confirmada
R004,Raúl Ortega,centro histórico,socio,,80.00,confirmada
R005,Nuria Campos,Sierra Nevada,general,4,120.00,check-out
R006,Tomás Reyes,centro histórico,general,1,8O.00,confirmada
R007,Irene Navarro,Centro Histórico,socio,2,80.00,confirmada
R008,Óscar Prieto,sierra nevada,socio,3,120.00,ANULADA
R009,Paula Serrano,Sierra Nevada,general,2,135.50,confirmada"""

def mostrar_informe(resultado):
    # Imprimimos los contadores
    print("Reservas leídas:", resultado["leidas"])
    print("Reservas con errores:", resultado["errores"])
    print("Reservas anuladas:", resultado["anuladas"])
    # len(resultado["informe"]) funciona gracias al método __len__ que creamos en carga.py
    print("Reservas válidas:", len(resultado["informe"]))
    
    print("Informe de ingresos por hotel:")
    informe = resultado["informe"]
    
    # Recorremos el diccionario que devuelve por_hotel()
    for hotel, (noches, ingresos) in informe.por_hotel().items():
        media = ingresos / noches
        # Formateo clavado a la salida original del notebook
        print(f"  {hotel:<17}{noches:>3} noches {ingresos:>9.2f} €   media/noche {media:>7.2f} €")
        
    # Totales
    total_noches, total_ingresos = informe.total()
    print(f"  {'TOTAL':<17}{total_noches:>3} noches {total_ingresos:>9.2f} €")

def main():
    # 1. Ejecutamos todo el pipeline
    resultado = ejecutar_pipeline(DATOS)
    
    # 2. Mostramos por pantalla
    mostrar_informe(resultado)
    
    # 3. Guardamos el CSV
    exportar_csv(resultado["informe"], ARCHIVO_SALIDA)
    print(f"Informe guardado en {ARCHIVO_SALIDA}")

if __name__ == "__main__":
    main()