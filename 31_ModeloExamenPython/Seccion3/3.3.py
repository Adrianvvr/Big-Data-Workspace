carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

pagos_efectivo = list(  # noqa: C417
    map(
    lambda carrera: carrera["pasajero"],
    filter(
        lambda carrera: carrera["tarjeta"] == False,
        carreras
    )            
    )
)

print(pagos_efectivo)

carreras_tarjeta_mas_de_10km = list(  # noqa: C417
    map(
        lambda carrera: carrera["id"],
        filter(
            lambda carrera: carrera["tarjeta"] and carrera["km"] >= 10,
            carreras
        )
    )
)
print(carreras_tarjeta_mas_de_10km)