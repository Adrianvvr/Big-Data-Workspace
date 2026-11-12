from .config import ESTADO_ANULADA
from .modelos import Reserva


def parsear(linea):
    return [campo.strip() for campo in linea.split(",")]

def es_valida(campos):
    if len(campos) != 7:
        return False
    try:
        int(campos[4])    
        float(campos[5])  
        return True       
    except ValueError:
        return False      

def a_reserva(campos):
    id_reserva, cliente, hotel, tipo, noches, precio_noche, estado = campos
    return Reserva(
        id_reserva=id_reserva,
        cliente=cliente.title(),
        hotel=hotel.title(),
        tipo=tipo.lower(),
        noches=int(noches),
        precio_noche=float(precio_noche),
        estado=estado.lower()
    )

def transformar(lineas):
    registros = list(map(parsear, lineas))
    
    errores = [r[0] for r in registros if not es_valida(r)]
    
    todas_las_reservas = [a_reserva(r) for r in registros if es_valida(r)]
    
    anuladas = [r.id_reserva for r in todas_las_reservas if r.estado == ESTADO_ANULADA]
    
    activas = list(filter(lambda r: r.estado != ESTADO_ANULADA, todas_las_reservas))
    
    return activas, errores, anuladas