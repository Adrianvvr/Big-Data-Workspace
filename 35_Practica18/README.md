# Práctica 18 · Programación modular y paquetes

Ejemplos de la Clase 22 organizados en carpetas ejecutables. Cada ejemplo incluye un enunciado breve y el código Python de la clase.

## Ejemplos

### Ejemplo 1.1 · Del script único al primer módulo

Una empresa de paquetería calcula el coste de cada envío con una tarifa base, un precio por kilo y un recargo para los envíos urgentes. Hasta ahora todo estaba en un único archivo, `monolito.py`. El departamento de atención al cliente y el de facturación necesitan la misma función de cálculo. En lugar de copiarla en cada programa, se saca a un módulo `tarifas.py`, y `main.py` lo importa.

Carpeta: [`ejemplo_1_1_primer_modulo/`](./ejemplo_1_1_primer_modulo/)

#### `main.py`

```python
import tarifas

pedidos = [("A-101", 2.0, False), ("A-102", 7.5, True), ("A-103", 0.5, False)]
for codigo, peso, urgente in pedidos:
    print(f"{codigo}:{tarifas.coste_envio(peso, urgente)} €")

print("Tarifa base:", tarifas.TARIFA_BASE)
```

#### `monolito.py`

```python
TARIFA_BASE = 3.50
PRECIO_POR_KG = 0.80
RECARGO_URGENTE = 0.25


def coste_envio(peso_kg, urgente=False):
    coste = TARIFA_BASE + peso_kg * PRECIO_POR_KG
    if urgente:
        coste = coste * (1 + RECARGO_URGENTE)
    return round(coste, 2)


pedidos = [("A-101", 2.0, False), ("A-102", 7.5, True), ("A-103", 0.5, False)]
for codigo, peso, urgente in pedidos:
    print(f"{codigo}:{coste_envio(peso, urgente)} €")
```

#### `tarifas.py`

```python
"""Tarifas de envío de la empresa de paquetería."""

TARIFA_BASE = 3.50
PRECIO_POR_KG = 0.80
RECARGO_URGENTE = 0.25


def coste_envio(peso_kg, urgente=False):
    coste = TARIFA_BASE + peso_kg * PRECIO_POR_KG
    if urgente:
        coste = coste * (1 + RECARGO_URGENTE)
    return round(coste, 2)
```

### Ejemplo 2.1 · Primer contacto: un módulo con una función y una clase

Crear un módulo es tan sencillo como crear un script: basta con escribir funciones o clases en un archivo `.py`. Se crea el módulo `saludos.py` con una función `saludar()` y una clase `Saludo` cuyo `__init__` muestra un mensaje. Desde `main.py`, en la misma carpeta, se usan de las dos formas básicas: importando el módulo completo y con `from ... import`.

Carpeta: [`ejemplo_2_1_modulo_saludos/`](./ejemplo_2_1_modulo_saludos/)

#### `main.py`

```python
# Forma 1: importar el módulo completo

import saludos

# Llamar a la función del módulo
saludos.saludar()

# Crear un objeto de la clase
objeto = saludos.Saludo()

# Llamar al método del objeto
objeto.saludar_persona("Ana")

from saludos import Saludo

objeto = Saludo()

objeto.saludar_persona("Ana")
```

#### `saludos.py`

```python
def saludar():
    print("Hola, te estoy saludando desde la función saludar() "
          "del módulo saludos")


class Saludo:
    def __init__(self):
        print("Hola, te estoy saludando desde el __init__ "
              "de la clase Saludo")
    
    def saludar_persona(self, nombre):
        print(f"Hola {nombre}, desde la clase Saludo")
```

### Ejemplo 2.2 · Un módulo de funciones financieras

El departamento de ventas de una cadena de electrodomésticos usa siempre los mismos cálculos: precio con IVA, aplicar un descuento y calcular el margen de beneficio. Se agrupan en un módulo `finanzas.py` de funciones puras (Clase 21) y constantes. Desde `main.py` se inspecciona el módulo como objeto y se usan sus funciones, incluso como argumento de `map()`.

Carpeta: [`ejemplo_2_2_modulo_finanzas/`](./ejemplo_2_2_modulo_finanzas/)

#### `finanzas.py`

```python
"""Funciones financieras del departamento de ventas."""

IVA_GENERAL = 0.21
IVA_REDUCIDO = 0.10


def con_iva(importe, tipo=IVA_GENERAL):
    return round(importe * (1 + tipo), 2)


def aplicar_descuento(importe, porcentaje):
    return round(importe * (1 - porcentaje / 100), 2)


def margen(precio_venta, coste):
    return round((precio_venta - coste) / precio_venta * 100, 1)
```

#### `main.py`

```python
import finanzas

print(type(finanzas))
print(finanzas.__name__)
print(finanzas.__doc__)
print([nombre for nombre in dir(finanzas) if not nombre.startswith("_")])

print(finanzas.con_iva(100))
print(finanzas.con_iva(100, finanzas.IVA_REDUCIDO))
print(finanzas.aplicar_descuento(250, 15))
print(finanzas.margen(150, 90), "%")

precios = [120.0, 45.5, 80.0]
print(list(map(finanzas.con_iva, precios)))
```

### Ejemplo 2.3 · Las formas de importar y el conflicto de nombres

La empresa de paquetería tiene dos módulos de tarifas, uno para envíos nacionales y otro para internacionales. Los dos tienen una función que se llama `calcular_coste()`. Se prueban las cuatro formas de importar y se provoca a propósito un conflicto de nombres.

Carpeta: [`ejemplo_2_3_formas_de_importar/`](./ejemplo_2_3_formas_de_importar/)

#### `envios_internacionales.py`

```python
"""Tarifas para envíos fuera de España."""

ZONA = "internacional"


def calcular_coste(peso_kg):
    return round(12.00 + peso_kg * 2.50, 2)
```

#### `envios_nacionales.py`

```python
"""Tarifas para envíos dentro de España."""

ZONA = "nacional"


def calcular_coste(peso_kg):
    return round(4.00 + peso_kg * 0.60, 2)
```

#### `main.py`

```python
# 1. import modulo
import envios_nacionales

print("1.", envios_nacionales.ZONA, envios_nacionales.calcular_coste(4))

# 2. import modulo as alias
import envios_internacionales as intl

print("2.", intl.ZONA, intl.calcular_coste(4))

# 3. from modulo import nombre
from envios_nacionales import calcular_coste

print("3.", calcular_coste(4))

# 4. from modulo import nombre as alias
from envios_internacionales import calcular_coste as coste_intl

print("4.", coste_intl(4))

# 5. Conflicto: se importa otro nombre igual al que ya existía
from envios_internacionales import calcular_coste

print("5.", calcular_coste(4))
print("   ¿De qué módulo viene ahora?", calcular_coste.__module__)
```

### Ejemplo 2.4 · Un módulo de utilidades con comprehensions y lambdas

El equipo de datos de una tienda online exporta del CRM la lista de clientes con nombres, emails y ciudades escritos de cualquier manera, y con algún cliente duplicado. Se crea el módulo `limpieza.py` con funciones puras que resuelven cada tarea con un tipo distinto de comprehension:

Carpeta: [`ejemplo_2_4_modulo_comprehensions/`](./ejemplo_2_4_modulo_comprehensions/)

#### `limpieza.py`

```python
"""Utilidades para limpiar y organizar los datos de clientes del CRM."""

ORDENES = {
    "nombre": lambda c: c["nombre"],
    "gasto": lambda c: c["gasto"],
}


def normalizar(clientes):
    return [
        {
            "nombre": c["nombre"].strip().title(),
            "email": c["email"].strip().lower(),
            "ciudad": c["ciudad"].strip().title(),
            "gasto": c["gasto"],
        }
        for c in clientes
    ]


def dominios(clientes):
    return {c["email"].split("@")[1] for c in clientes}


def indexar_por_email(clientes):
    return {c["email"]: c for c in clientes}


def gasto_por_ciudad(clientes):
    ciudades = sorted({c["ciudad"] for c in clientes})
    return {
        ciudad: round(sum(c["gasto"] for c in clientes if c["ciudad"] == ciudad), 2)
        for ciudad in ciudades
    }


def ordenar(clientes, criterio, descendente=False):
    return sorted(clientes, key=ORDENES[criterio], reverse=descendente)
```

#### `main.py`

```python
import limpieza as lp
from limpieza import ORDENES

crudos = [
    {"nombre": "  ana lópez", "email": "ANA@Gmail.com ", "ciudad": "madrid", "gasto": 320.5},
    {"nombre": "LUIS PÉREZ ", "email": "luis@empresa.es", "ciudad": " Sevilla", "gasto": 89.9},
    {"nombre": "marta ruiz", "email": "marta@gmail.com", "ciudad": "Madrid ", "gasto": 145.0},
    {"nombre": "ana lópez", "email": "ana@gmail.com", "ciudad": "madrid", "gasto": 60.0},
]

clientes = lp.normalizar(crudos)
print([c["nombre"] for c in clientes])
print("Dominios:", sorted(lp.dominios(clientes)))

indice = lp.indexar_por_email(clientes)
print(len(clientes), "registros ->", len(indice), "emails distintos")
print("Gasto por ciudad:", lp.gasto_por_ciudad(clientes))

mejores = lp.ordenar(clientes, "gasto", descendente=True)
print("Por gasto:", [(c["nombre"], c["gasto"]) for c in mejores[:2]])
print("Criterios disponibles:", list(ORDENES))
```

### Ejemplo 3.1 · Un módulo de configuración compartido

Una aplicación de informes financieros tiene un módulo `configuracion.py` con la moneda y el número de decimales con que se muestran los importes. El módulo `informes.py` lo importa para formatear cantidades, y `main.py` importa ambos. Se añade un `print()` en `configuracion.py` para ver cuántas veces se ejecuta su código y se comprueba que un cambio en la configuración hecho desde `main.py` se nota en `informes.py`.

Carpeta: [`ejemplo_3_1_que_pasa_al_importar/`](./ejemplo_3_1_que_pasa_al_importar/)

#### `configuracion.py`

```python
print("  [cargando el módulo configuracion]")

CONFIG = {"moneda": "EUR", "decimales": 2}
```

#### `informes.py`

```python
import configuracion


def formatear(importe):
    decimales = configuracion.CONFIG["decimales"]
    moneda = configuracion.CONFIG["moneda"]
    return f"{importe:.{decimales}f}{moneda}"
```

#### `main.py`

```python
import sys

print("Inicio del programa")
import configuracion
import configuracion            # segunda vez: no se vuelve a ejecutar
import informes                 # informes también importa configuracion
print("Fin de los import")

print("¿Está en sys.modules?", "configuracion" in sys.modules)
print("¿Es el mismo objeto?", informes.configuracion is configuracion)

print(informes.formatear(1234.7))
configuracion.CONFIG["moneda"] = "USD"
configuracion.CONFIG["decimales"] = 0
print(informes.formatear(1234.7))
```

### Ejemplo 3.2 · Un objeto compartido por todos los módulos

Una tienda online quiere un registro de auditoría único en el que todos los departamentos anoten lo que hacen: pagos, envíos… Como un módulo se ejecuta una sola vez, si el módulo `auditoria.py` crea un objeto al importarse, todos los módulos que lo importen recibirán el mismo objeto. - `auditoria.py`: la clase `RegistroAuditoria` y una instancia única, `registro`. - `pagos.py` y `envios.py`: importan `registro` y anotan en él cada operación. - `main.py`: ejecuta operaciones y consulta el registro.

Carpeta: [`ejemplo_3_2_objeto_compartido/`](./ejemplo_3_2_objeto_compartido/)

#### `auditoria.py`

```python
"""Registro de auditoría compartido por todo el programa."""


class RegistroAuditoria:
    def __init__(self):
        self._eventos = []

    def anotar(self, origen, mensaje):
        self._eventos.append((len(self._eventos) + 1, origen, mensaje))

    def filtrar(self, origen):
        return [evento for evento in self._eventos if evento[1] == origen]

    def __len__(self):
        return len(self._eventos)

    def __iter__(self):
        for evento in self._eventos:
            yield evento


registro = RegistroAuditoria()          # instancia única, creada al importar el módulo
```

#### `envios.py`

```python
"""Preparación de envíos."""

from auditoria import registro


def preparar_envio(cliente, articulos):
    registro.anotar("envios", f"{len(articulos)} artículos para{cliente}")
    return sorted(articulos, key=lambda articulo: articulo.lower())
```

#### `main.py`

```python
import auditoria
import pagos
from auditoria import registro
from envios import preparar_envio

pagos.cobrar("Bodegas Sol", 245.0)
print(preparar_envio("Bodegas Sol", ["vino tinto", "Cava", "aceite"]))
pagos.cobrar("Talleres Norte", 99.9)

print("Eventos registrados:", len(registro))
for numero, origen, mensaje in registro:
    print(f"{numero}. [{origen}]{mensaje}")

print("Solo pagos:", len(registro.filtrar("pagos")))
print("¿Mismo objeto en todos los módulos?", registro is auditoria.registro is pagos.registro)
```

#### `pagos.py`

```python
"""Cobros a clientes."""

from auditoria import registro


def cobrar(cliente, importe):
    registro.anotar("pagos", f"cobro de{importe} € a{cliente}")
    return round(importe, 2)
```

### Ejemplo 4.1 · Un módulo de validaciones con pruebas propias

El equipo de datos de una distribuidora mayorista recibe fichas de clientes con códigos postales y teléfonos escritos de muchas formas. Se crea un módulo `validaciones.py` con dos funciones: - `es_codigo_postal_valido(cp)`: 5 dígitos y las dos primeras cifras entre 01 y 52 (las provincias españolas). - `normalizar_telefono(telefono)`: deja solo los dígitos y devuelve el número con el prefijo `+34`, o `None` si no tiene al menos 9 cifras. El módulo incluye pruebas rápidas dentro de `if __name__ == "__main__":`. Se ejecuta de dos formas: directamente y importado desde `main.py`.

Carpeta: [`ejemplo_4_1_name_main/`](./ejemplo_4_1_name_main/)

#### `main.py`

```python
import validaciones

print(f"[main.py] __name__ ={__name__!r}")

clientes = [
    ("Ferretería Ruiz", "28013", "91-555-12-34"),
    ("Bodegas Sol", "99001", "600 11 22 33"),
    ("Talleres Norte", "48001", "944 000"),
]

validos = [
    (nombre, validaciones.normalizar_telefono(telefono))
    for nombre, cp, telefono in clientes
    if validaciones.es_codigo_postal_valido(cp)
]
print(validos)
```

#### `validaciones.py`

```python
"""Validaciones de los datos de clientes."""

print(f"  [validaciones.py] __name__ ={__name__!r}")


def es_codigo_postal_valido(cp):
    return len(cp) == 5 and cp.isdigit() and 1 <= int(cp[:2]) <= 52


def normalizar_telefono(telefono):
    digitos = "".join(c for c in telefono if c.isdigit())
    if len(digitos) < 9:
        return None
    return "+34" + digitos[-9:]


if __name__ == "__main__":
    print("  Pruebas rápidas del módulo:")
    print("  ", es_codigo_postal_valido("28013"), es_codigo_postal_valido("99001"))
    print("  ", normalizar_telefono("612 34 56 78"), normalizar_telefono("123"))
```

### Ejemplo 4.2 · Un módulo con una clase y sus propias pruebas

El departamento financiero de una empresa exportadora convierte sus facturas en euros a otras divisas. Se crea el módulo `conversor.py` con la clase `ConversorDivisas`: - `convertir()`: convierte un importe a una divisa. - `convertir_lote()`: convierte una lista de importes, con una comprehension de lista. - `tabla()`: muestra cuánto vale un importe en todas las divisas, con una comprehension de diccionario. Al final del módulo, dentro de `if __name__ == "__main__":`, hay unas pruebas rápidas que comparan cada resultado con el valor esperado. `main.py` importa la clase y la usa con las facturas del día, combinándola con comprehensions, `zip()`, `filter()` y una `lambda`.

Carpeta: [`ejemplo_4_2_clase_con_pruebas/`](./ejemplo_4_2_clase_con_pruebas/)

#### `conversor.py`

```python
"""Conversión de importes en euros a otras divisas."""


class ConversorDivisas:
    def __init__(self, tasas):
        self.tasas = tasas                      # {divisa: unidades por 1 €}

    def convertir(self, importe_eur, divisa):
        return round(importe_eur * self.tasas[divisa], 2)

    def convertir_lote(self, importes_eur, divisa):
        return [self.convertir(importe, divisa) for importe in importes_eur]

    def tabla(self, importe_eur):
        return {divisa: self.convertir(importe_eur, divisa) for divisa in self.tasas}


if __name__ == "__main__":
    prueba = ConversorDivisas({"USD": 1.10, "GBP": 0.85})
    print("Prueba convertir:", prueba.convertir(100, "USD") == 110.0)
    print("Prueba lote:     ", prueba.convertir_lote([10, 20], "GBP") == [8.5, 17.0])
    print("Prueba tabla:    ", prueba.tabla(100) == {"USD": 110.0, "GBP": 85.0})
```

#### `main.py`

```python
from conversor import ConversorDivisas

tasas_hoy = {"USD": 1.08, "GBP": 0.86, "JPY": 162.5}
conversor = ConversorDivisas(tasas_hoy)

facturas = [("F-01", 1200.0), ("F-02", 349.9), ("F-03", 75.0)]

print("100 € equivalen a:", conversor.tabla(100))

en_usd = conversor.convertir_lote([importe for _, importe in facturas], "USD")
print("Facturas en USD:", en_usd)

grandes_gbp = {numero: conversor.convertir(importe, "GBP")
               for numero, importe in facturas if importe > 100}
print("Mayores de 100 € en GBP:", grandes_gbp)

numeros = [numero for numero, _ in facturas]
superan_300_usd = list(filter(lambda par: par[1] > 300, zip(numeros, en_usd)))
print("Superan 300 USD:", superan_300_usd)
```

### Ejemplo 5.1 · Inventario de un almacén repartido en módulos

Una cadena de supermercados gestiona el inventario de sus almacenes. El programa se reparte en dos módulos: - `modelos.py`: la clase `Producto` y su derivada `ProductoPerecedero`, que vende con un 30 % de descuento los productos a los que les quedan 3 días o menos para caducar. - `inventario.py`: la clase `Inventario`, que guarda los productos y ofrece consultas. Usa herramientas de la Clase 21: `filter()`, expresiones generadoras, `sorted()` con `key` y un generador en `__iter__`. `main.py` importa ambos módulos, crea el inventario y lo consulta.

Carpeta: [`ejemplo_5_1_modulos_con_clases/`](./ejemplo_5_1_modulos_con_clases/)

#### `inventario.py`

```python
"""Gestión del inventario de un almacén."""

from modelos import Producto


class Inventario:
    CRITERIOS = {
        "precio": lambda p: p.precio_venta(),
        "stock": lambda p: p.stock,
        "valor": lambda p: p.valor_stock,
    }

    def __init__(self):
        self._productos = []

    def agregar(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se admiten objetos Producto")
        self._productos.append(producto)

    def __len__(self):
        return len(self._productos)

    def __iter__(self):
        for producto in self._productos:
            yield producto

    def bajo_stock(self, umbral):
        return list(filter(lambda p: p.stock < umbral, self._productos))

    def valor_total(self):
        return round(sum(p.valor_stock for p in self._productos), 2)

    def ordenar_por(self, criterio, descendente=False):
        return sorted(self._productos, key=self.CRITERIOS[criterio], reverse=descendente)
```

#### `main.py`

```python
from modelos import Producto, ProductoPerecedero
from inventario import Inventario

almacen = Inventario()
almacen.agregar(Producto("SKU-01", "Aceite 1L", 6.40, 120))
almacen.agregar(ProductoPerecedero("SKU-02", "Yogur pack 4", 2.20, 15, dias_para_caducar=2))
almacen.agregar(Producto("SKU-03", "Arroz 1kg", 1.35, 8))
almacen.agregar(ProductoPerecedero("SKU-04", "Queso curado", 9.90, 30, dias_para_caducar=40))

print("Productos en almacén:", len(almacen))
for p in almacen:
    print(f"{p.nombre:<14} precio venta:{p.precio_venta():>5}")

print("Bajo stock (<20):", almacen.bajo_stock(20))
print("Valor total:", almacen.valor_total())
print("Por valor:", [p.sku for p in almacen.ordenar_por("valor", descendente=True)])

try:
    almacen.agregar("Leche")
except TypeError as error:
    print("TypeError:", error)
```

#### `modelos.py`

```python
"""Clases del catálogo de productos."""


class Producto:
    def __init__(self, sku, nombre, precio, stock):
        self.sku = sku
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    @property
    def valor_stock(self):
        return round(self.precio * self.stock, 2)

    def precio_venta(self):
        return self.precio

    def __repr__(self):
        return f"{type(self).__name__}({self.sku!r},{self.nombre!r})"


class ProductoPerecedero(Producto):
    def __init__(self, sku, nombre, precio, stock, dias_para_caducar):
        super().__init__(sku, nombre, precio, stock)
        self.dias_para_caducar = dias_para_caducar

    def precio_venta(self):
        if self.dias_para_caducar <= 3:
            return round(self.precio * 0.70, 2)
        return self.precio
```

### Ejemplo 5.2 · Un módulo de reglas funcionales usado por una clase

Una tienda online de material deportivo cambia de política de precios según la campaña: precio normal, rebajas, Black Friday u outlet. El equipo decide separar las reglas de la lógica: - `politicas_precio.py`: solo funciones puras. Incluye una función que fabrica descuentos (clausura, Clase 21) y una función `componer()` que encadena varias políticas usando `reduce()`. Al final, un diccionario `POLITICAS` con las campañas disponibles. - `tarificador.py`: la clase `Tarificador`, que recibe una política (una función) y la aplica a un catálogo. Así, marketing puede añadir campañas en `politicas_precio.py` sin tocar la clase.

Carpeta: [`ejemplo_5_2_clases_y_funciones/`](./ejemplo_5_2_clases_y_funciones/)

#### `main.py`

```python
from tarificador import Tarificador
from politicas_precio import POLITICAS, crear_descuento

catalogo = {"Zapatillas": 89.90, "Mochila": 45.00, "Gorra": 19.50}

caja = Tarificador()
print("Normal:      ", caja.tarifar(catalogo))

caja.cambiar_politica("black_friday")
print("Black Friday:", caja.tarifar(catalogo))

caja.cambiar_politica("outlet")
print("Outlet:      ", caja.tarifar(catalogo))

caja.politica = crear_descuento(10)               # política creada al momento
print("Socios -10%: ", caja.tarifar(catalogo))

print("Políticas disponibles:", list(POLITICAS))
```

#### `politicas_precio.py`

```python
"""Políticas de precio: funciones puras que reciben un precio y devuelven otro."""

from functools import reduce


def precio_normal(precio):
    return precio


def redondeo_comercial(precio):
    return int(precio) + 0.99


def crear_descuento(porcentaje):
    def descontar(precio):
        return round(precio * (1 - porcentaje / 100), 2)
    return descontar


def componer(*politicas):
    return lambda precio: reduce(lambda acumulado, f: f(acumulado), politicas, precio)


POLITICAS = {
    "normal": precio_normal,
    "rebajas": crear_descuento(20),
    "black_friday": crear_descuento(35),
    "outlet": componer(crear_descuento(40), redondeo_comercial),
}
```

#### `tarificador.py`

```python
"""Clase que aplica una política de precios a un catálogo."""

from politicas_precio import POLITICAS, precio_normal


class Tarificador:
    def __init__(self, politica=precio_normal):
        self.politica = politica

    def cambiar_politica(self, nombre):
        self.politica = POLITICAS[nombre]

    def tarifar(self, catalogo):
        return {producto: self.politica(precio) for producto, precio in catalogo.items()}
```

### Ejemplo 6.1 · Un archivo que tapa a un módulo estándar

Un analista quería probar el módulo `random` para hacer un sorteo entre clientes y, sin pensarlo, llamó a su archivo de pruebas `random.py`. Después, en otro archivo de la misma carpeta, intenta usar el `random` de Python. Se inspecciona `sys.path`, se comprueba de dónde se ha cargado `random` y se provoca también un `ModuleNotFoundError`.

Carpeta: [`ejemplo_6_1_donde_busca_python/`](./ejemplo_6_1_donde_busca_python/)

#### `main.py`

```python
import os
import sys

print("Primera ruta de búsqueda:", os.path.basename(sys.path[0]))
print("Número de rutas > 1:", len(sys.path) > 1)

import random
print("random se ha cargado desde:", os.path.basename(random.__file__))
try:
    print(random.randint(1, 6))
except AttributeError as error:
    print("AttributeError:", error)

try:
    import tarifas_2027
except ModuleNotFoundError as error:
    print("ModuleNotFoundError:", error)
```

#### `random.py`

```python
# Archivo creado por error con el mismo nombre que un módulo estándar
def sorteo():
    return "Esto NO es el módulo random de Python"
```

## Sección 2 · Paquetes

Ejemplos de paquetes, biblioteca estándar y proyectos modulares de la Clase 22.

### Ejemplo 7.1 · Un primer paquete de logística

Una empresa de transporte agrupa su código de flota en un paquete `logistica` con dos módulos: - `vehiculos.py`: la clase `Vehiculo` y sus derivadas `Furgoneta` y `Camion`, cada una con su coste por kilómetro. - `rutas.py`: funciones puras para calcular la distancia y el coste de una ruta. Reciben cualquier vehículo y le piden su coste por kilómetro (polimorfismo).

Carpeta: [`ejemplo_7_1_primer_paquete/`](./ejemplo_7_1_primer_paquete/)

#### `logistica/vehiculos.py`

```python
"""Vehículos de la flota."""


class Vehiculo:
    def __init__(self, matricula, capacidad_kg):
        self.matricula = matricula
        self.capacidad_kg = capacidad_kg

    def coste_por_km(self):
        return 0.0

    def puede_cargar(self, kg):
        return kg <= self.capacidad_kg

    def __str__(self):
        return f"{type(self).__name__}{self.matricula}"


class Furgoneta(Vehiculo):
    def coste_por_km(self):
        return 0.35


class Camion(Vehiculo):
    def coste_por_km(self):
        return 0.90
```

#### `logistica/rutas.py`

```python
"""Cálculos sobre rutas de reparto (funciones puras)."""


def distancia_total(tramos_km):
    return round(sum(tramos_km), 1)


def coste_ruta(vehiculo, tramos_km):
    return round(vehiculo.coste_por_km() * distancia_total(tramos_km), 2)
```

#### `main.py`

```python
import logistica
import logistica.rutas as rutas
from logistica.vehiculos import Furgoneta, Camion

flota = [Furgoneta("1234-KLM", 1200), Camion("5678-PQR", 18000)]
tramos = [120, 85.5, 40]
carga_kg = 3500

print("Distancia:", rutas.distancia_total(tramos), "km")
for vehiculo in flota:
    print(f"{vehiculo} ->{rutas.coste_ruta(vehiculo, tramos)} €")

aptos = [v.matricula for v in flota if v.puede_cargar(carga_kg)]
print(f"Aptos para{carga_kg} kg:", aptos)

print(type(logistica))
print(logistica.__name__, "|", rutas.__name__, "|", Furgoneta.__module__)
```

#### `logistica/__init__.py`

```python
```

### Ejemplo 7.2 · Subpaquetes

Se amplía el módulo de saludos del Ejemplo 2.1. Ahora el código se organiza en un paquete `paquete` con dos subpaquetes: `hola`, con el módulo `saludos.py`, y `adios`, con el módulo `despedidas.py`. Cada carpeta lleva su `__init__.py` vacío. Desde `main.py` se importa una función de un subpaquete y una clase del otro.

Carpeta: [`ejemplo_7_2_subpaquetes/`](./ejemplo_7_2_subpaquetes/)

#### `paquete/hola/saludos.py`

```python
def saludar():
    print("Hola, te estoy saludando desde la función saludar() "
          "del módulo saludos")


class Saludo:
    def __init__(self):
        print("Hola, te estoy saludando desde el __init__ "
              "de la clase Saludo")
```

#### `paquete/adios/despedidas.py`

```python
def despedir():
    print("Adiós, me estoy despidiendo desde la función despedir() "
          "del módulo despedidas")


class Despedida:
    def __init__(self):
        print("Adiós, me estoy despidiendo desde el __init__ "
              "de la clase Despedida")
```

#### `main.py`

```python
from paquete.hola.saludos import saludar
from paquete.adios.despedidas import Despedida

saludar()
Despedida()
```

#### `paquete/__init__.py`

```python
```

#### `paquete/hola/__init__.py`

```python
```

#### `paquete/adios/__init__.py`

```python
```

### Ejemplo 7.3 · El `__init__.py` como recepción e imports relativos

Una empresa de suministros para hostelería tiene un paquete `facturacion` con tres módulos que se usan entre sí: - `modelos.py`: las clases `Cliente` y `LineaFactura`. - `calculos.py`: funciones puras para la base imponible, el IVA y un descuento por volumen por tramos (5 % desde 1 000 € y 10 % desde 5 000 €), calculado con `reduce()`. - `factura.py`: la clase `Factura`, que importa los otros dos módulos con imports relativos. El `__init__.py` expone las clases principales, la versión del paquete y la lista `__all__`, de forma que `main.py` solo necesita `from facturacion import Cliente, Factura`.

Carpeta: [`ejemplo_7_3_init_e_imports_relativos/`](./ejemplo_7_3_init_e_imports_relativos/)

#### `facturacion/modelos.py`

```python
"""Clases de datos de la facturación."""


class Cliente:
    def __init__(self, nif, nombre, tipo_iva=0.21):
        self.nif = nif
        self.nombre = nombre
        self.tipo_iva = tipo_iva


class LineaFactura:
    def __init__(self, concepto, unidades, precio_unitario):
        self.concepto = concepto
        self.unidades = unidades
        self.precio_unitario = precio_unitario

    @property
    def importe(self):
        return round(self.unidades * self.precio_unitario, 2)
```

#### `facturacion/calculos.py`

```python
"""Funciones puras para calcular importes."""

from functools import reduce

TRAMOS_DESCUENTO = [(1000, 0.05), (5000, 0.10)]       # (base mínima, porcentaje)


def base_imponible(lineas):
    return round(sum(linea.importe for linea in lineas), 2)


def descuento_por_volumen(base):
    porcentaje = reduce(
        lambda actual, tramo: tramo[1] if base >= tramo[0] else actual,
        TRAMOS_DESCUENTO,
        0.0,
    )
    return round(base * porcentaje, 2)


def cuota_iva(base, tipo):
    return round(base * tipo, 2)
```

#### `facturacion/factura.py`

```python
"""La clase Factura, que usa los otros módulos del paquete."""

from .modelos import Cliente, LineaFactura
from .calculos import base_imponible, descuento_por_volumen, cuota_iva


class Factura:
    _contador = 0

    def __init__(self, cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("Se esperaba un Cliente")
        Factura._contador += 1
        self.numero = f"F-{Factura._contador:04d}"
        self.cliente = cliente
        self.lineas = []

    def agregar_linea(self, concepto, unidades, precio_unitario):
        self.lineas.append(LineaFactura(concepto, unidades, precio_unitario))
        return self                                   # permite encadenar llamadas

    def total(self):
        base = base_imponible(self.lineas)
        base_neta = round(base - descuento_por_volumen(base), 2)
        return round(base_neta + cuota_iva(base_neta, self.cliente.tipo_iva), 2)

    def __str__(self):
        return f"{self.numero} |{self.cliente.nombre} | líneas:{len(self.lineas)} | total:{self.total()} €"
```

#### `facturacion/__init__.py`

```python
"""Paquete de facturación de la empresa."""

from .modelos import Cliente, LineaFactura
from .factura import Factura

__version__ = "1.0.0"
__all__ = ["Cliente", "LineaFactura", "Factura"]
```

#### `main.py`

```python
import facturacion
from facturacion import Cliente, Factura

print("Versión del paquete:", facturacion.__version__)

hosteleria = Cliente("B12345678", "Hostelería Levante SL")
panaderia = Cliente("A87654321", "Panadería Ortiz", tipo_iva=0.10)

f1 = (Factura(hosteleria)
      .agregar_linea("Cafetera industrial", 2, 950.00)
      .agregar_linea("Molinillo", 1, 320.00)
      .agregar_linea("Mantenimiento anual", 1, 180.00))
f2 = Factura(panaderia).agregar_linea("Amasadora", 1, 640.00)

for factura in [f1, f2]:
    print(factura)

print(facturacion.__all__)
print(Factura.__module__)
```

### Ejemplo 8.1 · El cierre semanal de una cafetería

Una cadena de cafeterías analiza los tickets de un local para preparar el pedido semanal. Se resuelven cinco tareas, cada una con un módulo distinto de la biblioteca estándar: 1. Los dos productos más vendidos (`collections.Counter`). 2. El ticket medio y la mediana (`statistics`). 3. Cuántos sacos de café de 2 kg pedir si se consumen 7,3 kg a la semana (`math.ceil`, que redondea hacia arriba). 4. La fecha del próximo pedido, una semana después del último (`datetime`). 5. Una función de IVA con el tipo de hostelería (10 %) ya fijado, a partir de una función general (`functools.partial`).

Carpeta: [`ejemplo_8_1_biblioteca_estandar/`](./ejemplo_8_1_biblioteca_estandar/)

#### `main.py`

```python
import math
import statistics
from collections import Counter
from datetime import date, timedelta
from functools import partial

tickets = [("café", 1.40), ("tostada", 2.10), ("café", 1.40), ("zumo", 2.80),
           ("café", 1.40), ("tostada", 2.10), ("croissant", 1.80)]

# collections: contar sin escribir el bucle
mas_vendidos = Counter(producto for producto, _ in tickets)
print("Más vendidos:", mas_vendidos.most_common(2))

# statistics: medidas estadísticas
importes = [precio for _, precio in tickets]
print("Ticket medio:", round(statistics.mean(importes), 2),
      "| mediana:", statistics.median(importes))

# math: funciones matemáticas
consumo_kg, saco_kg = 7.3, 2
print("Sacos de café a pedir:", math.ceil(consumo_kg / saco_kg))

# datetime: fechas
ultimo_pedido = date(2026, 11, 10)
proximo_pedido = ultimo_pedido + timedelta(days=7)
print("Próximo pedido:", proximo_pedido.isoformat())

# functools: fijar argumentos de una función ya existente
def con_iva(importe, tipo):
    return round(importe * (1 + tipo), 2)

con_iva_hosteleria = partial(con_iva, tipo=0.10)
print("Con IVA del 10 %:", list(map(con_iva_hosteleria, [1.40, 2.10, 2.80])))
```

### Ejemplo 9.1 · Pipeline de ventas de una cadena de tiendas

Una cadena de tiendas de café e infusiones recibe cada noche las ventas de sus locales en un texto con formato CSV. Los datos llegan sucios: espacios sobrantes, mayúsculas mezcladas y algunas filas con las unidades escritas en letra o vacías.

Carpeta: [`ejemplo_9_1_pipeline_modular/`](./ejemplo_9_1_pipeline_modular/)

#### `pipeline_ventas/modelos.py`

```python
"""Clases de datos del pipeline."""


class Venta:
    def __init__(self, tienda, producto, unidades, precio):
        self.tienda = tienda
        self.producto = producto
        self.unidades = unidades
        self.precio = precio

    @property
    def importe(self):
        return round(self.unidades * self.precio, 2)

    def __repr__(self):
        return f"Venta({self.tienda},{self.producto},{self.importe})"
```

#### `pipeline_ventas/extraccion.py`

```python
"""Extracción: lee los registros en bruto sin cargarlos todos a la vez."""


def leer_registros(texto):
    lineas = texto.strip().split("\n")
    for linea in lineas[1:]:                  # se salta la cabecera
        yield linea
```

#### `pipeline_ventas/transformacion.py`

```python
"""Transformación: funciones puras que limpian y convierten los registros."""

from .modelos import Venta


def parsear(linea):
    return [campo.strip() for campo in linea.split(",")]


def _es_decimal(texto):
    try:
        float(texto)
        return True
    except ValueError:
        return False


def es_valido(campos):
    return len(campos) == 4 and campos[2].isdigit() and _es_decimal(campos[3])


def a_venta(campos):
    tienda, producto, unidades, precio = campos
    return Venta(tienda.title(), producto.lower(), int(unidades), float(precio))


def transformar(lineas):
    campos = map(parsear, lineas)
    validos = filter(es_valido, campos)
    return map(a_venta, validos)
```

#### `pipeline_ventas/carga.py`

```python
"""Carga: almacena las ventas y ofrece consultas."""


class AlmacenVentas:
    def __init__(self):
        self._ventas = []

    def cargar(self, ventas):
        for venta in ventas:
            self._ventas.append(venta)

    def __len__(self):
        return len(self._ventas)

    def total_por_tienda(self):
        totales = {}
        for venta in self._ventas:
            totales[venta.tienda] = round(totales.get(venta.tienda, 0) + venta.importe, 2)
        return totales

    def top_productos(self, n):
        totales = {}
        for venta in self._ventas:
            totales[venta.producto] = round(totales.get(venta.producto, 0) + venta.importe, 2)
        return sorted(totales.items(), key=lambda par: par[1], reverse=True)[:n]
```

#### `pipeline_ventas/orquestador.py`

```python
"""Orquestador: une las tres etapas del pipeline."""

from .extraccion import leer_registros
from .transformacion import transformar
from .carga import AlmacenVentas


def ejecutar_pipeline(texto):
    almacen = AlmacenVentas()
    almacen.cargar(transformar(leer_registros(texto)))
    return almacen
```

#### `pipeline_ventas/__init__.py`

```python
"""Pipeline ETL de ventas: extracción, transformación y carga."""

from .orquestador import ejecutar_pipeline

__all__ = ["ejecutar_pipeline"]
```

#### `main.py`

```python
"""Punto de entrada del pipeline de ventas."""

from pipeline_ventas import ejecutar_pipeline

DATOS = """tienda,producto,unidades,precio
madrid, Café Molido ,3,4.50
barcelona,té verde,2,3.20
madrid,café molido,1,4.50
valencia,cacao,dos,2.80
barcelona,Café Molido,4,4.50
sevilla,té verde,,3.20
valencia,cacao,5,2.80
"""


def main():
    almacen = ejecutar_pipeline(DATOS)
    print("Ventas cargadas:", len(almacen))
    print("Total por tienda:", almacen.total_por_tienda())
    print("Top 2 productos:", almacen.top_productos(2))


if __name__ == "__main__":
    main()
```

### Ejemplo 9.2 · Del notebook a producción

FrescoYa es un supermercado online que reparte en Madrid, Sevilla y Valencia. Una analista de datos ha preparado en un notebook el informe diario de ventas por ciudad: 1. Lee los pedidos del día, que llegan en formato CSV. 2. Descarta los pedidos con el importe vacío o mal escrito. 3. Descarta los pedidos cancelados. 4. Calcula el importe de cada pedido con un 21 % de IVA. 5. Suma las ventas por ciudad, de mayor a menor.

Carpeta: [`ejemplo_9_2_notebook_a_produccion/`](./ejemplo_9_2_notebook_a_produccion/)

#### `etl/config.py`

```python
"""Parámetros del pipeline. Si cambia una regla de negocio, se cambia aquí."""

IVA = 0.21
ESTADO_CANCELADO = "cancelado"
```

#### `etl/modelos.py`

```python
"""Clases de datos del pipeline."""

from .config import IVA


class Pedido:
    def __init__(self, id_pedido, cliente, ciudad, importe, estado):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.ciudad = ciudad
        self.importe = importe
        self.estado = estado

    @property
    def total_con_iva(self):
        return round(self.importe * (1 + IVA), 2)

    def __repr__(self):
        return f"Pedido({self.id_pedido}, {self.ciudad}, {self.total_con_iva})"
```

#### `etl/extraccion.py`

```python
"""Extracción: obtiene las líneas de datos en bruto, sin la cabecera."""


def leer_lineas(texto):
    return texto.strip().split("\n")[1:]
```

#### `etl/transformacion.py`

```python
"""Transformación: funciones puras que limpian, validan y convierten los datos."""

from .config import ESTADO_CANCELADO
from .modelos import Pedido


def parsear(linea):
    return [campo.strip() for campo in linea.split(",")]


def es_valido(campos):
    if len(campos) != 5:
        return False
    try:
        float(campos[3])
        return True
    except ValueError:
        return False


def a_pedido(campos):
    id_pedido, cliente, ciudad, importe, estado = campos
    return Pedido(id_pedido, cliente.title(), ciudad.title(), float(importe), estado.lower())


def transformar(lineas):
    registros = list(map(parsear, lineas))
    rechazados = [r[0] for r in registros if not es_valido(r)]
    pedidos = [a_pedido(r) for r in registros if es_valido(r)]
    cancelados = [p.id_pedido for p in pedidos if p.estado == ESTADO_CANCELADO]
    activos = list(filter(lambda p: p.estado != ESTADO_CANCELADO, pedidos))
    return activos, rechazados, cancelados
```

#### `etl/carga.py`

```python
"""Carga: guarda los pedidos procesados y genera el resumen."""


class ResumenVentas:
    def __init__(self):
        self._pedidos = []

    def cargar(self, pedidos):
        self._pedidos.extend(pedidos)

    def __len__(self):
        return len(self._pedidos)

    def por_ciudad(self):
        totales = {}
        for pedido in self._pedidos:
            totales[pedido.ciudad] = round(totales.get(pedido.ciudad, 0) + pedido.total_con_iva, 2)
        return dict(sorted(totales.items(), key=lambda par: par[1], reverse=True))
```

#### `etl/orquestador.py`

```python
"""Orquestador: une las tres etapas del pipeline en el orden correcto."""

from .extraccion import leer_lineas
from .transformacion import transformar
from .carga import ResumenVentas


def ejecutar_pipeline(texto):
    lineas = leer_lineas(texto)
    activos, rechazados, cancelados = transformar(lineas)
    resumen = ResumenVentas()
    resumen.cargar(activos)
    return {
        "leidos": len(lineas),
        "rechazados": rechazados,
        "cancelados": cancelados,
        "resumen": resumen,
    }
```

#### `etl/__init__.py`

```python
"""Pipeline ETL de pedidos online: extracción, transformación y carga."""

from .orquestador import ejecutar_pipeline

__all__ = ["ejecutar_pipeline"]
```

#### `main.py`

```python
"""Punto de entrada del pipeline de pedidos."""

from etl import ejecutar_pipeline

# En producción, estos datos llegarían de un fichero, una base de datos o una API
DATOS = """id,cliente,ciudad,importe,estado
P001, Ana López ,madrid,45.50,entregado
P002,Luis Pérez,Sevilla,12.00,cancelado
P003,Marta Ruiz,MADRID,30.25,entregado
P004,Jorge Gil,valencia,,entregado
P005,Elena Sanz,sevilla,80.00,entregado
P006,Pablo Ríos,Valencia,22.40,en reparto
P007,Sara Mora,madrid,abc,entregado"""


def mostrar_informe(resultado):
    print("Pedidos leídos:", resultado["leidos"])
    print("Rechazados por datos erróneos:", resultado["rechazados"])
    print("Pedidos cancelados:", resultado["cancelados"])
    print("Pedidos procesados:", len(resultado["resumen"]))
    print("Ventas con IVA por ciudad:")
    for ciudad, total in resultado["resumen"].por_ciudad().items():
        print(f"  {ciudad:<9}{total:>8.2f} €")


def main():
    resultado = ejecutar_pipeline(DATOS)
    mostrar_informe(resultado)


if __name__ == "__main__":
    main()
```
