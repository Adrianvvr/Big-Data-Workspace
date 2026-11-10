# Índice

### 1. [Sección 1: Lectura de código](#sección-1-lectura-de-código)
### 2. [Sección 2: Comprehensions](#sección-2-comprehensions)
### 3. [Sección 3: Programación funcional](#sección-3-programación-funcional)
### 4. [Sección 4: Recursión](#sección-4-recursión)
### 5. [Sección 5: Clases y objetos](#sección-5-clases-y-objetos)
### 6. [Sección 6: Sobrecarga de operadores y conversión de tipos](#sección-6-sobrecarga-de-operadores-y-conversión-de-tipos)
### 7. [Sección 7: Herencia, polimorfismo y herencia múltiple](#sección-7-herencia-polimorfismo-y-herencia-múltiple)
### 8. [Sección 8: Refactorización: de código espagueti a clases](#sección-8-refactorización-de-código-espagueti-a-clases)
### 9. [Sección 9: Ejercicio integrador: restaurante de comida a domicilio](#sección-9-ejercicio-integrador-restaurante-de-comida-a-domicilio)
### 10. [Sección 10: Programación Modular](#sección-10-programación-modular)
### 11. [Sección 11: Comprehension de lista de diccionarios](#sección-11-comprehension-de-lista-de-diccionarios)
### 12. [Sección 12: Comparadores y operadores de objetos](#sección-12-comparadores-y-operadores-de-objetos)

---

# Sección 1: Lectura de código:
### Ejercicio 1.1 · El contador de tiendas
```python
class Tienda:
    total_tiendas = 0

    def __init__(self, nombre):
        self.nombre = nombre
        Tienda.total_tiendas += 1

t1 = Tienda("Centro")
t2 = Tienda("Norte")
t1.total_tiendas = 10

print(Tienda.total_tiendas, t1.total_tiendas, t2.total_tiendas)
```
| Variable | Valor |
| :--- | :---: |
| `Tienda.total_tiendas` | 2 |
| `t1.total_tiendas` | 10 |
| `t2.total_tiendas` | 2 |
**Pregunta extra:** ¿por qué `t1` y `t2` no muestran el mismo número?  
No valen lo mismo porque a t1, se le crea un atributo con el mismo nombre de forma dinámica.

### Ejercicio 1.2 · Dos listas que parecen tres
```python
pedidos_a = [101, 102, 103]
pedidos_b = pedidos_a
pedidos_c = pedidos_a[:]

pedidos_b.append(104)
pedidos_c.append(999)

print(pedidos_a)
print(pedidos_b)
print(pedidos_c)
print(pedidos_a is pedidos_b, pedidos_a is pedidos_c, pedidos_a == pedidos_b)
```
| Expresión | Resultado |
|---|---|
| `pedidos_a is pedidos_b` | `True` |
| `pedidos_a is pedidos_c` | `False` |
| `pedidos_a == pedidos_b` | `True` |

### Ejercicio 1.3 · Filtrar o clasificar

```python
valoraciones = [4, 7, 5, 9, 3]

resultado_1 = [v for v in valoraciones if v >= 5]
resultado_2 = ["POSITIVA" if v >= 5 else "NEGATIVA" for v in valoraciones]

print(resultado_1)
print(resultado_2)
```
| Expresión | Resultado |
|---|---|
| `resultado_1` | `[7, 5, 9]` |
| `resultado_2` | `['NEGATIVA', 'POSITIVA', 'POSITIVA', 'POSITIVA', 'NEGATIVA']` |
**Pregunta extra:** ¿por qué el `if` está en una posición distinta en cada comprehension?  
Porque en la prmera actúa como filtro y en la segunda decide que asignar a cada posición de la lista, por eso debe haber un else obligatoriamente

### Ejercicio 1.4 · Cuenta atrás

```python
def cuenta_atras(n):
    if n == 0:
        return "¡Despegue!"
    return str(n) + " " + cuenta_atras(n - 1)

print(cuenta_atras(3))
```
| Expresión | Resultado |
|---|---|
| `cuenta_atras(3)` | `'3 2 1 ¡Despegue!'` |
**Pregunta extra:** ¿qué ocurriría si se borran las dos líneas del `if`?
Llamadas indefinidas: La función sigue llamándose con números negativos sin detenerse nunca (cuenta_atras(-1), cuenta_atras(-2), cuenta_atras(-3)...)

### Ejercicio 1.5 · Recepción de un hotel

```python
class Huesped:
    def bienvenida(self):
        return "Bienvenido"

class HuespedVIP(Huesped):
    def bienvenida(self):
        return super().bienvenida() + " - Tiene champán en la habitación"

class HuespedGrupo(Huesped):
    def bienvenida(self):
        return "Bienvenidos, el guía les espera en el vestíbulo"

for huesped in [Huesped(), HuespedVIP(), HuespedGrupo()]:
    print(huesped.bienvenida())
```
| Expresión | Resultado |
|---|---|
| `Huesped().bienvenida()` | `'Bienvenido'` |
| `HuespedVIP().bienvenida()` | `'Bienvenido - Tiene champán en la habitación'` |
| `HuespedGrupo().bienvenida()` | `'Bienvenidos, el guía les espera en el vestíbulo'` |

### Ejercicio 1.6 · Atributos con guiones bajos

```python
class Tarjeta:
    def __init__(self):
        self.titular = "Ana"
        self._saldo = 500
        self.__pin = 1234

t = Tarjeta()
print(t.titular)        # Línea A
print(t._saldo)         # Línea B
print(t._Tarjeta__pin)  # Línea C
print(t.__pin)          # Línea D
```
| Expresión | Resultado |
|---|---|
| `t.titular` | `'Ana'` |
| `t._saldo` | `500` |
| `t._Tarjeta__pin` | `1234` |
| `t.__pin` | `AttributeError` |
Indica qué líneas funcionan, cuál produce un error y de qué tipo es ese error.  
- Línea A (print(t.titular)): Funciona. Imprime 'Ana' (atributo público).

- Línea B (print(t._saldo)): Funciona. Imprime 500 (el prefijo _ es solo una convención de privacidad; el atributo sigue siendo accesible desde fuera).

- Línea C (print(t._Tarjeta__pin)): Funciona. Imprime 1234 (accede directamente al nombre transformado por el mecanismo de name mangling).

- Línea D (print(t.__pin)): Produce un error.
Tipo de error: AttributeError

### Ejercicio 1.7 · Funciones que fabrican funciones

```python
def crear_etiqueta(prefijo):
    def etiquetar(codigo):
        return prefijo + "-" + str(codigo)
    return etiquetar

factura = crear_etiqueta("FAC")
albaran = crear_etiqueta("ALB")

print(factura(15), albaran(7), factura(albaran(1)))
```
| Expresión | Resultado |
|---|---|
| `factura(15)` | `'FAC-15'` |
| `albaran(7)` | `'ALB-7'` |
| `factura(albaran(1))` | `'FAC-ALB-1'` |

### Ejercicio 1.8 · La cafetería y la herencia múltiple

```python
class Bebida:
    def ingredientes(self):
        return ["café"]

class ConLeche(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["leche"]

class ConHielo(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["hielo"]

class Frappe(ConLeche, ConHielo):
    def ingredientes(self):
        return super().ingredientes() + ["nata"]

class CafeFrio(ConHielo, ConLeche):
    pass

print(Frappe().ingredientes())
print(CafeFrio().ingredientes())
print([clase.__name__ for clase in Frappe.__mro__])
```
| Expresión | Resultado |
|---|---|
| `Frappe().ingredientes()` | `['café', 'hielo', 'leche', 'nata']` |
| `CafeFrio().ingredientes()` | `['café', 'leche', 'hielo']` |
| `[clase.__name__ for clase in Frappe.__mro__]` | `['Frappe', 'ConLeche', 'ConHielo', 'Bebida', 'object']` |
**Preguntas extra:**

1. Dentro de `ConLeche`, `super()` no llama a `Bebida`. ¿A qué clase llama en un objeto `Frappe` y por qué?  
Llama a ConHielo. En Python, super() no apunta de forma fija al padre directo declarado en la clase, sino a la siguiente clase en el MRO (Method Resolution Order) de la instancia concreta. Siguiendo el MRO de Frappe (Frappe $\rightarrow$ ConLeche $\rightarrow$ ConHielo $\rightarrow$ Bebida $\rightarrow$ object), la clase inmediatamente posterior a ConLeche es ConHielo.
2. ¿Por qué `"café"` aparece una sola vez si `ConLeche` y `ConHielo` heredan las dos de `Bebida`?  
Por el algoritmo de linealización C3 que usa Python para resolver la herencia múltiple (problema del diamante). Este algoritmo garantiza que cada clase ancestra aparezca exactamente una vez en la lista ordenada del MRO. Como Bebida figura una sola vez al final de la cadena, su método ingredientes() se ejecuta una única vez.
3. ¿Por qué cambia el orden de los ingredientes en `CafeFrio`?
Porque el orden de herencia declarado invierte el MRO: CafeFrio(ConHielo, ConLeche) genera la secuencia CafeFrio $\rightarrow$ ConHielo $\rightarrow$ ConLeche $\rightarrow$ Bebida.
Al resolverse la pila de llamadas:
# Sección 2: Comprehensions:
### Ejercicio 2.1 · Precios con IVA

Una tienda guarda los precios **sin IVA** de sus productos:

```python
precios = [8.50, 12.00, 3.20, 45.90, 19.99, 7.00]
```
Usa **una sola list comprehension** para obtener los precios **con IVA (21 %)**, pero solo de los productos que cuestan **más de 10 €** sin IVA. Redondea cada precio a 2 decimales.
```python
precios = [8.50, 12.00, 3.20, 45.90, 19.99, 7.00]
precios_iva = [round(precio + (precio * (21 / 100)), 2) for precio in precios if precio > 10]
print(precios_iva)
```
**Salida**
```python
[14.52, 55.54, 24.19]
```

### Ejercicio 2.2 · Clasificar paquetes

Una empresa de mensajería tiene el peso de cada paquete en kilos:
```python
pesos = [0.5, 3.2, 12.0, 1.1, 25.4, 7.8]
```
Crea con una list comprehension una lista en la que cada paquete aparezca como `"LIGERO"` si pesa menos de 5 kg o como `"PESADO"` en caso contrario. Después, muestra cuántos paquetes son pesados.
```python
pesos = [0.5, 3.2, 12.0, 1.1, 25.4, 7.8]

clasificacion_pesos = ['LIGERO' if peso < 5 else "PESADO" for peso in pesos]
pesados = clasificacion_pesos.count("PESADO")
print(clasificacion_pesos)
print(f"Paquetes pesados: {pesados}")
```
**Salida**
```
['LIGERO', 'LIGERO', 'PESADO', 'LIGERO', 'PESADO', 'PESADO']
Paquetes pesados: 3
```

### Ejercicio 2.3 · Ciudades sin repetir

En un formulario de clientes, las ciudades se escribieron de forma poco cuidada:
```python
ciudades = ["Madrid", " madrid", "SEVILLA", "Valencia ", "sevilla", "Bilbao", "MADRID"]
```
Con **una set comprehension**, obtén las ciudades distintas, sin espacios sobrantes y con solo la primera letra en mayúscula. Muestra el resultado ordenado alfabéticamente y el número de ciudades distintas.
```python
ciudades = ["Madrid", " madrid", "SEVILLA", "Valencia ", "sevilla", "Bilbao", "MADRID"]

ciudades_unicas = sorted({ciudad.strip().title() for ciudad in ciudades})
print(ciudades_unicas)
print(f'Ciudades distintas: {len(ciudades_unicas)}')
```
**Salida**
```
['Bilbao', 'Madrid', 'Sevilla', 'Valencia']
Ciudades distintas: 4
```

### Ejercicio 2.4 · Butacas libres en un cine

Un cine guarda cuántas butacas quedan libres en cada sala para la sesión de esta noche:
```python
butacas_libres = {"Sala 1": 0, "Sala 2": 34, "Sala 3": 6, "Sala 4": 0, "Sala 5": 120}
```
Con **comprehensions**, crea:

1. Una **lista** con los nombres de las salas completas (0 butacas libres). Para esta usa una list comprehension.
2. Un diccionario que asocie cada sala con un estado:
    - `"COMPLETA"` si tiene 0 butacas libres;
    - `"ÚLTIMAS PLAZAS"` si tiene menos de 10;
    - `"DISPONIBLE"` en cualquier otro caso.
3. Un diccionario solo con las salas que **no** están completas, en el que el valor sea el **porcentaje de ocupación**, sabiendo que todas las salas tienen 150 butacas. Redondea a 1 decimal.
```python
butacas_libres = {"Sala 1": 0, "Sala 2": 34, "Sala 3": 6, "Sala 4": 0, "Sala 5": 120}
salas_completas = [nombre for nombre,_ in butacas_libres.items() if butacas_libres[nombre] == 0]
print(salas_completas)

estado_salas = {sala: "COMPLETA" if numero == 0 else "ÚLTIMAS PLAZAS" if numero < 10 else "DISPONIBLE" for sala, numero in butacas_libres.items()}
print(estado_salas)

porcentaje_ocupacion = {sala: round(((150 - numero)/ 150) * 100, 1) for sala, numero in butacas_libres.items() if numero > 0}
print(porcentaje_ocupacion)
```
**Salida**
```
['Sala 1', 'Sala 4']
{'Sala 1': 'COMPLETA', 'Sala 2': 'DISPONIBLE', 'Sala 3': 'ÚLTIMAS PLAZAS', 'Sala 4': 'COMPLETA', 'Sala 5': 'DISPONIBLE'}
{'Sala 2': 77.3, 'Sala 3': 96.0, 'Sala 5': 20.0}
```

### Ejercicio 2.5 · Unir las cestas de la compra

Un supermercado online guarda los productos de cada cesta en una lista independiente:
```python
cestas = [["pan", "leche"], ["huevos"], [], ["leche", "café", "pan"]]
```
1. Con una list comprehension **con dos `for`**, crea una única lista con todos los productos de todas las cestas.
2. Con una dictionary comprehension, crea un diccionario que indique cuántas veces aparece cada producto. Pista: puedes usar el método `count()` de las listas.
```python
cestas = [["pan", "leche"], ["huevos"], [], ["leche", "café", "pan"]]

productos_unificados = [producto for cesta in cestas for producto in cesta]
print(productos_unificados)

cantidad_por_producto = {producto: productos_unificados.count(producto) for producto in productos_unificados}
print(cantidad_por_producto)
```
**Salida**
```
['pan', 'leche', 'huevos', 'leche', 'café', 'pan']
{'pan': 2, 'leche': 2, 'huevos': 1, 'café': 1}
```
# Sección 3: Programación funcional:
Una empresa de taxis registra los trayectos del día. Trabaja con estos datos en todos los ejercicios de la sección:

```python
carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]
```

> El campo `tarjeta` indica si el pasajero pagó con tarjeta (`True`) o en efectivo (`False`).
>
### Ejercicio 3.1 · Funciones lambda
1. Crea una función lambda llamada `con_suplemento` que reciba un importe y le sume 2.50 € de suplemento nocturno.
2. Crea una función lambda llamada `es_larga` que reciba unos kilómetros y devuelva `True` si son 10 o más.
3. Usa `sorted()` con una lambda para ordenar las carreras **de más a menos kilómetros** y muestra solo el nombre del pasajero.
```python
con_suplemento = lambda importe: importe + 2.5

es_larga = lambda kilometros : kilometros >= 10

carreras_ordenadas = sorted(carreras, key = lambda c: c["km"], reverse=True)
nombres_pasajeros = [c["pasajero"] for c in carreras_ordenadas]

print(con_suplemento(18.5))
print(es_larga(7.2))
print(nombres_pasajeros)
```
**Salida**
```
21.0
False
['Iván', 'Hugo', 'Raúl', 'Claudia', 'Sofía']
```

> La primera línea muestra `con_suplemento(18.5)` y la segunda, `es_larga(3.5)`.
>

### Ejercicio 3.2 · `map()`

Usa `map()` con una lambda para obtener:
1. La lista de kilómetros de todas las carreras.
2. Una lista de textos con el formato `"Carrera 1: 18.5 €"`.
```python
lista_km = list(  # noqa: C417
    map(
        lambda carrera: carrera["km"],
        carreras
    )
)
print(lista_km)

lista_textos = list(  # noqa: C417
    map(
        lambda carrera: f"Carrera{carrera ["id"]}: {carrera["importe"]}",
        carreras
    )
)
print(lista_textos)
```
**Salida**
```
[12.0, 3.5, 28.0, 8.0, 15.0]
['Carrera 1: 18.5 €', 'Carrera 2: 7.0 €', 'Carrera 3: 42.0 €', 'Carrera 4: 13.5 €', 'Carrera 5: 24.0 €']
```

### Ejercicio 3.3 · `filter()`

Usa `filter()` con una lambda para obtener:
1. Las carreras pagadas **en efectivo**. Muestra solo el nombre del pasajero.
2. Las carreras pagadas **con tarjeta y de 10 km o más**. Muestra solo su `id`.
```python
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
```
**Salida**
```
['Sofía', 'Hugo']
[1, 3]
```

### Ejercicio 3.4 · `reduce()`

Importa `reduce` desde el módulo `functools` y úsalo para calcular:
1. La **recaudación total** del día.
2. La **carrera más larga**. Muestra el nombre del pasajero.
3. Los **kilómetros recorridos en carreras pagadas con tarjeta**. Combina `filter()` y `reduce()`.
```python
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
```
**Salida**
```
Recaudación total: 105.0 €
Carrera más larga: Iván
Km pagados con tarjeta: 48.0
```

### Ejercicio 3.5 · Funciones que reciben funciones

Escribe una función `transformar_importes(carreras, operacion)` que reciba la lista de carreras y **una función**, y devuelva una lista con el resultado de aplicar esa función al importe de cada carrera. No uses `map()`: resuélvelo con una list comprehension.
Pruébala con:
- una función normal `a_dolares(x)`, que convierta euros a dólares con un cambio de 1.08 y redondee a 2 decimales;
- una lambda que añada un 10 % de propina, también redondeada a 2 decimales.
```python
def transformar_importes(carreras, operacion):
    return [operacion(carrera["importe"]) for carrera in carreras]
    
def a_dolares(x):
    return round(x * 1.08, 2)
print(transformar_importes(carreras, a_dolares))

añadir_propina = lambda x : round(x + ((x * 10) / 100), 2)
print(transformar_importes(carreras, añadir_propina))
```
**Salida**
```
[19.98, 7.56, 45.36, 14.58, 25.92]
[20.35, 7.7, 46.2, 14.85, 26.4]
```

### Ejercicio 3.6 · Funciones que devuelven funciones

La empresa cobra un precio por kilómetro distinto según la franja horaria. Escribe una función `crear_tarifa(precio_km)` que **devuelva otra función**. Esa función recibirá unos kilómetros y devolverá el precio del trayecto, redondeado a 2 decimales.
```python
tarifa_diurna = crear_tarifa(1.10)
tarifa_nocturna = crear_tarifa(1.35)

print(tarifa_diurna(10))
print(tarifa_nocturna(10))
print([round(tarifa_nocturna(c["km"])) for c in carreras])
```
```python
def crear_tarifa(precio_km):
    return lambda km: km * precio_km

tarifa_diurna = crear_tarifa(1.10)
tarifa_nocturna = crear_tarifa(1.35)

print(tarifa_diurna(10))
print(tarifa_nocturna(10))
print([round(tarifa_nocturna(c["km"]), 2) for c in carreras])
```
**Salida**
```
11.0
13.5
[16.2, 4.73, 37.8, 10.8, 20.25]
```
# Sección 4: Recursión:
## Sección 4. Recursión

En esta sección **no puedes usar bucles** (`for` ni `while`) dentro de las funciones recursivas, salvo que el enunciado lo permita. Cada función debe tener un caso base claro.

### Ejercicio 4.1 · Sumar los dígitos de un código

Escribe una función recursiva `suma_digitos(n)` que reciba un número entero positivo y devuelva la suma de sus cifras.
Pista: `n % 10` da la última cifra y `n // 10` quita la última cifra.

```python
print(suma_digitos(4528))
print(suma_digitos(7))
```
```python
def suma_digitos(n):
    if n < 10:
        return n
    return (n % 10) + suma_digitos(n // 10)

print(suma_digitos(4528))
print(suma_digitos(7))
```
**Salida**
```
19
7
```

### Ejercicio 4.2 · Total de una lista de gastos

Escribe una función recursiva `total_gastos(gastos)` que sume todos los valores de una lista. Usa la idea: *el total es el primer elemento más el total del resto de la lista*. El caso base es la lista vacía.
```python
print(total_gastos([12.5, 30, 7.5, 50]))
print(total_gastos([]))
```
```python
def total_gastos(gastos):
    if not gastos:
        return 0
    return gastos[0] + total_gastos(gastos[1:])

print(total_gastos([12.5, 30, 7.5, 50]))
print(total_gastos([]))
```
**Salida**
```
100.0
0
```

### Ejercicio 4.3 · ¿Es un palíndromo?

Un palíndromo es una palabra que se lee igual al derecho y al revés. Escribe una función recursiva `es_palindromo(texto)` que devuelva `True` o `False`.
Pista: compara el primer y el último carácter y, si coinciden, vuelve a llamar a la función con el texto sin esos dos caracteres.
```python
print(es_palindromo("reconocer"))
print(es_palindromo("radar"))
print(es_palindromo("python"))
```
```python
def es_palindromo(texto):
    if len(texto) <= 1:
        return True
    if texto[0] != texto[-1]:
        return False
    return es_palindromo(texto[1:-1])


print(es_palindromo("reconocer"))
print(es_palindromo("radar"))
print(es_palindromo("python"))
```
**Salida**
```
True
True
False
```

### Ejercicio 4.4 · Cajas dentro de cajas

Un almacén prepara envíos en los que unas cajas pueden ir **dentro de otras cajas**. Cada caja se representa con una lista y cada artículo con un número que indica su peso en kilos:

```python
envio = [2, [3, 1], [[4, 5], 2], [], 6]
```

En este envío hay una caja exterior con un artículo de 2 kg, una caja con dos artículos, una caja que contiene otra caja, una caja vacía y un artículo de 6 kg.
1. Escribe una función recursiva `peso_total(caja)` que devuelva los kilos que pesa todo el contenido.
2. Escribe una función recursiva `contar_articulos(caja)` que devuelva cuántos artículos hay en total. Las cajas no cuentan como artículos.
Pista: usa `isinstance(elemento, list)` para saber si un elemento es una caja. 
En este ejercicio **sí puedes usar un `for`** para recorrer el contenido de cada caja, porque las cajas interiores se tratan con la llamada recursiva.
```python
envio = [2, [3, 1], [[4, 5], 2], [], 6]

def peso_total(caja):
    total = 0
    for elemento in caja:
        if isinstance(elemento, list):
            total += peso_total(elemento)
        else:
            total += elemento
    return total

def contar_articulos(caja):
    total = 0
    for elemento in caja:
        if isinstance(elemento, list):
            total += contar_articulos(elemento)
        else:
            total += 1
    return total

print(f"Peso total: {peso_total(envio)} kg")
print(f"Número de artículos: {contar_articulos(envio)}")
```
**Salida**
```
Peso total: 23 kg
Número de artículos: 7
```

### Ejercicio 4.5 · Iterativo frente a recursivo

Una persona ahorra dinero en una cuenta que da un **2 % de interés al año**. Escribe dos funciones que calculen el dinero que tendrá tras `n` años, partiendo de un capital inicial:
- `ahorro_iterativo(capital, anios)`, con un bucle;
- `ahorro_recursivo(capital, anios)`, sin bucles.

Redondea el resultado a 2 decimales al mostrarlo.
```python
print(round(ahorro_iterativo(1000, 5), 2))
print(round(ahorro_recursivo(1000, 5), 2))
```
```python
def ahorro_iterativo(capital, anios):
    total = capital
    for _ in range(anios):
        total *= 1.02
    return total

def ahorro_recursivo(capital, anios):
    if anios == 0:
        return capital
    return ahorro_recursivo(capital * 1.02, anios - 1)

print(round(ahorro_iterativo(1000, 5), 2))
print(round(ahorro_recursivo(1000, 5), 2))
```
**Salida**
```
1104.08
1104.08
```

**Pregunta:** ¿qué ocurriría con la versión recursiva si se llamara con `anios = 5000`?
Lanzaría un error de tipo RecursionError: maximum recursion depth exceeded.

Python tiene por defecto un límite máximo de profundidad de recursión (habitualmente 1000 llamadas). Al intentar ejecutar 5000 llamadas recursivas consecutivas, se desborda la pila de llamadas (call stack). La versión iterativa, en cambio, se ejecutaría sin ningún problema.
# Sección 5: Clases y objetos

# Sección 6: Sobrecarga de operadores y conversión de tipos

# Sección 7: Herencia, polimorfismo y herencia múltiple

# Sección 8: Refactorización: de código espagueti a clases

# Sección 9: Ejercicio integrador: restaurante de comida a domicilio

# Sección 10: Programación Modular

# Sección 11: Comprehension de lista de diccionarios
```python
ejecuciones = [
    {"pipeline": "ventas", "duracion_min": 18, "registros": 12000, "estado": "ok"},
    {"pipeline": "clientes", "duracion_min": 32, "registros": 8000, "estado": "ok"},
    {"pipeline": "inventario", "duracion_min": 12, "registros": 0, "estado": "error"},
    {"pipeline": "facturas", "duracion_min": 45, "registros": 15000, "estado": "ok"},
    {"pipeline": "devoluciones", "duracion_min": 26, "registros": 4000, "estado": "ok"},
    {"pipeline": "proveedores", "duracion_min": 15, "registros": 0, "estado": "error"},
]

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
```

# Sección 12: Comparadores y operadores de objetos
| Categoría | Operación / Símbolo | Método especial (*dunder*) | Sintaxis equivalente |
| :--- | :--- | :--- | :--- |
| **Comparación** | `==` (Igualdad) | `__eq__(self, other)` | `a == b` $\rightarrow$ `a.__eq__(b)` |
| | `!=` (Desigualdad) | `__ne__(self, other)` | `a != b` $\rightarrow$ `a.__ne__(b)` |
| | `<` (Menor que) | `__lt__(self, other)` | `a < b` $\rightarrow$ `a.__lt__(b)` |
| | `<=` (Menor o igual) | `__le__(self, other)` | `a <= b` $\rightarrow$ `a.__le__(b)` |
| | `>` (Mayor que) | `__gt__(self, other)` | `a > b` $\rightarrow$ `a.__gt__(b)` |
| | `>=` (Mayor o igual) | `__ge__(self, other)` | `a >= b` $\rightarrow$ `a.__ge__(b)` |
| **Aritmética básica** | `+` (Suma) | `__add__(self, other)` | `a + b` $\rightarrow$ `a.__add__(b)` |
| | `-` (Resta) | `__sub__(self, other)` | `a - b` $\rightarrow$ `a.__sub__(b)` |
| | `*` (Multiplicación) | `__mul__(self, other)` | `a * b` $\rightarrow$ `a.__mul__(b)` |
| | `/` (División decimal) | `__truediv__(self, other)` | `a / b` $\rightarrow$ `a.__truediv__(b)` |
| | `//` (División entera) | `__floordiv__(self, other)` | `a // b` $\rightarrow$ `a.__floordiv__(b)` |
| | `%` (Módulo / Resto) | `__mod__(self, other)` | `a % b` $\rightarrow$ `a.__mod__(b)` |
| | `**` (Potencia) | `__pow__(self, other)` | `a ** b` $\rightarrow$ `a.__pow__(b)` |
| **Asignación compuesta** | `+=` | `__iadd__(self, other)` | `a += b` |
| | `-=` | `__isub__(self, other)` | `a -= b` |
| | `*=` | `__imul__(self, other)` | `a *= b` |
| | `/=` | `__itruediv__(self, other)` | `a /= b` |
| **Aritmética reflejada** | `+` (Operando izquierdo ajeno) | `__radd__(self, other)` | `b + a` $\rightarrow$ `a.__radd__(b)` |
| | `-` | `__rsub__(self, other)` | `b - a` $\rightarrow$ `a.__rsub__(b)` |
| | `*` | `__rmul__(self, other)` | `b * a` $\rightarrow$ `a.__rmul__(b)` |
| **Lógica y representación** | `bool(a)` o `if a:` | `__bool__(self)` | Evalúa si es verdadero o falso |
| | `str(a)` o `print(a)` | `__str__(self)` | Representación legible (texto) |
| | `repr(a)` | `__repr__(self)` | Representación formal / depuración |