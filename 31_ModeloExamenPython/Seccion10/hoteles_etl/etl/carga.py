"""Carga: clase InformeHoteles + exportar a CSV."""

class InformeHoteles:
    def __init__(self):
        # Esta lista guardará los objetos Reserva que pasaron el filtro
        self._reservas = []

    def cargar(self, reservas):
        # Extendemos nuestra lista interna con las reservas válidas
        self._reservas.extend(reservas)

    def __len__(self):
        # Permite hacer un len(informe) en el orquestador o en el main
        return len(self._reservas)

    def por_hotel(self):
        # Usamos la misma lógica del notebook, pero sacando los datos del objeto
        ingresos_temp = {}
        noches_temp = {}
        
        for r in self._reservas:
            # En vez de r[2] usamos r.hotel, y en vez de r[4] usamos r.noches
            ingresos_temp[r.hotel] = round(ingresos_temp.get(r.hotel, 0) + r.importe_total, 2)
            noches_temp[r.hotel] = noches_temp.get(r.hotel, 0) + r.noches
            
        # El enunciado pide devolver un diccionario en formato {hotel: (noches, ingresos)}
        diccionario_unido = {}
        for hotel in ingresos_temp:  # noqa: PLC0206
            diccionario_unido[hotel] = (noches_temp[hotel], ingresos_temp[hotel])
            
        # Ordenamos de mayor a menor ingreso. 
        # item[1] es la tupla (noches, ingresos), así que item[1][1] es el ingreso.
        ordenado = dict(sorted(diccionario_unido.items(), key=lambda item: item[1][1], reverse=True))
        
        return ordenado

    def total(self):
        # Una pequeña ayuda extra para no repetir código luego
        total_noches = sum(r.noches for r in self._reservas)
        total_ingresos = round(sum(r.importe_total for r in self._reservas), 2)
        return total_noches, total_ingresos


def exportar_csv(informe, ruta):
    # Ya no dependemos de variables globales, le pasamos el objeto 'informe'
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("hotel,noches,ingresos\n")
        # .items() nos dará el nombre del hotel y la tupla (noches, ingresos)
        for hotel, (noches, ingresos) in informe.por_hotel().items():  # noqa: FURB122
            f.write(f"{hotel},{noches},{ingresos}\n")