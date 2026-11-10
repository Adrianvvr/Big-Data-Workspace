carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]
from functools import reduce

recaudacion_total = reduce(
    lambda acc, carrera: acc + carrera["importe"],
    carreras,
    0
)
print(f'Recaudación total: {recaudacion_total}')

carrera_mas_larga = reduce(
        lambda acc, carrera: acc if acc[0] > carrera[0] else carrera,
        map(lambda c: (c["km"], c["pasajero"]), carreras)  # noqa: C417
)[1]

print(f'Carrera más larga: {carrera_mas_larga}')

km_pagados_tarjeta = reduce(
    lambda acc, carrera: acc + carrera["km"],
    filter(
        lambda carrera: carrera["tarjeta"],
        carreras
    ),
    0
)
print(f'Km pagados con tarjeta: {km_pagados_tarjeta}')