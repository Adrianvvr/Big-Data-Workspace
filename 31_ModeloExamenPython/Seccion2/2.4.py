butacas_libres = {"Sala 1": 0, "Sala 2": 34, "Sala 3": 6, "Sala 4": 0, "Sala 5": 120}
salas_completas = [nombre for nombre,_ in butacas_libres.items() if butacas_libres[nombre] == 0]
print(salas_completas)

estado_salas = {sala: "COMPLETA" if numero == 0 else "ÚLTIMAS PLAZAS" if numero < 10 else "DISPONIBLE" for sala, numero in butacas_libres.items()}
print(estado_salas)

porcentaje_ocupacion = {sala: round(((150 - numero)/ 150) * 100, 1) for sala, numero in butacas_libres.items() if numero > 0}
print(porcentaje_ocupacion)