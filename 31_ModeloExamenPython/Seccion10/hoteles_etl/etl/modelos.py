from .config import DESCUENTO_SOCIO, TASA_TURISTICA, TIPO_SOCIO


class Reserva:
    def __init__(self,id_reserva, cliente, hotel, tipo, noches, precio_noche, estado):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.hotel = hotel
        self.tipo = tipo
        self.noches = noches
        self.precio_noche = precio_noche
        self.estado = estado

    @property
    def es_socio(self):
        return self.tipo == TIPO_SOCIO

    @property
    def importe_total(self):
        precio_base = self.noches * self.precio_noche
        if self.es_socio:
            return round(precio_base * DESCUENTO_SOCIO + self.noches * TASA_TURISTICA, 2)
        return round(precio_base + self.noches * TASA_TURISTICA, 2)

    def __repr__(self):
        return f"Reserva({self.id_reserva}, {self.cliente}, {self.hotel}, {self.importe_total} €)"