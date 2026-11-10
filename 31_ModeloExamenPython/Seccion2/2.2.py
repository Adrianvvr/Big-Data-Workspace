pesos = [0.5, 3.2, 12.0, 1.1, 25.4, 7.8]

clasificacion_pesos = ['LIGERO' if peso < 5 else "PESADO" for peso in pesos]
pesados = clasificacion_pesos.count("PESADO")
print(clasificacion_pesos)
print(f"Paquetes pesados: {pesados}")