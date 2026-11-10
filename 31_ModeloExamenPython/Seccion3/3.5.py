carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

def transformar_importes(carreras, operacion):
    return [operacion(carrera["importe"]) for carrera in carreras]
    
def a_dolares(x):
    return round(x * 1.08, 2)
print(transformar_importes(carreras, a_dolares))

añadir_propina = lambda x : round(x + ((x * 10) / 100), 2)
print(transformar_importes(carreras, añadir_propina))