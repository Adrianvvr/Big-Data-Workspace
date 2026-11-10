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

```
**Salida**
```
21.0
False
['Iván', 'Hugo', 'Raúl', 'Claudia', 'Sofía']
```

> La primera línea muestra `con_suplemento(18.5)` y la segunda, `es_larga(3.5)`.
>
# Sección 4: Recursión:

# Sección 5: Clases y objetos

# Sección 6: Sobrecarga de operadores y conversión de tipos

# Sección 7: Herencia, polimorfismo y herencia múltiple

# Sección 8: Refactorización: de código espagueti a clases

# Sección 9: Ejercicio integrador: restaurante de comida a domicilio

# Sección 10: Programación Modular
