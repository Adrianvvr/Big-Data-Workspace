precios = [8.50, 12.00, 3.20, 45.90, 19.99, 7.00]

precios_iva = [round(precio + (precio * (21 / 100)), 2) for precio in precios if precio > 10]
print(precios_iva)