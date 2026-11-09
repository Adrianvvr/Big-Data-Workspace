from functools import reduce

ejecuciones = [
    {"pipeline": "ventas", "duracion_min": 18, "registros": 12000, "estado": "ok"},
    {"pipeline": "clientes", "duracion_min": 32, "registros": 8000, "estado": "ok"},
    {"pipeline": "inventario", "duracion_min": 12, "registros": 0, "estado": "error"},
    {"pipeline": "facturas", "duracion_min": 45, "registros": 15000, "estado": "ok"},
    {"pipeline": "devoluciones", "duracion_min": 26, "registros": 4000, "estado": "ok"},
    {"pipeline": "proveedores", "duracion_min": 15, "registros": 0, "estado": "error"},
]

ejecuciones_exitosas = list(
    filter(
        lambda ejecucion: ejecucion["estado"] == "ok",
        ejecuciones
    )
)
print(f'Ejecuciones exitosas: {ejecuciones_exitosas}')

ejecuciones_lentas = list(
    filter(
        lambda ejecucion: ejecucion["duracion_min"] > 25,
        ejecuciones_exitosas
    )
)
print(f'Ejecuciones lentas: {ejecuciones_lentas}')

ejecuciones_detalle = list(  # noqa: C417
    map(
        lambda ejecucion:{
            "pipeline": ejecucion["pipeline"],
            "duracion_min": ejecucion["duracion_min"],
            "duracion_seg": round(ejecucion["duracion_min"] / 60, 2),
            "registros": ejecucion["registros"]
            },
        ejecuciones
    )
)
print(f'Lista transformada: {ejecuciones_detalle}')

total_registros_procesados = reduce(
    lambda acc, ejecucion: acc + ejecucion["registros"],
    ejecuciones_exitosas,
    0
)
print(f'Total registros procesados = {total_registros_procesados}')

total_tiempo = reduce(
    lambda acc, ejecucion: acc + ejecucion["duracion_min"],
    ejecuciones_exitosas,
    0
)
print(f'Total tiempo procesamiento = {total_tiempo}')

pipelines_ordenados = sorted(ejecuciones_exitosas, key=lambda x: x['duracion_min'], reverse=True)
print(f'Pipelines exitosos ordenados: {pipelines_ordenados}')