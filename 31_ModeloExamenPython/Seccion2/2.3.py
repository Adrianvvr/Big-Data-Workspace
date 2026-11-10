ciudades = ["Madrid", " madrid", "SEVILLA", "Valencia ", "sevilla", "Bilbao", "MADRID"]

ciudades_unicas = sorted({ciudad.strip().title() for ciudad in ciudades})
print(ciudades_unicas)
print(f'Ciudades distintas: {len(ciudades_unicas)}')