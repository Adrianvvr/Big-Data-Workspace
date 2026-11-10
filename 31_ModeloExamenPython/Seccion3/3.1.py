carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

con_suplemento = lambda importe: importe + 2.5

es_larga = lambda kilometros : kilometros >= 10

carreras_ordenadas = sorted(carreras, key = lambda c: c["km"], reverse=True)
nombres_pasajeros = [c["pasajero"] for c in carreras_ordenadas]

print(con_suplemento(18.5))
print(es_larga(7.2))
print(nombres_pasajeros)