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
### 10.1. [Ejercicio 10.1: Del notebook a un proyecto modular](#ejercicio-101-del-notebook-a-un-proyecto-modular)
### 10.2. [Ejercicio 10.2: Mini aplicación con paquetes y subpaquetes](#ejercicio-102-mini-aplicación-con-paquetes-y-subpaquetes)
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

### Ejercicio 5.1 · Artículos de una tienda de deportes

Crea una clase `Articulo` con:

- **Atributos de instancia:** `nombre`, `precio` y `stock`. El `stock` tiene valor por defecto 0.
- **Método `valor_inventario()`:** devuelve el precio multiplicado por el stock.
- **Método `vender(cantidad)`:**
    - si hay stock suficiente, lo resta y devuelve `True`;
    - si no lo hay, no cambia nada y devuelve `False`.
- **Método `reponer(cantidad)`:** suma unidades al stock.
- **Método `__str__`:** devuelve un texto como `Balón de fútbol | 25.0 € | 10 uds.`
```python
a1 = Articulo("Balón de fútbol", 25.0, 10)
a2 = Articulo("Cinta de pádel", 9.5)

print(a1)
print(a2)
print(a1.vender(3))
print(a2.vender(1))
a2.reponer(20)
print(a1)
print(a2)
print(a1.valor_inventario(), a2.valor_inventario())
```
```python
class Articulo:
    def __init__(self, nombre, precio, stock = 0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def valor_inventario(self):
        return self.precio * self.stock

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        else:
            return False

    def reponer(self, cantidad):
        self.stock += cantidad

    def __str__(self):
        return f'{self.nombre} | {self.precio} € | {self.stock} uds.'

a1 = Articulo("Balón de fútbol", 25.0, 10)
a2 = Articulo("Cinta de pádel", 9.5)
```
**Salida**
```
Balón de fútbol | 25.0 € | 10 uds.
Cinta de pádel | 9.5 € | 0 uds.
True
False
Balón de fútbol | 25.0 € | 7 uds.
Cinta de pádel | 9.5 € | 20 uds.
175.0 190.0
```

### Ejercicio 5.2 · Cuentas de un banco

Crea una clase `Cuenta` con:
- **Atributo de clase `total_cuentas`:** cuenta cuántas cuentas se han creado.
- **Atributo de clase `COMISION_RETIRADA`:** vale 1.5 €.
- **Atributos de instancia:** `titular` y `_saldo`. El saldo inicial vale 0.0 si no se indica. El guion bajo indica que el saldo no debe modificarse directamente desde fuera de la clase.
- **Método `ingresar(importe)`:** suma el importe al saldo solo si es positivo.
- **Método `retirar(importe)`:**
    - resta el importe **más la comisión**, solo si hay saldo suficiente para ambos;
    - devuelve `True` o `False` según se haya podido retirar o no.
- **Método `consultar_saldo()`:** devuelve el saldo.
- **Método de clase `cuentas_creadas()`:** usa `@classmethod` y devuelve el valor de `total_cuentas`.
- **Método `__repr__`:** devuelve un texto como `Cuenta('Laura', 150.0)`.
```python
c1 = Cuenta("Laura", 100.0)
c2 = Cuenta("Diego")

c1.ingresar(50)
c1.ingresar(-20)
print(c1.retirar(48.5))
print(c2.retirar(10))
print(c1, c2)
print("Cuentas creadas:", Cuenta.cuentas_creadas())
```
```python
class Cuenta:
    total_cuentas = 0
    COMISION_RETIRADA = 1.5

    def __init__(self, titular, _saldo = 0.0):
        self.titular = titular
        self._saldo = _saldo
        Cuenta.total_cuentas += 1

    def ingresar(self, importe):
        if importe > 0:
            self._saldo += importe

    def retirar(self, importe):
        total = importe + Cuenta.COMISION_RETIRADA
        if total <= self._saldo:
            self._saldo -= total
            return True
        return False

    def consultar_saldo(self):
        return self._saldo

    @classmethod
    def cuentas_creadas(cls):
        return cls.total_cuentas

    def __repr__(self):
        return f"Cuenta('{self.titular}, {self._saldo})'"
```
**Salida**
```
True
False
Cuenta('Laura', 100.0) Cuenta('Diego', 0.0)
Cuentas creadas: 2
```

### Ejercicio 5.3 · Carrito de la compra (composición)

Usando la clase `Articulo` del ejercicio 5.1, crea una clase `Carrito` que **contenga** una lista de líneas de compra. Cada línea es una tupla `(articulo, cantidad)`.
- **Método `agregar(articulo, cantidad)`:** añade una línea al carrito.
- **Método `total()`:** devuelve el importe total del carrito.
- **Método `resumen()`:** muestra cada línea con el formato `3 x Balón de fútbol = 75.0 €` y, al final, el total.
```python
carrito = Carrito()
carrito.agregar(Articulo("Balón de fútbol", 25.0, 10), 3)
carrito.agregar(Articulo("Cinta de pádel", 9.5, 20), 2)
carrito.agregar(Articulo("Botella deportiva", 15.0, 5), 1)
carrito.resumen()
print(f'TOTAL: {carrito.total()} €')
```
```python
from functools import reduce

class Carrito:
    def __init__(self):
        self.lineas = []

    def agregar(self, articulo, cantidad):
        self.lineas.append((articulo, cantidad))

    def total(self):
        return reduce(
            lambda acc, linea: acc + (linea[0].precio * linea[1]),
            self.lineas,
            0
        )

    def resumen(self):
        for articulo, cantidad in self.lineas:
            print(f'{cantidad} * {articulo.nombre}')
```
**Salida**
```
3 x Balón de fútbol = 75.0 €
2 x Cinta de pádel = 19.0 €
1 x Botella deportiva = 15.0 €
TOTAL: 109.0 €
```

### Ejercicio 5.4 · Lista de objetos

Con la clase `Articulo` del ejercicio 5.1 y esta lista:
```python
catalogo = [
    Articulo("Esterilla", 30.0, 12),
    Articulo("Comba", 12.0, 0),
    Articulo("Bicicleta estática", 180.0, 3),
    Articulo("Mancuernas", 45.0, 0),
]
```
Resuelve cada apartado en **una sola línea**, usando comprehensions o `sorted()`:
1. Los nombres de los artículos sin stock.
2. Un diccionario `nombre → valor_inventario()`.
3. El catálogo ordenado por precio de menor a mayor. Muestra cada artículo con `print()`.
```python
articulos_sin_stock = [articulo.nombre for articulo in catalogo if articulo.stock <= 0]
print(articulos_sin_stock)

valor_por_articulo = {articulo.nombre: articulo.valor_inventario() for articulo in catalogo}
print(valor_por_articulo)

for i in sorted(catalogo, key=lambda x: x.precio):
    print(i)
```
**Salida**
```
['Comba', 'Mancuernas']
{'Esterilla': 360.0, 'Comba': 0.0, 'Bicicleta estática': 540.0, 'Mancuernas': 0.0}
Comba | 12.0 € | 0 uds.
Esterilla | 30.0 € | 12 uds.
Mancuernas | 45.0 € | 0 uds.
Bicicleta estática | 180.0 € | 3 uds.
```

# Sección 6: Sobrecarga de operadores y conversión de tipos

### Ejercicio 6.1 · Sumar y comparar importes

Crea una clase `Importe` que guarde una `cantidad` en euros. Haz que funcionen estas operaciones:
- `+` entre dos importes, que devuelve un **nuevo** `Importe`;
- `==` y `<`, que comparan las cantidades;
- `str()`, que muestra el importe con 2 decimales y el símbolo `€`;
- `float()`, que devuelve la cantidad como número decimal.
```python
a = Importe(19.99)
b = Importe(5.01)
c = Importe(25)

total = a + b
print(total)
print(total == c)
print(a < b)
print(float(a) * 2)
```
```python
class Importe:
    def __init__(self, cantidad):
        self.cantidad = cantidad

    def __add__(self, otro):
        if isinstance(otro, Importe):
            return Importe(self.cantidad + otro.cantidad)
        return NotImplemented

    def __eq__(self, otro):
        if isinstance(otro, Importe):
            return self.cantidad == otro.cantidad
        return NotImplemented

    def __lt__(self, otro):
        if isinstance(otro, Importe):
            return self.cantidad < otro.cantidad
        return NotImplemented

    def __str__(self):
        return f'{round(self.cantidad, 2)} €'

    def __float__(self):
        return float(self.cantidad)
```
**Salida**
```
25.00 €
True
False
39.98
```

### Ejercicio 6.2 · Lista de reproducción

Crea una clase `ListaReproduccion` con un atributo `nombre` y una lista interna de canciones. Haz que funcionen estas operaciones:
- `len(lista)`, que devuelve el número de canciones;
- `"titulo" in lista`, que indica si una canción está en la lista;
- `lista += "titulo"`, que añade una canción y devuelve la propia lista;
- `str(lista)`, que muestra un texto como `Viaje (3 canciones)`.
```python
viaje = ListaReproduccion("Viaje")
viaje += "Canción A"
viaje += "Canción B"
viaje += "Canción C"

print(viaje)
print(len(viaje))
print("Canción B" in viaje)
print("Canción Z" in viaje)
```
```python
class ListaReproduccion:

    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    def __len__(self):
        return len(self.canciones)

    def __contains__(self, item):
        return  item in self.canciones

    def __iadd__(self, cancion):
        self.canciones.append(cancion)
        return self
    
    def __str__(self):
        return f"{self.nombre} ({len(self)} canciones)"
```
**Salida**
```
Viaje (3 canciones)
3
True
False
```

### Ejercicio 6.3 · Precios escritos a mano

Un restaurante recibe los precios de su carta como texto, con coma decimal y el símbolo del euro, por ejemplo `"12,50 €"`.
1. Crea una clase `Precio` que guarde el valor en euros como número decimal.
2. Añade un **método estático** `desde_texto(texto)` que reciba un texto como `"7,25 €"` y devuelva un objeto `Precio`.
3. Haz que:
    - `float(precio)` devuelva el valor en euros;
    - `bool(precio)` devuelva `False` si el precio es 0 (plato gratuito) y `True` en caso contrario;
    - `str(precio)` muestre el formato `7.25 €`, con 2 decimales.
```python
carta = ["12,50 €", "0,00 €", "7,25 €", "18,00 €"]
precios = [Precio.desde_texto(t) for t in carta]

print([float(p) for p in precios])
print("Total carta:", sum(float(p) for p in precios))
print("Platos gratuitos:", len([p for p in precios if not p]))
print(precios[2])
```
```python
class Precio:

    def __init__(self, valor):
        self.valor = valor

    @classmethod
    def desde_texto(cls, texto):
        precio = texto[:-2].replace(',', '.')
        return Precio(precio)

    def __float__(self):
        return float(self.valor)

    def __bool__(self):
        return self.valor != 0

    def __str__(self):
        return f"{self.valor} €"
```
**Salida**
```
[12.5, 0.0, 7.25, 18.0]
Total carta: 37.75
Platos gratuitos: 1
7.25 €
```

# Sección 7: Herencia, polimorfismo y herencia múltiple

### Ejercicio 7.1 · Peajes de una autopista

Una autopista cobra peajes distintos según el tipo de vehículo.
1. Crea una superclase `Vehiculo` con los atributos `matricula` y `kilometros`, y un método `peaje()` que devuelva 0.10 € por kilómetro.
2. Crea estas subclases, que **sobrescriben** `peaje()`:
    - `Moto`: paga la mitad que un vehículo normal;
    - `Camion`: tiene un atributo adicional `ejes` y paga lo mismo que un vehículo normal **más 2 € por cada eje**. Usa `super()` tanto en el constructor como en `peaje()`.
3. Crea una lista con un `Vehiculo`, una `Moto` y un `Camion` y recórrela con **un único bucle**, mostrando la matrícula y el peaje redondeado a 2 decimales.
4. Muestra el total recaudado.
```python
vehiculos = [
    Vehiculo("1234-ABC", 100),
    Moto("5678-DEF", 100),
    Camion("9012-GHI", 100, 4),
]
```
```python
from functools import reduce

class Vehiculo:

    def __init__(self, matricula, kilometros):
        self.matricula = matricula
        self.kilometros = kilometros

    def peaje(self):
        return 0.10 * self.kilometros

class Moto(Vehiculo):
    def peaje(self):
            return super().peaje() / 2

class Camion(Vehiculo):
    def __init__(self, matricula, kilometros, ejes):
        super().__init__(matricula, kilometros)
        self.ejes= ejes

    def peaje(self):
        return super().peaje() + 2 * self.ejes
         

vehiculos = [
    Vehiculo("1234-ABC", 100),
    Moto("5678-DEF", 100),
    Camion("9012-GHI", 100, 4),
]

for i in vehiculos:
     print(f'{i.matricula} -> {i.peaje()} €')
total_recaudado = reduce (
     lambda acc, vehiculo: acc + vehiculo.peaje(),
     vehiculos,
     0
)
print(f'Total recaudado: {total_recaudado} €')
```
**Salida**
```
1234-ABC → 10.0 €
5678-DEF → 5.0 €
9012-GHI → 18.0 €
Total recaudado: 33.0 €
```

**Pregunta:** ¿en qué parte de tu código se aplica el polimorfismo? <br>
Se aplica cuando llamo a la funcion peaje() con objetos de distintas clases sin saber de que clase es cada uno

### Ejercicio 7.2 · Suscripciones de una plataforma de series

Una plataforma de series ofrece varios tipos de suscripción.
1. Crea una superclase `Suscripcion` con `usuario` y `cuota_base`, y los métodos:
    - `precio_mensual()`, que devuelve la cuota base;
    - `ficha()`, que devuelve `"<usuario> (<tipo>): <precio> €"`. `<tipo>` es el nombre de la clase y `<precio>` se muestra con 2 decimales. Pista: `type(self).__name__`.
2. Crea estas subclases:
    - `Familiar`: recibe además `perfiles_extra` y cuesta la cuota base más 3 € por cada perfil extra;
    - `Anual`: tiene un 15 % de descuento sobre la cuota base;
    - `ConAnuncios`: cuesta el 60 % de la cuota base.
3. Recorre la lista de suscripciones mostrando la ficha de cada una y calcula los ingresos mensuales totales con `sum()` y una comprehension.
```python
suscripciones = [
    Suscripcion("Carlos", 12),
    Familiar("Lucía", 12, 2),
    Anual("Sergio", 12),
    ConAnuncios("Nerea", 12),
]
```
```python
class Suscripcion:

    def __init__(self, usuario, cuota_base):
        self.usuario = usuario
        self.cuota_base = cuota_base

    def precio_mensual(self):
        return self.cuota_base

    def ficha(self):
        return f"{self.usuario} ({type(self).__name__}): {round(self.precio_mensual(), 2)}"

class Familiar(Suscripcion):

    def __init__(self, usuario, cuota_base, perfiles_extra):
        super().__init__(usuario, cuota_base + (3 * perfiles_extra))
        self.perfiles_extra = perfiles_extra

class Anual(Suscripcion):

    def __init__(self, usuario, cuota_base):
        super().__init__(usuario, cuota_base - ((cuota_base * 15) / 100))

class ConAnuncios(Suscripcion):

    def __init__(self, usuario, cuota_base):
        super().__init__(usuario, (cuota_base * 60) / 100)

suscripciones = [
    Suscripcion("Carlos", 12),
    Familiar("Lucía", 12, 2),
    Anual("Sergio", 12),
    ConAnuncios("Nerea", 12),
]
for i in suscripciones:
    print(f'{i.ficha()}')
    
ingresos_totales = sum(s.precio_mensual() for s in suscripciones)
print(f"Ingresos mensuales totales: {round(ingresos_totales, 2)} €")
```
**Salida**
```
Carlos (Suscripcion): 12.00 €
Lucía (Familiar): 18.00 €
Sergio (Anual): 10.20 €
Nerea (ConAnuncios): 7.20 €
Ingresos mensuales: 47.40 €
```

### Ejercicio 7.3 · Impresora multifunción (herencia múltiple)

1. Crea una clase `EquipoOficina` con un atributo `modelo` y un método `encender()` que muestre `"<modelo>: encendido"`.
2. Crea dos clases que hereden de `EquipoOficina`:
    - `Impresora`, con un método `imprimir(documento)` que muestre `"Imprimiendo <documento>"`;
    - `Escaner`, con un método `escanear(documento)` que muestre `"Escaneando <documento>"`.
3. Crea una clase `Multifuncion` que herede de `Impresora` **y** de `Escaner`, con un método `fotocopiar(documento)` que reutilice los dos anteriores.
4. Además, cada clase debe sobrescribir un método `descripcion()` que use `super()`, para que en un objeto `Multifuncion` se obtenga la descripción completa.
```python
equipo = Multifuncion("OfiPro 300")
equipo.encender()
equipo.fotocopiar("contrato.pdf")
print(equipo.descripcion())
print([clase.__name__ for clase in Multifuncion.__mro__])
```
```python
class EquipoOficina:
    def __init__(self, modelo ):
        self.modelo = modelo 

    def encender(self):
        print(f'{self.modelo}: encendido')

    def descripcion(self):
        return f"Equipo: {self.modelo}"

class Impresora(EquipoOficina):

    def imprimir(self, documento):
        print(f'Imprimiendo {documento}')

    def descripcion(self):
        return f"{super().descripcion()} + Impresora"

class Escaner(EquipoOficina):
    def escanear(self, documento):
        print(f'Escaneando {documento}')

    def descripcion(self):
        return f"{super().descripcion()} + Escáner"

class Multifuncion(Impresora, Escaner):

    def fotocopiar(self, documento):
        super().imprimir(documento)
        super().escanear(documento)

    def descripcion(self):
        return f"{super().descripcion()} (Multifunción)"

equipo = Multifuncion("OfiPro 300")
equipo.encender()
equipo.fotocopiar("contrato.pdf")
print(equipo.descripcion())
print([clase.__name__ for clase in Multifuncion.__mro__])
```
**Salida**
```
OfiPro 300: encendido
Escaneando contrato.pdf
Imprimiendo contrato.pdf
Equipo de oficina + Escáner + Impresora + Multifunción
['Multifuncion', 'Impresora', 'Escaner', 'EquipoOficina', 'object']
```
**Pregunta:** explica con tus palabras por qué la descripción sale en ese orden. Relaciónalo con el MRO que se muestra en la última línea.<br>
Como cada clase llama a super() antes de añadir su propio texto, la ejecución viaja hasta el final (EquipoOficina) y luego va regresando, concatenando los textos de derecha a izquierda del MRO: base $\rightarrow$ escáner $\rightarrow$ impresora $\rightarrow$ multifunción.

### Ejercicio 7.4 · Permisos de usuarios en una aplicación (herencia múltiple con `super()`)

Una aplicación de gestión de contenidos tiene varios tipos de usuario. Cada tipo **suma** permisos a los del tipo del que hereda.

**Parte A. Crear las clases**
| Clase | Hereda de | Permiso que añade |
| --- | --- | --- |
| `Usuario` | — | `"leer"` |
| `Editor` | `Usuario` | `"editar"` |
| `Moderador` | `Usuario` | `"borrar comentarios"` |
| `Administrador` | `Editor` y `Moderador`, en ese orden | `"gestionar usuarios"` |
Requisitos:
1. Todas las clases reciben solo el parámetro `nombre`. `Usuario` lo guarda como atributo.
2. El constructor de **cada** clase llama primero a `super().__init__(nombre)` y **después** muestra `"Configurando <Clase>"`. `Usuario` no llama a `super()` y solo muestra su mensaje.
3. Cada clase tiene un método `permisos()` que devuelve la lista de permisos. Las subclases **no repiten** los permisos de sus padres: los obtienen con `super().permisos()` y les añaden el suyo.
4. `Usuario` tiene además un método `puede(accion)` que devuelve `True` si la acción está en `self.permisos()`.
```python
class Usuario:
    def __init__(self, nombre: str):
        self.nombre = nombre
        print("Configurando Usuario")  

    def permisos(self):
        return ["leer"]

    def puede(self, accion):
        return accion in self.permisos()


class Editor(Usuario):
    def __init__(self, nombre: str):
        super().__init__(nombre)       
        print("Configurando Editor")

    def permisos(self):
        return super().permisos() + ["editar"]


class Moderador(Usuario):
    def __init__(self, nombre: str):
        super().__init__(nombre)       
        print("Configurando Moderador")

    def permisos(self):
        return super().permisos() + ["borrar comentarios"]


class Administrador(Editor, Moderador):
    def __init__(self, nombre: str):
        super().__init__(nombre)       
        print("Configurando Administrador")

    def permisos(self):
        return super().permisos() + ["gestionar usuarios"]


admin = Administrador("Marina")
print(admin.permisos())
print(admin.puede("borrar comentarios"), admin.puede("borrar la base de datos"))
print([clase.__name__ for clase in Administrador.__mro__])
```
**Parte B. Probar la clase**
```python
admin = Administrador("Marina")
print(admin.permisos())
print(admin.puede("borrar comentarios"), admin.puede("borrar la base de datos"))
print([clase.__name__ for clase in Administrador.__mro__])
```
**Salida**
```
Configurando Usuario
Configurando Moderador
Configurando Editor
Configurando Administrador
['leer', 'borrar comentarios', 'editar', 'gestionar usuarios']
True False
['Administrador', 'Editor', 'Moderador', 'Usuario', 'object']
```
**Parte C. Preguntas**
1. ¿Por qué `"Configurando Usuario"` aparece **una sola vez**, si `Editor` y `Moderador` llaman los dos a `super().__init__()`?<br>
Porque super() no llama directamente al padre, sino a la siguiente clase en el MRO (Admin $\rightarrow$ Editor $\rightarrow$ Moderador $\rightarrow$ Usuario). Es una fila india única: la cadena pasa por cada clase exactamente una vez, por lo que Usuario solo se ejecuta al final.
2. Cambia temporalmente `Editor.permisos()` para que devuelva directamente `["leer", "editar"]`, sin usar `super()`. ¿Qué permiso pierde el administrador? ¿Por qué?<br>
Permiso que pierde: "borrar comentarios" (el de Moderador).

Por qué: Rompe la cadena del MRO. En lugar de pasarle el turno a Moderador, Editor devuelve la lista directamente y la ejecución nunca llega a Moderador.permisos().

3. Cambia el orden de la herencia a `class Administrador(Moderador, Editor)`. ¿Qué cambia en la salida?<br>
Se invierte el orden de esas dos clases en el MRO:

Los mensajes de configuración intercambian su orden (Moderador se imprime antes que Editor).

En la lista final, los permisos aparecen intercambiados: ['leer', 'editar', 'borrar comentarios', 'gestionar usuarios'].

# Sección 8: Refactorización: de código espagueti a clases

Una agencia de viajes tiene un programa que **funciona**, pero está escrito todo seguido. Tiene listas con posiciones difíciles de recordar, muchos `if/elif` según el tipo de reserva y cálculos repetidos. Cada vez que la agencia quiere vender un nuevo tipo de reserva hay que tocar el programa en varios sitios.

Tu tarea es **reorganizarlo usando clases, objetos, herencia y polimorfismo**, sin cambiar lo que muestra por pantalla.

### Parte A. Analizar el código original

Copia el código, ejecútalo y anota su salida. **No lo modifiques todavía.**
```python
# Programa original de la agencia de viajes
# Cada reserva: [tipo, cliente, cantidad, precio_unitario, destino]
reservas = [
    ["vuelo", "Ana López", 2, 120.0, "Madrid-Roma"],
    ["hotel", "Luis Pérez", 3, 85.0, "Hotel Mar Azul"],
    ["tren", "Marta Gil", 1, 45.0, "Madrid-Sevilla"],
    ["vuelo", "Pablo Ruiz", 1, 300.0, "Madrid-Nueva York"],
    ["hotel", "Eva Sanz", 2, 140.0, "Hotel Centro"],
]

total = 0
for r in reservas:
    if r[0] == "vuelo":
        precio = r[2] * r[3]
        precio = precio + 25
        if r[3] > 200:
            precio = precio + r[2] * 30
        print("VUELO | " + r[1] + " | " + r[4] + " | " + str(r[2]) + " pasajeros | " + str(round(precio, 2)) + " €")
    elif r[0] == "hotel":
        precio = r[2] * r[3]
        if r[2] >= 3:
            precio = precio * 0.9
        precio = precio + r[2] * 1.5
        print("HOTEL | " + r[1] + " | " + r[4] + " | " + str(r[2]) + " noches | " + str(round(precio, 2)) + " €")
    elif r[0] == "tren":
        precio = r[2] * r[3]
        print("TREN | " + r[1] + " | " + r[4] + " | " + str(r[2]) + " billetes | " + str(round(precio, 2)) + " €")
    total = total + precio

print("TOTAL AGENCIA: " + str(round(total, 2)) + " €")

# Contar reservas de más de 200 €: hay que repetir todos los cálculos
caras = 0
for r in reservas:
    if r[0] == "vuelo":
        precio = r[2] * r[3] + 25
        if r[3] > 200:
            precio = precio + r[2] * 30
    elif r[0] == "hotel":
        precio = r[2] * r[3]
        if r[2] >= 3:
            precio = precio * 0.9
        precio = precio + r[2] * 1.5
    elif r[0] == "tren":
        precio = r[2] * r[3]
    if precio > 200:
        caras = caras + 1

print("Reservas de más de 200 €: " + str(caras))
```

Las reglas de precio que esconde el código son:

| Tipo | Cantidad significa | Cálculo del precio |
| --- | --- | --- |
| Vuelo | pasajeros | pasajeros × precio + 25 € de tasas. Si el billete cuesta más de 200 €, se suman 30 € por pasajero. |
| Hotel | noches | noches × precio. Con 3 noches o más, un 10 % de descuento. Después se suma 1.5 € por noche de tasa turística. |
| Tren | billetes | billetes × precio. |

Antes de programar, responde:

1. ¿Qué significan `r[2]` y `r[3]`? ¿Es fácil saberlo sin leer el comentario?<br>
r[2] representa la cantidad (número de pasajeros, noches o billetes) y r[3] representa el precio unitario.

No es nada fácil saberlo: son "números mágicos" e índices posicionales sin ningún significado semántico.
2. ¿En cuántos sitios distintos está escrita la regla del precio de un hotel?<br>
En 2 sitios: primero en el bucle que imprime y suma el total, y luego duplicada en el bucle que cuenta las reservas mayores de 200 €.
3. Si mañana la agencia vende **cruceros**, ¿cuántas partes del programa habría que tocar?<br>
Habría que tocar al menos 3 partes: añadir un nuevo elif en el primer bucle (cálculo e impresión), otro elif en el segundo bucle (conteo de reservas caras) y en la lista de datos inicial.

### Parte B. Crear la superclase

Crea una clase `Reserva` con:

- **Atributos:** `cliente`, `destino`, `cantidad` y `precio_unitario`.
- **Método `precio_base()`:** devuelve cantidad × precio unitario.
- **Método `precio_total()`:** en la superclase devuelve el precio base.
- **Método `unidad()`:** devuelve el texto de la unidad, por ejemplo `"unidades"`.
- **Método `__str__`:** devuelve la línea completa con el formato del programa original. El tipo (`VUELO`, `HOTEL`…) se obtiene a partir del nombre de la clase, y la unidad, con `unidad()`.
```python
class Reserva:
    def __init__(self, cliente, destino, cantidad, precio_unitario):
        self.cliente = cliente
        self.destino = destino
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def precio_base(self):
        return self.cantidad * self.precio_unitario

    def precio_total(self):
        return self.precio_base()

    def unidad(self):
        return "unidades"

    def __str__(self):
        tipo = type(self).__name__.replace("Reserva", "").upper()
        return (
            f"{tipo} | {self.cliente} | {self.destino} | "
            f"{self.cantidad} {self.unidad()} | {round(self.precio_total(), 2)} €"
        )
```
### Parte C. Crear las subclases

Crea `ReservaVuelo`, `ReservaHotel` y `ReservaTren`. Cada una debe:

- sobrescribir `unidad()`;
- sobrescribir `precio_total()` **solo si lo necesita**, reutilizando `precio_base()` o `super().precio_total()` en lugar de repetir la multiplicación.

Pista para el tipo: si la clase se llama `ReservaVuelo`, puedes obtener `"VUELO"` con `type(self).__name__.replace("Reserva", "").upper()`.
```python
class ReservaVuelo(Reserva):
    def unidad(self):
        return "pasajeros"

    def precio_total(self):
        precio = self.precio_base() + 25
        if self.precio_unitario > 200:
            precio += self.cantidad * 30
        return precio


class ReservaHotel(Reserva):
    def unidad(self):
        return "noches"

    def precio_total(self):
        precio = self.precio_base()
        if self.cantidad >= 3:
            precio *= 0.9
        precio += self.cantidad * 1.5
        return precio


class ReservaTren(Reserva):
    def unidad(self):
        return "billetes"
```
### Parte D. Crear una clase que agrupe las reservas (composición)

Crea una clase `Agencia` que **contenga** una lista de reservas y tenga estos métodos:

- `agregar(reserva)`;
- `mostrar()`, que imprime cada reserva;
- `total()`, que devuelve la suma de los precios totales;
- `contar_superiores_a(importe)`, que devuelve cuántas reservas superan ese importe.
```python
class Agencia:
    def __init__(self):
        self.reservas = []

    def agregar(self, reserva):
        self.reservas.append(reserva)

    def mostrar(self):
        for reserva in self.reservas:
            print(reserva)

    def total(self):
        return sum(reserva.precio_total() for reserva in self.reservas)

    def contar_superiores_a(self, importe):
        return sum(1 for reserva in self.reservas if reserva.precio_total() > importe)
```
### Parte E. Reescribir el programa principal

```python
agencia = Agencia()
agencia.agregar(ReservaVuelo("Ana López", "Madrid-Roma", 2, 120.0))
agencia.agregar(ReservaHotel("Luis Pérez", "Hotel Mar Azul", 3, 85.0))
agencia.agregar(ReservaTren("Marta Gil", "Madrid-Sevilla", 1, 45.0))
agencia.agregar(ReservaVuelo("Pablo Ruiz", "Madrid-Nueva York", 1, 300.0))
agencia.agregar(ReservaHotel("Eva Sanz", "Hotel Centro", 2, 140.0))

agencia.mostrar()
print(f"TOTAL AGENCIA:{round(agencia.total(), 2)} €")
print(f"Reservas de más de 200 €:{agencia.contar_superiores_a(200)}")
```

**Salida esperada** (idéntica a la del programa original)

```
VUELO | Ana López | Madrid-Roma | 2 pasajeros | 265.0 €
HOTEL | Luis Pérez | Hotel Mar Azul | 3 noches | 234.0 €
TREN | Marta Gil | Madrid-Sevilla | 1 billetes | 45.0 €
VUELO | Pablo Ruiz | Madrid-Nueva York | 1 pasajeros | 355.0 €
HOTEL | Eva Sanz | Hotel Centro | 2 noches | 283.0 €
TOTAL AGENCIA: 1182.0 €
Reservas de más de 200 €: 4
```

### Parte F. Ampliación

La agencia empieza a vender **cruceros**. La cantidad son los camarotes y el precio es camarotes × precio más un 12 % de tasas portuarias. Crea `ReservaCrucero` y añade esta reserva:

```python
agencia.agregar(ReservaCrucero("Jorge Vidal", "Crucero Mediterráneo", 1, 900.0))
```
```python
class ReservaCrucero(Reserva):
    def unidad(self):
        return "camarotes"

    def precio_total(self):
        return self.precio_base() * 1.12
```
**Salida** (solo las líneas nuevas o que cambian)

```
CRUCERO | Jorge Vidal | Crucero Mediterráneo | 1 camarotes | 1008.0 €
TOTAL AGENCIA: 2190.0 €
Reservas de más de 200 €: 5
```

### Restricciones

- En el programa final **no puede quedar ningún `if/elif` que pregunte por el tipo de reserva**.
- No se puede usar `isinstance()` para decidir cómo calcular el precio.
- El cálculo de cada tipo de reserva debe estar escrito **en un único sitio**.
- Para añadir el crucero **no debes modificar** ni `Reserva` ni `Agencia`.

**Pregunta final:** compara tu respuesta a la pregunta 3 de la Parte A con lo que has tenido que hacer en la Parte F. ¿Qué ha cambiado? <br>
En el código original había que buscar y modificar múltiples bloques condicionales (if/elif), arriesgando romper la lógica existente.

Con el diseño orientado a objetos:

Se aplica el Principio Abierto/Cerrado (Open/Closed Principle): el código está cerrado a modificación pero abierto a extensión.

Para incorporar los cruceros no se tocó ni una sola línea de Reserva ni de Agencia; únicamente se definió la clase ReservaCrucero y se instanció.

Todo el cálculo del crucero quedó encapsulado en un único sitio, sin condicionales y beneficiándose del polimorfismo.

# Sección 9: Ejercicio integrador: restaurante de comida a domicilio

Un restaurante quiere un pequeño programa para analizar los pedidos del día. Este ejercicio combina clases, herencia, polimorfismo, comprehensions, programación funcional y recursión.

### Parte A. Jerarquía de clases

1. Crea una superclase `Plato` con `nombre` y `precio`, un método `precio_final()` que devuelva el precio y un método `__str__` con el formato `Nombre - 12.50 €`, usando `precio_final()`.
2. Crea estas subclases:
    - `PlatoVegano`: tiene un 10 % de descuento sobre su precio;
    - `PlatoGourmet`: tiene un recargo fijo de 3 €.
```python
class Plato:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def precio_final(self):
        return self.precio

    def __str__(self):
        return f"{self.nombre} - {self.precio_final()} €"

class PlatoVegano(Plato):
    def __init__(self, nombre, precio):
        super().__init__(nombre, precio * 0.9)

class PlatoGourmet(Plato):
    def __init__(self, nombre, precio):
        super().__init__(nombre, precio + 3)
```
### Parte B. Datos del día

```python
pedidos = [
    {"cliente": "Ana",   "plato": PlatoVegano("Ensalada quinoa", 11.0),  "unidades": 2},
    {"cliente": "Luis",  "plato": Plato("Hamburguesa", 9.5),             "unidades": 1},
    {"cliente": "Marta", "plato": PlatoGourmet("Risotto trufa", 18.0),   "unidades": 1},
    {"cliente": "Ana",   "plato": Plato("Pizza margarita", 10.0),        "unidades": 3},
    {"cliente": "Pablo", "plato": PlatoVegano("Curry garbanzos", 12.0),  "unidades": 1},
]
```
### Parte C. Comprehensions

1. Una **lista** con el importe de cada pedido (`precio_final() × unidades`), redondeado a 2 decimales.
2. Un **set** con los clientes distintos, ordenado alfabéticamente al mostrarlo.
3. Un **diccionario** `nombre del plato → precio final` de todos los platos.
```python
importe_por_pedido = [round(pedido["plato"].precio_final() * pedido["unidades"], 2) for pedido in pedidos]

clientes_distintos = {pedido["cliente"] for pedido in pedidos}

precio_plato = {pedido["plato"].nombre: pedido["plato"].precio_final()  for pedido in pedidos}
```
### Parte D. Programación funcional

1. Con `filter()`, obtén los pedidos de **platos veganos**. Muestra el nombre del plato. Pista: `isinstance()`.
2. Con `map()` y `reduce()`, calcula la **facturación total** del día.
3. Crea una función `crear_filtro_minimo(minimo)` que devuelva otra función. Úsala para obtener los pedidos cuyo importe sea **igual o superior a 20 €** y muestra el nombre del cliente.
```python
pedidos_veganos = list(  # noqa: C417
    map(
        lambda pedido: pedido["plato"]. nombre
        ,
        filter(
            lambda pedido: isinstance(pedido["plato"], PlatoVegano),
            pedidos
        )
    )
)

from functools import reduce

facturacion_total = reduce(
    lambda acc, precio: acc + precio,
    map(  # noqa: C417
        lambda pedido: pedido["plato"].precio_final() * pedido["unidades"],
        pedidos
    ),
    0
)

def crear_filtro_minimo(minimo):
    return lambda pedidos: [pedido for pedido in pedidos if pedido["plato"].precio_final() * pedido["unidades"] >= minimo]
```
### Parte E. Recursión

Escribe una función recursiva `contar_unidades(pedidos)` que devuelva el total de unidades vendidas, **sin usar bucles**.
```python
def contar_unidades(pedidos):
    if not pedidos:
        return 0
    return pedidos[0]["unidades"] + contar_unidades(pedidos[1:])

pedidos_minimo_20_filtro = crear_filtro_minimo(20)
pedidos_minimo_20 = [pedido["cliente"] for pedido in pedidos_minimo_20_filtro(pedidos)]
print(pedidos_minimo_20)
```
### Parte F. Informe final
Muestra un informe con este aspecto:
```
=== CARTA DEL DÍA ===
Ensalada quinoa - 9.90 €
Hamburguesa - 9.50 €
Risotto trufa - 21.00 €
Pizza margarita - 10.00 €
Curry garbanzos - 10.80 €

Importes por pedido: [19.8, 9.5, 21.0, 30.0, 10.8]
Clientes distintos: ['Ana', 'Luis', 'Marta', 'Pablo']
Precios finales: {'Ensalada quinoa': 9.9, 'Hamburguesa': 9.5, 'Risotto trufa': 21.0, 'Pizza margarita': 10.0, 'Curry garbanzos': 10.8}
Platos veganos pedidos: ['Ensalada quinoa', 'Curry garbanzos']
Facturación total: 91.1 €
Pedidos de 20 € o más: ['Marta', 'Ana']
Unidades vendidas: 8
```
```python
print("=== CARTA DEL DÍA ===")
for pedido in pedidos:
    print(pedido["plato"])

print(f"\nImportes por pedido: {importe_por_pedido}")
print(f"Clientes distintos: {clientes_distintos}")
print(f"Precios finales: {precio_plato}")
print(f"Platos veganos pedidos: {pedidos_veganos}")
print(f"Facturación total: {facturacion_total} €")
pedidos_minimo_20_filtro = crear_filtro_minimo(20)
pedidos_minimo_20 = [pedido["cliente"] for pedido in pedidos_minimo_20_filtro(pedidos)]
print(pedidos_minimo_20)
print(f"Unidades vendidas: {contar_unidades(pedidos)}")
```

**Pregunta final:** si mañana el restaurante añade una clase `PlatoInfantil` con un precio fijo de 6 €, ¿qué partes del programa tendrías que cambiar y cuáles funcionarían sin tocarlas? Justifica tu respuesta.<br>
Tan solo habría que añadir una clase nueva y definir en ella con una constante de clase el precio fijo, el cual se pasaria siempre al constructor en el parámetro precio para la llamada con super() a la clase padre. El resto, como el método de precio_final() seguiría funcionando sin problema ya que hereda de la clase padre igual que la otra, y gracias al polimorfismo se podría usar el método con cualquiera de las clases sin conocer el tipo de objeto que esta hjaciendo la llamada.

# Sección 10: Programación Modular

### Ejercicio 10.1: Del notebook a un proyecto modular
#### Contexto

<aside>

**Hoteles Brisa** es una cadena con tres hoteles: *Costa Azul*, *Sierra Nevada* y *Centro Histórico*. Un analista de revenue ha preparado en un notebook el **informe de ingresos por hotel**:

1. Lee las reservas del día, que llegan en formato CSV.
2. Descarta las reservas con el número de noches o el precio vacíos o mal escritos.
3. Descarta las reservas anuladas.
4. Calcula el importe de cada reserva: noches × precio por noche, con un **10 % de descuento para los socios** del programa de fidelización, más una **tasa turística de 2,50 € por noche** (la tasa no tiene descuento).
5. Suma noches e ingresos por hotel, ordena de mayor a menor ingreso y calcula el **ingreso medio por noche**.
6. Muestra el informe por pantalla y lo guarda en `informe_hoteles.csv`.

La dirección quiere que el informe se ejecute **automáticamente cada noche**. El trabajo consiste en convertir el notebook en un proyecto Python modular que haga **exactamente lo mismo**.

</aside>

#### El notebook `informe_hoteles.ipynb`

<aside>



</aside>

**Celda [1]** · Cargar los datos

```python
datos = """id,cliente,hotel,tipo,noches,precio_noche,estado
R001, Carmen Vidal ,costa azul,socio,3,95.00,confirmada
R002,Andrés Molina,SIERRA NEVADA,general,2,120.00,anulada
R003,Lucía Ferrer,Costa Azul,general,5,95.00,confirmada
R004,Raúl Ortega,centro histórico,socio,,80.00,confirmada
R005,Nuria Campos,Sierra Nevada,general,4,120.00,check-out
R006,Tomás Reyes,centro histórico,general,1,8O.00,confirmada
R007,Irene Navarro,Centro Histórico,socio,2,80.00,confirmada
R008,Óscar Prieto,sierra nevada,socio,3,120.00,ANULADA
R009,Paula Serrano,Sierra Nevada,general,2,135.50,confirmada"""
lineas = datos.split("\n")[1:]
print("Reservas leídas:", len(lineas))
```

```
Reservas leídas: 9
```

**Celda [2]** · Limpiar y descartar errores

```python
reservas = []
errores = []
for l in lineas:
    c = [x.strip() for x in l.split(",")]
    try:
        n = int(c[4])
        p = float(c[5])
        reservas.append([c[0], c[1].title(), c[2].title(), c[3].lower(), n, p, c[6].lower()])
    except ValueError:
        errores.append(c[0])
print("Reservas con errores:", errores)
```

```
Reservas con errores: ['R004', 'R006']
```

> En `R006` el precio está escrito con una letra **O** en lugar de un cero: `8O.00`.
> 

**Celda [3]** · Quitar las reservas anuladas

```python
anuladas = [r[0] for r in reservas if r[6] == "anulada"]
reservas = [r for r in reservas if r[6] != "anulada"]
print("Reservas anuladas:", anuladas)
print("Reservas válidas:", len(reservas))
```

```
Reservas anuladas: ['R002', 'R008']
Reservas válidas: 5
```

**Celda [4]** · Calcular el importe de cada reserva

```python
def es_socio(r):
    return r[3] == "socio"

for r in reservas:
    base = r[4] * r[5]
    if es_socio(r):
        base = base * 0.90
    r.append(round(base + 2.50 * r[4], 2))
print(reservas[0])
```

```
['R001', 'Carmen Vidal', 'Costa Azul', 'socio', 3, 95.0, 'confirmada', 264.0]
```

**Celda [5]** · Agregar por hotel

```python
ingresos = {}
noches = {}
for r in reservas:
    ingresos[r[2]] = round(ingresos.get(r[2], 0) + r[7], 2)
    noches[r[2]] = noches.get(r[2], 0) + r[4]
ingresos = dict(sorted(ingresos.items(), key=lambda x: x[1], reverse=True))
```

**Celda [6]** · Mostrar el informe

```python
print("Informe de ingresos por hotel:")
for h, t in ingresos.items():
    print(f"  {h:<17}{noches[h]:>3} noches {t:>9.2f} €   media/noche {t/noches[h]:>7.2f} €")
print(f"  {'TOTAL':<17}{sum(noches.values()):>3} noches {sum(ingresos.values()):>9.2f} €")
```

```
Informe de ingresos por hotel:
  Sierra Nevada      6 noches    766.00 €   media/noche  127.67 €
  Costa Azul         8 noches    751.50 €   media/noche   93.94 €
  Centro Histórico   2 noches    149.00 €   media/noche   74.50 €
  TOTAL             16 noches   1666.50 €
```

**Celda [7]** · Guardar el informe en CSV

```python
with open("informe_hoteles.csv", "w", encoding="utf-8") as f:
    f.write("hotel,noches,ingresos\n")
    for h, t in ingresos.items():
        f.write(f"{h},{noches[h]},{t}\n")
print("Informe guardado en informe_hoteles.csv")
```

```
Informe guardado en informe_hoteles.csv
```

Contenido de `informe_hoteles.csv`:

```
hotel,noches,ingresos
Sierra Nevada,6,766.0
Costa Azul,8,751.5
Centro Histórico,2,149.0
```

### Parte A · Diagnóstico del notebook

Antes de escribir código, completar esta tabla con **al menos cinco problemas** concretos del notebook, indicando la celda donde se ve cada uno. Usar como guía la tabla de la Sección 2 del Ejemplo 9.2.

| Problema en el notebook | Dónde se ve (celda y línea) | Consecuencia en producción |
| --- | --- | --- |
| Ausencia de encapsulación para reutilización y testing | Celda 2 (bucle for l in lineas:) y Celda 4 (bucle for r in reservas:) |La lógica de limpieza, cálculo de precios y agregación no está encapsulada en funciones independientes. No se pueden probar casos aislados ni reutilizar la limpieza en otro informe sin copiar y pegar el código. |
| Uso de variables globales e impureza funcional | Celda 2 (reservas = [], errores = []), Celda 3 y Celda 5 | Las variables estado mutan a lo largo de las celdas. Cualquier celda puede alterar reservas, lo que hace el código impredecible, difícil de testear y propenso a errores en ejecuciones automatizadas. |
| Datos sin estructura semántica (uso de índices posicionales): ilegibilidad | Celda 4 (r[3] == "socio", r[4] * r[5]) y Celda 5 (r[7]) | Una reserva es una lista anónima. Nadie recuerda qué significa r[7] o r[4]. Añadir o quitar un campo en la extracción rompería toda la lógica posterior. |
| Números "mágicos" repartidos por el código | Celda 4 (0.90 y 2.50) y Celda 3 ("anulada") | Las reglas de negocio (descuento, tasa turística y estado de cancelación) están ocultas ("hardcoded") en la lógica. Si estas políticas cambian, hay que buscar y modificar el código línea a línea. |
| Definición de funciones (reglas de negocio) acopladas en medio del flujo de ejecución | Celda 4 (def es_socio(r): return r[3] == "socio") | La regla que define qué es un "socio" está escondida justo antes de usarse y acoplada a un índice rígido (r[3]). Si otro módulo necesita saber si un cliente es socio (por ejemplo, para enviarle un email de bienvenida), no puede importar esta función. Además, ensucia el flujo principal (mezcla qué se calcula con cómo se estructura un cliente) |

---

### Parte B · Tabla de correspondencia
| Celda del notebook | Módulo de producción | Función / clase / constante |
| :--- | :--- | :--- |
| **Celda 1: cargar los datos** | `extraccion.py` | `leer_lineas(texto)` |
| **Celda 2: limpiar y descartar errores** | `transformacion.py` | `parsear(linea)`, `es_valida(campos)`, `a_reserva(campos)` |
| **Celda 3: quitar anuladas** | `transformacion.py` | `transformar(lineas)` |
| **Celda 4: calcular importes** | `modelos.py` | Clase `Reserva` (`@property es_socio`, `@property importe_total`) |
| **Celda 5: agregar por hotel** | `carga.py` | Clase `InformeHoteles` (`por_hotel()`, `total()`) |
| **Celda 6: mostrar el informe** | `main.py` | `mostrar_informe(resultado)` |
| **Celda 7: guardar en CSV** | `carga.py` | `exportar_csv(informe, ruta)` |
| **0.90, 2.50, "anulada", "socio", nombre del CSV** | `config.py` | Constantes (ej. `DESCUENTO_SOCIO`, `TASA_TURISTICA`, `ESTADO_ANULADA`, `TIPO_SOCIO`, `ARCHIVO_SALIDA`) |

#### Parte C · El proyecto modular

### Estructura mínima exigida

```
hoteles_etl/
├── main.py                 ← punto de entrada
└── etl/                    ← paquete del pipeline
    ├── __init__.py         ← recepción del paquete
    ├── config.py           ← reglas de negocio y parámetros
    ├── modelos.py          ← clase Reserva
    ├── extraccion.py       ← E: obtener las líneas en bruto
    ├── transformacion.py   ← T: parsear, validar, convertir, filtrar
    ├── carga.py            ← L: clase InformeHoteles + exportar a CSV
    └── orquestador.py      ← une E, T y L en el orden correcto
```

### Requisitos por módulo

| Módulo | Requisitos |
| --- | --- |
| `config.py` | Solo constantes en mayúsculas: descuento de socio, tasa turística por noche, estado de anulación, tipo de cliente socio y nombre del fichero de salida. Ningún otro módulo puede tener esos valores escritos «a mano» |
| `modelos.py` | Clase `Reserva` con atributos con nombre (`id_reserva`, `cliente`, `hotel`, `tipo`, `noches`, `precio_noche`, `estado`). Una `@property` `es_socio` y una `@property` `importe_total` que **se calcula** al pedirla (no se guarda como columna). Método `__repr__` |
| `extraccion.py` | Función `leer_lineas(texto)` que devuelve las líneas sin la cabecera |
| `transformacion.py` | Funciones **puras**: `parsear(linea)`, `es_valida(campos)`, `a_reserva(campos)` y `transformar(lineas)`. `transformar()` devuelve las reservas activas, los ids con errores y los ids anulados. Usar al menos un `map()`, un `filter()` con `lambda` y una comprehension |
| `carga.py` | Clase `InformeHoteles` con `cargar(reservas)`, `__len__`, `por_hotel()` (devuelve, ordenado de mayor a menor ingreso, un diccionario `{hotel: (noches, ingresos)}`) y `total()`. Función `exportar_csv(informe, ruta)` que genera el CSV |
| `orquestador.py` | Función `ejecutar_pipeline(texto)` que devuelve un diccionario con `leidas`, `errores`, `anuladas` e `informe` |
| `__init__.py` | Expone `ejecutar_pipeline` y `exportar_csv`. Define `__version__ = "1.0.0"` y `__all__` |
| `main.py` | Contiene los datos de entrada, una función `mostrar_informe(resultado)`, una función `main()` y el bloque `if __name__ == "__main__":`. **Solo importa del paquete `etl`**, nunca de sus módulos internos |

### Reglas de importación

- Dentro del paquete `etl` se usan **imports relativos** (`from .config import TASA_TURISTICA`).
- Desde `main.py` se usan **imports absolutos** a través de la recepción (`from etl import ejecutar_pipeline, exportar_csv`).
- No puede haber **imports circulares**: el sentido de las dependencias es `config` → `modelos` → `transformacion` / `carga` → `orquestador` → `__init__` → `main`.

---

#### Parte D · Ejecución y comprobación

Desde la carpeta del proyecto:

```powershell
cd hoteles_etl
python main.py
```
## Codigo
`etl/config.py`
```python
DESCUENTO_SOCIO = 0.90

TASA_TURISTICA = 2.50

ESTADO_ANULADA = "anulada"

TIPO_SOCIO = "socio"

ARCHIVO_SALIDA = "informe_hoteles.csv"
```
`etl/modelos.py`
```python
from .config import DESCUENTO_SOCIO, TASA_TURISTICA, TIPO_SOCIO


class Reserva:
    def __init__(self,id_reserva, cliente, hotel, tipo, noches, precio_noche, estado):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.hotel = hotel
        self.tipo = tipo
        self.noches = noches
        self.precio_noche = precio_noche
        self.estado = estado

    @property
    def es_socio(self):
        return self.tipo == TIPO_SOCIO

    @property
    def importe_total(self):
        precio_base = self.noches * self.precio_noche
        if self.es_socio:
            return round(precio_base * DESCUENTO_SOCIO + self.noches * TASA_TURISTICA, 2)
        return round(precio_base + self.noches * TASA_TURISTICA, 2)

    def __repr__(self):
        return f"Reserva({self.id_reserva}, {self.cliente}, {self.hotel}, {self.importe_total} €)"
```
`etl/extraccion.py`
```python
def leer_lineas(texto):
    return texto.strip().split("\n")[1:]
```
`etl/transformacion.py`
```python
from .config import ESTADO_ANULADA
from .modelos import Reserva


def parsear(linea):
    return [campo.strip() for campo in linea.split(",")]

def es_valida(campos):
    if len(campos) != 7:
        return False
    try:
        int(campos[4])    
        float(campos[5])  
        return True       
    except ValueError:
        return False      

def a_reserva(campos):
    id_reserva, cliente, hotel, tipo, noches, precio_noche, estado = campos
    return Reserva(
        id_reserva=id_reserva,
        cliente=cliente.title(),
        hotel=hotel.title(),
        tipo=tipo.lower(),
        noches=int(noches),
        precio_noche=float(precio_noche),
        estado=estado.lower()
    )

def transformar(lineas):
    registros = list(map(parsear, lineas))
    
    errores = [r[0] for r in registros if not es_valida(r)]
    
    todas_las_reservas = [a_reserva(r) for r in registros if es_valida(r)]
    
    anuladas = [r.id_reserva for r in todas_las_reservas if r.estado == ESTADO_ANULADA]
    
    activas = list(filter(lambda r: r.estado != ESTADO_ANULADA, todas_las_reservas))
    
    return activas, errores, anuladas
```
`etl/carga.py`
```python
"""Carga: clase InformeHoteles + exportar a CSV."""

class InformeHoteles:
    def __init__(self):
        # Esta lista guardará los objetos Reserva que pasaron el filtro
        self._reservas = []

    def cargar(self, reservas):
        # Extendemos nuestra lista interna con las reservas válidas
        self._reservas.extend(reservas)

    def __len__(self):
        # Permite hacer un len(informe) en el orquestador o en el main
        return len(self._reservas)

    def por_hotel(self):
        # Usamos la misma lógica del notebook, pero sacando los datos del objeto
        ingresos_temp = {}
        noches_temp = {}
        
        for r in self._reservas:
            # En vez de r[2] usamos r.hotel, y en vez de r[4] usamos r.noches
            ingresos_temp[r.hotel] = round(ingresos_temp.get(r.hotel, 0) + r.importe_total, 2)
            noches_temp[r.hotel] = noches_temp.get(r.hotel, 0) + r.noches
            
        # El enunciado pide devolver un diccionario en formato {hotel: (noches, ingresos)}
        diccionario_unido = {}
        for hotel in ingresos_temp:  # noqa: PLC0206
            diccionario_unido[hotel] = (noches_temp[hotel], ingresos_temp[hotel])
            
        # Ordenamos de mayor a menor ingreso. 
        # item[1] es la tupla (noches, ingresos), así que item[1][1] es el ingreso.
        ordenado = dict(sorted(diccionario_unido.items(), key=lambda item: item[1][1], reverse=True))
        
        return ordenado

    def total(self):
        # Una pequeña ayuda extra para no repetir código luego
        total_noches = sum(r.noches for r in self._reservas)
        total_ingresos = round(sum(r.importe_total for r in self._reservas), 2)
        return total_noches, total_ingresos


def exportar_csv(informe, ruta):
    # Ya no dependemos de variables globales, le pasamos el objeto 'informe'
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("hotel,noches,ingresos\n")
        # .items() nos dará el nombre del hotel y la tupla (noches, ingresos)
        for hotel, (noches, ingresos) in informe.por_hotel().items():  # noqa: FURB122
            f.write(f"{hotel},{noches},{ingresos}\n")
```
`etl/orquestador.py`
```python
"""Orquestador: une E, T y L en el orden correcto."""

# Imports relativos dentro del paquete
from .extraccion import leer_lineas
from .transformacion import transformar
from .carga import InformeHoteles

def ejecutar_pipeline(texto):
    # 1. Extracción (E)
    lineas = leer_lineas(texto)
    
    # 2. Transformación (T)
    activas, errores, anuladas = transformar(lineas)
    
    # 3. Carga (L)
    informe = InformeHoteles()
    informe.cargar(activas)
    
    # Devolvemos exactamente el diccionario que pide el enunciado
    return {
        "leidas": len(lineas),
        "errores": errores,
        "anuladas": anuladas,
        "informe": informe
    }
```
`etl/__init__.py`
```python
"""Recepción del paquete ETL."""

# Traemos las funciones clave y la constante del archivo de salida
from .carga import exportar_csv
from .config import ARCHIVO_SALIDA
from .orquestador import ejecutar_pipeline

__version__ = "1.0.0"

# __all__ define qué se exporta cuando alguien hace: from etl import *
__all__ = ["ejecutar_pipeline", "exportar_csv", "ARCHIVO_SALIDA"]  # noqa: RUF022

```
`main.py`
```python
"""Punto de entrada del pipeline de hoteles."""

# Importamos solo del paquete, nunca de los internos
from etl import ejecutar_pipeline, exportar_csv, ARCHIVO_SALIDA

# Los datos en bruto simulan lo que llegaría de una API o base de datos
DATOS = """id,cliente,hotel,tipo,noches,precio_noche,estado
R001, Carmen Vidal ,costa azul,socio,3,95.00,confirmada
R002,Andrés Molina,SIERRA NEVADA,general,2,120.00,anulada
R003,Lucía Ferrer,Costa Azul,general,5,95.00,confirmada
R004,Raúl Ortega,centro histórico,socio,,80.00,confirmada
R005,Nuria Campos,Sierra Nevada,general,4,120.00,check-out
R006,Tomás Reyes,centro histórico,general,1,8O.00,confirmada
R007,Irene Navarro,Centro Histórico,socio,2,80.00,confirmada
R008,Óscar Prieto,sierra nevada,socio,3,120.00,ANULADA
R009,Paula Serrano,Sierra Nevada,general,2,135.50,confirmada"""

def mostrar_informe(resultado):
    # Imprimimos los contadores
    print("Reservas leídas:", resultado["leidas"])
    print("Reservas con errores:", resultado["errores"])
    print("Reservas anuladas:", resultado["anuladas"])
    # len(resultado["informe"]) funciona gracias al método __len__ que creamos en carga.py
    print("Reservas válidas:", len(resultado["informe"]))
    
    print("Informe de ingresos por hotel:")
    informe = resultado["informe"]
    
    # Recorremos el diccionario que devuelve por_hotel()
    for hotel, (noches, ingresos) in informe.por_hotel().items():
        media = ingresos / noches
        # Formateo clavado a la salida original del notebook
        print(f"  {hotel:<17}{noches:>3} noches {ingresos:>9.2f} €   media/noche {media:>7.2f} €")
        
    # Totales
    total_noches, total_ingresos = informe.total()
    print(f"  {'TOTAL':<17}{total_noches:>3} noches {total_ingresos:>9.2f} €")

def main():
    # 1. Ejecutamos todo el pipeline
    resultado = ejecutar_pipeline(DATOS)
    
    # 2. Mostramos por pantalla
    mostrar_informe(resultado)
    
    # 3. Guardamos el CSV
    exportar_csv(resultado["informe"], ARCHIVO_SALIDA)
    print(f"Informe guardado en {ARCHIVO_SALIDA}")

if __name__ == "__main__":
    main()
```
`pruebas_manuales.py`
```python
from etl.transformacion import a_reserva, es_valida, parsear

print(es_valida(parsear("R010,Eva Lara,costa azul,general,2,95.00,confirmada")))
print(es_valida(parsear("R011,Eva Lara,costa azul,general,2,95,50,confirmada")))
print(es_valida(parsear("R012,Eva Lara,costa azul,general,,95.00,confirmada")))

print(a_reserva(parsear("R013, Eva Lara ,COSTA AZUL,Socio,2,100.00,confirmada")).importe_total)

"""
EXPLICACIÓN DEL CASO R011 (PRECIO CON COMA DECIMAL):

En el notebook original no se comprobaba cuántos campos salían tras separar por comas. 
Al hacer split(",") sobre una línea con "95,50", la línea se cortaba en 8 trozos:
['R011', 'Eva Lara', 'costa azul', 'general', '2', '95', '50', 'confirmada']

El try...except del notebook leía:
- Noches: c[4] -> int('2') = 2
- Precio: c[5] -> float('95') = 95.0  (¡No daba error de ValueError!)
- Estado: c[6] -> '50' (Y la palabra 'confirmada' quedaba ignorada en c[7]).

Como float('95') es válido, el notebook habría aceptado la reserva con un precio falso 
de 95.0. El importe total equivocado que habría sumado a los ingresos sería:
(2 noches * 95.0 €) + (2 noches * 2.50 €) = 195.0 €

En nuestro proyecto modular, esto se bloquea y devuelve False porque en la función 
es_valida() añadimos la regla de seguridad: `if len(campos) != 7: return False`. 
Como esta línea se partió en 8 campos por culpa de la coma, se detecta y se rechaza.
"""
```
**Salida esperada** (debe ser **idéntica** a la del notebook, sin la fila de la celda 4):
```
Reservas leídas: 9
Reservas con errores: ['R004', 'R006']
Reservas anuladas: ['R002', 'R008']
Reservas válidas: 5
Informe de ingresos por hotel:
  Sierra Nevada      6 noches    766.00 €   media/noche  127.67 €
  Costa Azul         8 noches    751.50 €   media/noche   93.94 €
  Centro Histórico   2 noches    149.00 €   media/noche   74.50 €
  TOTAL             16 noches   1666.50 €
Informe guardado en informe_hoteles.csv
```

El fichero `informe_hoteles.csv` generado debe tener **el mismo contenido** que el del notebook.

#### Ejercicio 10.2: Mini aplicación con paquetes y subpaquetes

#### Enunciado

Diseñar y programar una **mini aplicación de temática libre** cuyo código esté organizado en **paquetes y subpaquetes**. La aplicación debe seguir la forma modular y ejecutarse desde un único `main.py`.

**Requisito estructural mínimo:**

- Al menos **3 paquetes** de primer nivel.
- Al menos **2 subpaquetes dentro de cada paquete**.
- Al menos **1 módulo con código en cada subpaquete**.
<aside>

Los tres paquetes (`carta`, `comandas`, `caja`) pueden colgar de un **paquete raíz** (`restaurante`) o estar directamente al lado de `main.py`. Las dos opciones son válidas; con paquete raíz los imports quedan `from restaurante.caja.calculos.impuestos import ...`.

</aside>

---

#### Pruebas propias de los módulos

- Al menos **3 módulos** incluyen un bloque `if __name__ == "__main__":` con pruebas propias que imprimen resultados.
### Estructura
```
app_asistente/
├── main.py
├── asistente/                       ← paquete raíz de la aplicación
│   ├── __init__.py
│   ├── comunicacion/                ← paquete 1
│   │   ├── __init__.py
│   │   ├── saludos/                 ← subpaquete 1.1
│   │   │   ├── __init__.py
│   │   │   └── hola.py              (función decir_hola)
│   │   └── despedidas/              ← subpaquete 1.2
│   │       ├── __init__.py
│   │       └── adios.py             (función decir_adios)
│   ├── utilidades/                  ← paquete 2
│   │   ├── __init__.py
│   │   ├── calculos/                ← subpaquete 2.1
│   │   │   ├── __init__.py
│   │   │   └── mates.py             (función sumar)
│   │   └── textos/                  ← subpaquete 2.2
│   │       ├── __init__.py
│   │       └── cadenas.py           (función a_mayusculas)
│   └── sistema/                     ← paquete 3
│       ├── __init__.py
│       ├── info/                    ← subpaquete 3.1
│       │   ├── __init__.py
│       │   └── datos.py             (función obtener_version)
│       └── config/                  ← subpaquete 3.2
│           ├── __init__.py
│           └── preferencias.py      (función obtener_idioma)
└── test_manuales.py                 (pruebas manuales independientes)
```
# Codigo:

## 1. Paquete: Comunicación

### app_asistente/asistente/__init__.py
```python
# Archivo vacío necesario para inicializar el paquete raíz
```

### app_asistente/asistente/comunicacion/__init__.py
```python
# Archivo vacío necesario para inicializar el paquete comunicacion
```

### app_asistente/asistente/comunicacion/saludos/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete saludos
```

### app_asistente/asistente/comunicacion/saludos/hola.py
```python
def decir_hola(nombre):
    return f"¡Hola, {nombre}! Bienvenido."

# Prueba propia exigida en el enunciado
if __name__ == "__main__":
    print("--- Prueba local de hola.py ---")
    print(decir_hola("Profesor"))
```

### app_asistente/asistente/comunicacion/despedidas/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete despedidas
```

### app_asistente/asistente/comunicacion/despedidas/adios.py
```python
def decir_adios(nombre):
    return f"¡Hasta la vista, {nombre}!"
```

---

## 2. Paquete: Utilidades

### app_asistente/asistente/utilidades/__init__.py
```python
# Archivo vacío necesario para inicializar el paquete utilidades
```

### app_asistente/asistente/utilidades/calculos/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete calculos
```

### app_asistente/asistente/utilidades/calculos/mates.py
```python
def sumar(a, b):
    return a + b

# Prueba propia exigida en el enunciado
if __name__ == "__main__":
    print("--- Prueba local de mates.py ---")
    print(f"La suma de 5 y 3 es: {sumar(5, 3)}")
```

### app_asistente/asistente/utilidades/textos/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete textos
```

### app_asistente/asistente/utilidades/textos/cadenas.py
```python
def a_mayusculas(texto):
    return texto.upper()
```

---

## 3. Paquete: Sistema

### app_asistente/asistente/sistema/__init__.py
```python
# Archivo vacío necesario para inicializar el paquete sistema
```

### app_asistente/asistente/sistema/info/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete info
```

### app_asistente/asistente/sistema/info/datos.py
```python
def obtener_version():
    return "v1.0.0"

# Prueba propia exigida en el enunciado
if __name__ == "__main__":
    print("--- Prueba local de datos.py ---")
    print(f"Versión actual: {obtener_version()}")
```

### app_asistente/asistente/sistema/config/__init__.py
```python
# Archivo vacío necesario para inicializar el subpaquete config
```

### app_asistente/asistente/sistema/config/preferencias.py
```python
def obtener_idioma():
    return "Español (ES)"
```

---

## 4. Ejecución y Pruebas (Raíz del proyecto)

### app_asistente/main.py
```python
"""Punto de entrada principal de la aplicación."""

# Importamos todas las funciones usando rutas absolutas desde el paquete raíz
from asistente.comunicacion.saludos.hola import decir_hola
from asistente.comunicacion.despedidas.adios import decir_adios
from asistente.utilidades.calculos.mates import sumar
from asistente.utilidades.textos.cadenas import a_mayusculas
from asistente.sistema.info.datos import obtener_version
from asistente.sistema.config.preferencias import obtener_idioma

def main():
    print("=== INICIANDO ASISTENTE ===")
    
    # Uso del paquete SISTEMA
    print(f"Sistema: {obtener_version()} | Idioma: {obtener_idioma()}")
    print("-" * 30)
    
    # Uso del paquete COMUNICACION
    print(decir_hola("Adrián"))
    
    # Uso del paquete UTILIDADES
    resultado_suma = sumar(10, 15)
    texto_formateado = a_mayusculas("esto era minúscula")
    
    print(f"Cálculo rápido: 10 + 15 = {resultado_suma}")
    print(f"Texto transformado: {texto_formateado}")
    
    print("-" * 30)
    print(decir_adios("Adrián"))
    print("=== FIN ===")

if __name__ == "__main__":
    main()
```

### app_asistente/test_manuales.py
```python
"""Pruebas manuales para comprobar los módulos del asistente por separado."""

# Importamos funciones específicas desde diferentes rutas de nuestro paquete
from asistente.comunicacion.saludos.hola import decir_hola
from asistente.utilidades.calculos.mates import sumar
from asistente.sistema.info.datos import obtener_version

def ejecutar_pruebas():
    print("--- INICIANDO PRUEBAS MANUALES ---")
    
    # Prueba 1: Módulo de saludos
    resultado_saludo = decir_hola("Tester")
    print(f"Prueba Saludo: {resultado_saludo} (Esperado: ¡Hola, Tester! Bienvenido.)")
    
    # Prueba 2: Módulo de matemáticas
    resultado_suma = sumar(50, 25)
    print(f"Prueba Suma: {resultado_suma} (Esperado: 75)")
    
    # Prueba 3: Módulo de sistema
    resultado_version = obtener_version()
    print(f"Prueba Versión: {resultado_version} (Esperado: v1.0.0)")
    
    print("--- PRUEBAS FINALIZADAS ---")

if __name__ == "__main__":
    ejecutar_pruebas()
```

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