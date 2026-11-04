# Clase 19 · Detalles clases y objetos

## Progreso
-[x] Ejemplos de teoría (`teoria/`)
-[x] Ejercicios básicos (`ejercicios_basicos/`)
-[x] Ejercicios intermedios (`ejercicios_intermedios/`)
-[ ] Ejercicios avanzados (`ejercicios_avanzados/`)
-[ ] Caso de estudio (`caso_estudio/`)

---

## Ejemplos de teoría (`teoria/`)

### Ejemplo 1.1 · Convenciones de nombres y encapsulación
- **Archivo:** [`teoria/ejemplo_1_1_convenciones_nombres.py`](teoria/ejemplo_1_1_convenciones_nombres.py)
- **Mini enunciado:** Demostración de convenciones en Python: atributos y métodos públicos, de uso interno con un guion bajo (`_reintentos`) y privados con doble guion bajo (`__token`) sujetos a name mangling.

```python
class ConexionProveedor:
    def __init__(self, proveedor, endpoint, token):
        self.proveedor = proveedor              # público
        self.endpoint = endpoint                # público
        self._reintentos = 0                    # uso interno (convención)
        self.__token = token                    # privado (name mangling)

    def __token_valido(self):                   # método privado
        return len(self.__token) >= 12

    def _registrar_reintento(self):             # método de uso interno
        self._reintentos += 1

    def conectar(self):                         # método público
        if not self.__token_valido():
            self._registrar_reintento()
            return f"{self.proveedor}: token no válido (reintentos:{self._reintentos})"
        return f"{self.proveedor}: conectado a{self.endpoint}"

aws = ConexionProveedor("logistica_sur", "https://api.logsur.com/v1", "tk_9f8e7d6c5b4a")
mal = ConexionProveedor("transportes_rio", "https://api.trio.es/v3", "tk_123")

print(aws.conectar())
print(mal.conectar())
print(mal.conectar())

for _ in range(3):
    print("-", end="")
print()
```

### Ejemplo 1.2 · Mecanismo de Name Mangling
- **Archivo:** [`teoria/ejemplo_1_2_name_mangling.py`](teoria/ejemplo_1_2_name_mangling.py)
- **Mini enunciado:** Inspección de cómo Python transforma internamente identificadores con doble guion bajo anteponiendo `_NombreClase` (`_ConexionProveedor__token`), y cómo acceder a ellos mediante métodos auxiliares.

```python
class ConexionProveedor:
    def __init__(self, proveedor, token):
        self.proveedor = proveedor
        self._reintentos = 0
        self.__token = token

    def token_enmascarado(self):
        return self.__token[:3] + "*" * (len(self.__token) - 3)

c = ConexionProveedor("logistica_sur", "tk_9f8e7d6c5b4a")

print(vars(c))
print(c._reintentos)
print(c.token_enmascarado())
print(c._ConexionProveedor__token)
print(c.__token)
```

### Ejemplo 2.1 · Funciones globales, métodos de clase y de instancia
- **Archivo:** [`teoria/ejemplo_2_1_funciones_y_metodos.py`](teoria/ejemplo_2_1_funciones_y_metodos.py)
- **Mini enunciado:** Diferencias conceptuales y prácticas entre funciones globales, métodos de instancia que reciben `self` y funciones definidas dentro de clases sin `self`.

```python
def cabecera():                                   # función global
    print("=== Sistema de alertas ===")

class Notificador:
    def __init__(self, canal):
        self.canal = canal

    def enviar(self, mensaje):                    # método de instancia: recibe self
        cabecera()                                # llama a una función global
        print(f"[{self.canal}]{mensaje}")

    def version():                                # función de la clase: sin self
        cabecera()
        print("Notificador v2.4")

def procesar_alertas(notificador, alertas):       # función global
    Notificador.version()                         # llama a la función de la clase
    for alerta in alertas:
        notificador.enviar(alerta)                # llama al método de instancia

slack = Notificador("slack#datos")
procesar_alertas(slack, ["Carga de ventas retrasada", "Disco al 91 %"])
```

### Ejemplo 2.2 · Error de llamada a métodos sin self
- **Archivo:** [`teoria/ejemplo_2_2_error_llamada.py`](teoria/ejemplo_2_2_error_llamada.py)
- **Mini enunciado:** Explicación del error `TypeError` producido al invocar un método definido sin parámetros (`self`) a través de una instancia en vez de hacerlo desde la propia clase.

```python
class Notificador:
    def __init__(self, canal):
        self.canal = canal

    def version():
        return "Notificador v2.4"

n = Notificador("email")
print(Notificador.version())
print(n.version())
```

### Ejemplo 3.1 · Sobrecarga de operadores aritméticos
- **Archivo:** [`teoria/ejemplo_3_1_resumen_carga.py`](teoria/ejemplo_3_1_resumen_carga.py)
- **Mini enunciado:** Implementación de los métodos especiales de sobrecarga aritmética `__add__`, `__sub__` y `__mul__` en una clase `ResumenCarga` para operar objetos con operadores nativos (`+`, `-`, `*`).

```python
class ResumenCarga:
    def __init__(self, filas=0, rechazadas=0, megas=0.0):
        self.filas = filas
        self.rechazadas = rechazadas
        self.megas = megas

    def __add__(self, otro):
        return ResumenCarga(self.filas + otro.filas,
                            self.rechazadas + otro.rechazadas,
                            round(self.megas + otro.megas, 2))

    def __sub__(self, otro):
        return ResumenCarga(self.filas - otro.filas,
                            self.rechazadas - otro.rechazadas,
                            round(self.megas - otro.megas, 2))

    def __mul__(self, factor):
        return ResumenCarga(self.filas * factor,
                            self.rechazadas * factor,
                            round(self.megas * factor, 2))

    def __str__(self):
        return f"filas={self.filas:,} rechazadas={self.rechazadas} megas={self.megas}"

lunes = ResumenCarga(120_000, 35, 48.6)
martes = ResumenCarga(98_500, 12, 40.15)

semana = lunes + martes
diferencia = lunes - martes
proyeccion_mes = martes * 30

print("Total     :", semana)
print("Diferencia:", diferencia)
print("Proyección:", proyeccion_mes)
print("Equivale a:", lunes.__add__(martes))
```

### Ejemplo 3.2 · Sobrecarga de operadores de comparación
- **Archivo:** [`teoria/ejemplo_3_2_version_esquema.py`](teoria/ejemplo_3_2_version_esquema.py)
- **Mini enunciado:** Sobrecarga de operadores relacionales (`__eq__`, `__lt__`, `__le__`) en `VersionEsquema` para permitir ordenación y comparaciones semánticas entre versiones de esquemas.

```python
class VersionEsquema:
    def __init__(self, mayor, menor, parche):
        self.mayor = mayor
        self.menor = menor
        self.parche = parche

    def __eq__(self, otra):
        return (self.mayor, self.menor, self.parche) == (otra.mayor, otra.menor, otra.parche)

    def __lt__(self, otra):
        return (self.mayor, self.menor, self.parche) < (otra.mayor, otra.menor, otra.parche)

    def __gt__(self, otra):
        return (self.mayor, self.menor, self.parche) > (otra.mayor, otra.menor, otra.parche)

    def __repr__(self):
        return f"v{self.mayor}.{self.menor}.{self.parche}"

productor = VersionEsquema(2, 10, 0)
consumidor = VersionEsquema(2, 9, 3)
copia = VersionEsquema(2, 10, 0)

print(productor == copia)
print(productor is copia)
print(productor != consumidor)
print(consumidor < productor)
print(productor > consumidor)

historico = [VersionEsquema(1, 4, 2), VersionEsquema(2, 10, 0), VersionEsquema(2, 9, 3), VersionEsquema(1, 12, 0)]
print(sorted(historico))
print(max(historico))
```

### Ejemplo 3.3 · Operadores in-place y de pertenencia
- **Archivo:** [`teoria/ejemplo_3_3_lote_operadores.py`](teoria/ejemplo_3_3_lote_operadores.py)
- **Mini enunciado:** Uso de `__iadd__` (operador `+=`) para anexar elementos y `__contains__` (operador `in`) para comprobar la existencia de un elemento dentro de una colección encapsulada `LoteTickets`.

```python
class LoteTickets:
    def __init__(self, tienda):
        self.tienda = tienda
        self.__tickets = []

    def __iadd__(self, ticket):
        self.__tickets.append(ticket)
        return self

    def __len__(self):
        return len(self.__tickets)

    def __contains__(self, id_ticket):
        return id_ticket in [t["id"] for t in self.__tickets]

    def __str__(self):
        return f"Lote{self.tienda}:{len(self)} tickets"

lote = LoteTickets("T-07")
print(lote)

lote += {"id": "A-100", "importe": 23.5}
lote += {"id": "A-101", "importe": 8.75}
lote += {"id": "A-102", "importe": 112.0}

print(lote)
print(len(lote))
print("A-101" in lote)
print("Z-999" in lote)
print("Z-999" not in lote)
```

### Ejemplo 3.4 · Polimorfismo en operadores nativos
- **Archivo:** [`teoria/ejemplo_3_4_operadores_nativos.py`](teoria/ejemplo_3_4_operadores_nativos.py)
- **Mini enunciado:** Ilustración del polimorfismo del operador `+` en tipos integrados de Python (enteros, cadenas, listas y tuplas) delegando en sus correspondientes implementaciones de `__add__`.

```python
print(10 + 20)
print("data" + "_" + "lake")
print([1, 2] + [3, 4])
print((2026, 10) + (29,))

print("-" * 20)
print([0] * 5)

print(int.__add__(10, 20))
print(str.__add__("data", "_lake"))
print(list.__mul__([0], 5))

print("ventas" - "s")
```

### Ejemplo 4.1 · En Python todo es un objeto
- **Archivo:** [`teoria/ejemplo_4_1_todo_es_objeto.py`](teoria/ejemplo_4_1_todo_es_objeto.py)
- **Mini enunciado:** Inspección de tipos básicos, funciones, módulos y clases comprobando que todos son objetos de primera clase con identificador único (`id`), tipo (`type`) y atributos.

```python
import math


class Proveedor:
    pass

def validar_fichero(ruta):
    return ruta.endswith(".csv")

valores = [
    250,
    19.99,
    3 + 2j,
    "Logística Sur",
    True,
    [10, 20, 30],
    (40.41, -3.70),
    {"csv", "json"},
    {"tienda": "T-07"},
    None,
    validar_fichero,
    Proveedor,
    Proveedor(),
    math,
]

for v in valores:
    print(type(v))
```

### Ejemplo 4.2 · Referencias e inmutabilidad vs mutabilidad
- **Archivo:** [`teoria/ejemplo_4_2_referencias.py`](teoria/ejemplo_4_2_referencias.py)
- **Mini enunciado:** Análisis del comportamiento de variables como referencias: objetos inmutables (`int`) frente a objetos mutables personalizados (`Umbral`), y efecto de la reasignación frente a la mutación in-place.

```python
class Umbral:
    def __init__(self, valor):
        self.valor = valor

# Objetos inmutables: int
limite = 500
alias = limite
print(alias is limite)
alias = 800
print(limite, alias)
print(alias is limite)

# Objetos mutables: list
columnas = ["id", "fecha"]
mismas = columnas
mismas.append("importe")
print(columnas)
print(mismas is columnas)

# Dos objetos con los mismos datos
u1 = Umbral(0.05)
u2 = Umbral(0.05)
print(u1 is u2, id(u1) == id(u2))
u3 = u1
u3.valor = 0.10
print(u1.valor, u2.valor)
print(id(u3) == id(u1))
```

### Ejemplo 4.3 · Métodos mágicos en objetos nativos y funciones
- **Archivo:** [`teoria/ejemplo_4_3_atributos_de_objetos.py`](teoria/ejemplo_4_3_atributos_de_objetos.py)
- **Mini enunciado:** Comprobación con `dir()` de la presencia de métodos dunder como `__add__`, `__abs__` y `__call__` en tipos nativos y funciones definidas por el usuario.

```python
def validar_fichero(ruta):
    return ruta.endswith(".csv")

print("__add__" in dir(55))
print("__abs__" in dir(-5.67))
print("__call__" in dir(validar_fichero))
print("upper" in dir("texto"))

print((55).__add__(45))
print((-5.67).__abs__())
print("ventas".__len__())
print(validar_fichero.__call__("ventas_07.csv"))
print(validar_fichero.__name__)

funcion = globals()["validar_fichero"]
print(funcion("clientes.json"))
```

### Ejemplo 5.1 · Asignación y comprobación dinámica de atributos
- **Archivo:** [`teoria/ejemplo_5_1_atributos_dinamicos.py`](teoria/ejemplo_5_1_atributos_dinamicos.py)
- **Mini enunciado:** Creación y manipulación dinámica de atributos en tiempo de ejecución utilizando asignación directa y las funciones `hasattr()`, `getattr()` y `vars()`.

```python
class EventoClic:
    pass

e = EventoClic()

# crear atributos sobre la marcha
e.usuario = "u_4471"
e.pagina = "/checkout"
e.dispositivo = "movil"
e.campania = "black_friday"
print(vars(e))

# modificar atributos
e.pagina = "/checkout/pago"
e.dispositivo = "tablet"

# eliminar un atributo
del e.campania

print(vars(e))
print(hasattr(e, "campania"))
print(e.pagina)
```

### Ejemplo 5.2 · Construcción dinámica con setattr y getattr
- **Archivo:** [`teoria/ejemplo_5_2_setattr_getattr.py`](teoria/ejemplo_5_2_setattr_getattr.py)
- **Mini enunciado:** Carga dinámica de datos tabulares (CSV) en un objeto genérico `Registro` asignando campos mediante `setattr()` y extrayéndolos programáticamente con `getattr()`.

```python
class Registro:
    pass

cabecera = "id_pedido,cliente,importe,canal"
linea = "PED-9001,C-188,149.90,web"

columnas = cabecera.split(",")
valores = linea.split(",")

r = Registro()
for i in range(len(columnas)):
    setattr(r, columnas[i], valores[i])

print(vars(r))
print(r.cliente)
print(getattr(r, "descuento", "sin descuento"))

r.importe = float(r.importe)
delattr(r, "canal")
print(vars(r))
print(hasattr(r, "canal"))
```

### Ejemplo 6.1 · Conversiones de tipos nativas
- **Archivo:** [`teoria/ejemplo_6_1_conversiones_nativas.py`](teoria/ejemplo_6_1_conversiones_nativas.py)
- **Mini enunciado:** Revisión del comportamiento de las funciones de conversión nativas de Python: `int()`, `float()`, `round()`, `str()` y `bool()` sobre distintos tipos de datos.

```python
print(int("250"))
print(float("19.99"))
print(int(9.99))
print(round(9.99))
print(str(2026))
print(bool(0), bool(""), bool("0"), bool([]))

print(list("CSV"))
print(("id", "fecha"))
print({"madrid", "sevilla", "madrid"} == {"madrid", "sevilla"})  # noqa: B033
print({"csv": 12, "json": 3})
print(list({"csv": 12, "json": 3}))
print(int("0x1F", 16))
```

### Ejemplo 6.2 · Métodos mágicos de conversión de tipos
- **Archivo:** [`teoria/ejemplo_6_2_duracion_tarea.py`](teoria/ejemplo_6_2_duracion_tarea.py)
- **Mini enunciado:** Implementación de métodos especiales de conversión (`__int__`, `__float__`, `__str__`, `__bool__`) en `DuracionTarea` para integrar el objeto de forma transparente con las funciones nativas.

```python
class DuracionTarea:
    def __init__(self, texto="00:00:00"):            # conversión str -> DuracionTarea
        horas, minutos, segundos = texto.split(":")
        self.__segundos = int(horas) * 3600 + int(minutos) * 60 + int(segundos)

    def __int__(self):                                # DuracionTarea -> int
        return self.__segundos

    def __float__(self):                              # DuracionTarea -> float (horas)
        return round(self.__segundos / 3600, 2)

    def __bool__(self):                               # DuracionTarea -> bool
        return self.__segundos > 0

    def __str__(self):                                # DuracionTarea -> str
        return f"{self.__segundos // 60} min{self.__segundos % 60} s"

extraccion = DuracionTarea("00:12:40")
transformacion = DuracionTarea("01:05:00")
sin_ejecutar = DuracionTarea()

print(int(extraccion))
print(float(transformacion))
print(str(extraccion))
print(bool(transformacion), bool(sin_ejecutar))

total_segundos = sum([int(d) for d in [extraccion, transformacion, sin_ejecutar]])
print(total_segundos)

if not sin_ejecutar:
    print("Hay tareas que no han llegado a ejecutarse")
```

## Ejercicios básicos (`ejercicios_basicos/`)

### Ejercicio B1 · Empleado y proyectos
- **Archivo:** [`ejercicios_basicos/B1.py`](ejercicios_basicos/B1.py)
- **Mini enunciado:** Clase `Empleado` con control de proyectos asignados (evitando duplicados) y cálculo de salario neto mensual aplicando el porcentaje de retención correspondiente.

```python
class Empleado:

    def __init__(self, nombre, departamento, salario_bruto):
        self.nombre = nombre
        self.departamento = departamento
        self.salario_bruto = salario_bruto
        self.proyectos = []

    def asignar_proyecto(self, proyecto):
        if proyecto not in self.proyectos:
            self.proyectos.append(proyecto)

    def salario_neto_mensual(self, retencion=0.15):
        salario_neto_anual = self.salario_bruto * (1 - retencion)
        return round(salario_neto_anual / 14.0, 2)

    def __str__(self):
        return f"{self.nombre} ({self.departamento}) · {len(self.proyectos)} proyectos"

lucia = Empleado("Lucía Ortega", "Data Platform", 42000)
mario = Empleado("Mario Gil", "BI", 35000)
lucia.asignar_proyecto("Migración a Lakehouse")
lucia.asignar_proyecto("Catálogo de datos")
lucia.asignar_proyecto("Migración a Lakehouse")
print(lucia)
print(mario)
print(lucia.proyectos)
print(lucia.salario_neto_mensual())
print(lucia.salario_neto_mensual(0.20))
print(mario.salario_neto_mensual())
```

### Ejercicio B2 · Control de concurrencia en conexiones BD
- **Archivo:** [`ejercicios_basicos/B2.py`](ejercicios_basicos/B2.py)
- **Mini enunciado:** Clase `ConexionBD` que gestiona un pool con un límite estricto de conexiones simultáneas abiertas (`MAX_CONEXIONES = 3`) mediante atributos de clase compartidos.

```python
class ConexionBD:
    MAX_CONEXIONES = 3
    abiertas = 0

    def __init__(self, servidor):
        self.servidor = servidor
        self.activa = False

    def abrir(self):
        if self.activa:
            return "ya estaba abierta"
        elif ConexionBD.abiertas >= ConexionBD.MAX_CONEXIONES:
            return "rechazada: límite alcanzado"
        else:
            self.activa = True
            ConexionBD.abiertas += 1
            return "abierta"

    def cerrar(self):
        if self.activa:
            ConexionBD.abiertas -= 1
            self.activa = False
            return "cerrada"
        else:
            return "no estaba abierta"

    @classmethod
    def estado_pool(cls):
        return f"{cls.abiertas}/{cls.MAX_CONEXIONES} conexiones en uso"

etl_ventas = ConexionBD("pg-prod-01")
etl_stock = ConexionBD("pg-prod-01")
etl_crm = ConexionBD("pg-prod-01")
etl_logs = ConexionBD("pg-prod-01")
print(etl_ventas.abrir(), "|", etl_stock.abrir(), "|", etl_crm.abrir())
print(etl_logs.abrir())
print(etl_ventas.abrir())
print(ConexionBD.estado_pool())
print(etl_stock.cerrar())
print(etl_logs.abrir())
print(etl_stock.cerrar())
print(ConexionBD.estado_pool())
```

### Ejercicio B3 · Plantilla de prompts para LLM
- **Archivo:** [`ejercicios_basicos/B3.py`](ejercicios_basicos/B3.py)
- **Mini enunciado:** Clase `PlantillaPrompt` para construir prompts estructurados con rol, tarea, restricciones dinámicas añadidas a una lista interna y formato de salida deseado.

```python
class PlantillaPrompt:
    def __init__(self, rol, tarea, formato_salida = "texto libre"):
        self.rol = rol
        self.tarea = tarea
        self.formato_salida = formato_salida
        self.restricciones = []

    def agregar_restriccion(self, texto):
        self.restricciones.append(texto)

    def construir(self, entrada):
        lineas = [
            f"Actúa como {self.rol}.",
            f"Tarea: {self.tarea}"
        ]
        if self.restricciones:
            lineas.append("Restricciones:")
            for r in self.restricciones:
                lineas.append(f"- {r}")
        lineas.append(f"Formato de salida: {self.formato_salida}")
        lineas.append(f'Entrada: {entrada}')
        return "\n".join(lineas)
    def __repr__(self):
        return f"PlantillaPrompt(rol='{self.rol}', restricciones={len(self.restricciones)})"

clasificador = PlantillaPrompt(
    "analista de experiencia de cliente",
    "clasifica el sentimiento de la reseña como POSITIVO, NEUTRO o NEGATIVO",
    "JSON con las claves sentimiento y motivo",
)
clasificador.agregar_restriccion("No inventes información que no aparezca en la reseña")
clasificador.agregar_restriccion("El motivo debe tener como máximo 15 palabras")
print(repr(clasificador))
print(clasificador.construir("El portátil llegó en 24 h pero la batería dura la mitad de lo anunciado."))
print("---")
resumen = PlantillaPrompt("redactor técnico", "resume la incidencia en una frase")
print(resumen.construir("El TPV de la tienda 14 no imprime tickets desde las 10:00."))
```

### Ejercicio B4 · Estimación de costes de llamadas a LLM
- **Archivo:** [`ejercicios_basicos/B4.py`](ejercicios_basicos/B4.py)
- **Mini enunciado:** Clase `LlamadaLLM` para calcular el coste de inferencia según el modelo (lite o pro) y número de tokens de entrada/salida, manteniendo un contador global de llamadas.

```python
class LlamadaLLM:
    PRECIOS = {  # noqa: RUF012
        "modelo-lite": (0.20, 0.80),
        "modelo-pro": (3.00, 12.00),
    }
    total_llamadas = 0

    def __init__(self, modelo, tokens_entrada, tokens_salida):
        self.modelo = modelo
        self.tokens_entrada = tokens_entrada
        self.tokens_salida = tokens_salida

    def coste(self):
        return round((self.tokens_entrada / 1_000_000) * LlamadaLLM.PRECIOS[self.modelo][0] + (self.tokens_salida / 1_000_000) * LlamadaLLM.PRECIOS[self.modelo][1], 6)

    def tokens_totales(self):
        return self.tokens_entrada + self.tokens_salida

    def __repr__(self):
        LlamadaLLM.total_llamadas += 1
        return f'LLAMADALLM({self.modelo}, {self.tokens_totales()} tokens, {self.coste()})'
llamadas = [
    LlamadaLLM("modelo-lite", 1200, 300),
    LlamadaLLM("modelo-pro", 1200, 300),
    LlamadaLLM("modelo-lite", 8000, 1500),
    LlamadaLLM("modelo-pro", 25000, 4000),
]
for llamada in llamadas:
    print(llamada)
print("Llamadas registradas:", LlamadaLLM.total_llamadas)
print(f"Coste total: ${round(sum([l.coste() for l in llamadas]), 6)}")
coste_pro = sum([l.coste() for l in llamadas if l.modelo == "modelo-pro"])
print("Peso de modelo-pro:", round(100 * coste_pro / sum([l.coste() for l in llamadas]), 1), "%")
```

### Ejercicio B5 · Climatizador con encapsulación y límites
- **Archivo:** [`ejercicios_basicos/B5.py`](ejercicios_basicos/B5.py)
- **Mini enunciado:** Clase `Climatizador` con consigna protegida dentro de un rango térmico estricto (18°C a 27°C) mediante un método interno de validación `_limitar` y registro de histórico.

```python
class Climatizador:
    TEMP_MIN = 18
    TEMP_MAX = 27

    def __init__(self, sala, consigna):
        self.sala = sala
        self._limitar(consigna)
        self.__consigna = self._limitar(consigna)
        self._historial = [self.__consigna]

    def _limitar(self, valor:int):
        if valor < self.TEMP_MIN:
            return self.TEMP_MIN
        elif valor > self.TEMP_MAX:
            return self.TEMP_MAX
        return valor

    def ajustar(self, grados):
        self.__consigna = self._limitar(self.__consigna + grados)
        self._historial.append(self.__consigna)
        return self.__consigna

    def consigna(self):
        return self.__consigna

    def __str__(self):
        cambios = len(self._historial) - 1
        return f"Sala {self.sala} · {self.__consigna} °C · {cambios} cambios"


# Código de prueba
sala_a = Climatizador("A", 22)
sala_b = Climatizador("B", 31)

print(sala_a.ajustar(-3), sala_a.ajustar(-4), sala_a.ajustar(6))
print(sala_a)
print(sala_b)
print(sala_a._historial)
print(vars(sala_b))
print(hasattr(sala_a, "__consigna"), hasattr(sala_a, "_Climatizador__consigna"))
```

### Ejercicio B6 · Peso de envío con sobrecarga de operadores
- **Archivo:** [`ejercicios_basicos/B6.py`](ejercicios_basicos/B6.py)
- **Mini enunciado:** Clase `PesoEnvio` con control de valores no negativos, sobrecarga de operadores de suma (`__add__`) y comparación (`__eq__`, `__lt__`), y representaciones `__repr__` y `__str__`.

```python
class PesoEnvio:
    def __init__(self, gramos:int):
        self.gramos = max(0, int(gramos))



    def __add__(self, otro):
        if isinstance(otro, PesoEnvio):
            return PesoEnvio(self.gramos + otro.gramos)
        return NotImplemented

    def __eq__(self, otro):
        if isinstance(otro, PesoEnvio):
            return self.gramos == otro.gramos
        return False


    def __lt__(self, otro):
        if isinstance(otro, PesoEnvio):
            return self.gramos < otro.gramos
        return NotImplemented

    def __str__(self):
        if self.gramos >= 1000:
            return f"{self.gramos / 1000:.2f} kg"
        return f"{self.gramos} g"

    def __repr__(self):
        return f"PesoEnvio({self.gramos})"



paquetes = [
    PesoEnvio(850),
    PesoEnvio(1250),
    PesoEnvio(400),
    PesoEnvio(-30),
    PesoEnvio(2300),
]

print(paquetes[0] + paquetes[2])
print(paquetes[0] + paquetes[1])

pale = PesoEnvio(0)
for p in paquetes:
    pale = pale + p
print("Palé:", pale)

print(sorted(paquetes))
print("Más pesado:", max(paquetes))
print(PesoEnvio(1250) == paquetes[1], PesoEnvio(1250) is paquetes[1])
```

### Ejercicio B7 · Valoración de clientes y conversión de tipos
- **Archivo:** [`ejercicios_basicos/B7.py`](ejercicios_basicos/B7.py)
- **Mini enunciado:** Clase `Valoracion` que parsea cadenas como "4,5/5" e implementa conversiones numéricas (`__float__`, `__int__`), evaluación booleana (`__bool__`) y representación con estrellas.

```python
class Valoracion:

    def __init__(self, texto):
        self.__nota = float(texto.split("/")[0].replace(",", "."))

    def __float__(self):
        return self.__nota

    def __int__(self):
            return int(self.__nota)

    def __bool__(self):
        return self.__nota != 0.0

    def __str__(self):
        llenas = int(self) 
        vacias = 5 - llenas
        return f"{'★' * llenas}{'☆' * vacias} ({self.__nota})"

respuestas = ["4,5/5", "3/5", "0/5", "2,4/5", "5/5", "0/5"]
valoraciones = [Valoracion(r) for r in respuestas]
for v in valoraciones:
    print(str(v), float(v), int(v), bool(v))
validas = [v for v in valoraciones if v]
print("Respuestas válidas:", len(validas), "de", len(valoraciones))
print("Media:", round(sum([float(v) for v in validas]) / len(validas), 2))
```

## Ejercicios intermedios (`ejercicios_intermedios/`)

### Ejercicio I1 · Gestión de conversaciones de chat para LLM
- **Archivo:** [`ejercicios_intermedios/I1.py`](ejercicios_intermedios/I1.py)
- **Mini enunciado:** Clases `Mensaje` y `Conversacion` para gestionar historiales de chat: validación de roles, estimación de tokens, sobrecarga de operadores (`+`, `len`, `[]`) y generación de transcripciones formateadas.

```python
class Mensaje:
    ROLES_VALIDOS = ("system", "user", "assistant")

    def __init__(self, rol, contenido):
        self.rol = rol
        self.contenido = contenido

    def tokens(self):
        return len(self.contenido.split())

    def a_dict(self):
        return {"role": self.rol, "content": self.contenido}

    def __str__(self):
        return f"[{self.rol}] {self.contenido}"
class Conversacion:
    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.__mensajes = []

    def agregar(self, rol, contenido):
        if rol not in Mensaje.ROLES_VALIDOS:
            return False
        self.__mensajes.append(Mensaje(rol, contenido))
        self._recortar()
        return True

    def __iadd__(self, tupla):
        rol, contenido = tupla
        self.agregar(rol, contenido)
        return self

    def tokens_totales(self):
        return sum(mensaje.tokens() for mensaje in self.__mensajes)

    def _recortar(self):
        while self.tokens_totales() > self.max_tokens:
            for i in range(len(self.__mensajes)):
                if self.__mensajes[i].rol != "system":
                    self.__mensajes.pop(i)
                    break

    def __len__(self):
        return len (self.__mensajes)

    def __contains__(self, palabra):
        return any(palabra.lower().strip() in mensaje.contenido.lower().strip() for mensaje in self.__mensajes)

    def para_api(self):
        return [mensaje.a_dict() for mensaje in self.__mensajes]

    def __str__(self):
        cadena = ''
        for i in self.__mensajes:
            cadena += f'[{i.rol}]: {i.contenido} \n'
        return cadena

conv = Conversacion(max_tokens=30)
conv += ("system", "Eres el asistente de siniestros de Seguros Brisamar")
conv += ("user", "Quiero dar un parte de mi coche")
conv += ("assistant", "Claro, ¿cuál es la matrícula del vehículo?")
print(conv.agregar("cliente", "Hola"))
print(len(conv), conv.tokens_totales())
conv += ("user", "Es la 4821 KLM y el golpe fue en un parking")
print(len(conv), conv.tokens_totales())
print(conv)
print("matrícula" in conv, "COCHE" in conv)
print(conv.para_api()[0])
```

### Ejercicio I2 · Control de cuotas de tokens por equipo
- **Archivo:** [`ejercicios_intermedios/I2.py`](ejercicios_intermedios/I2.py)
- **Mini enunciado:** Clase `CuotaEquipo` para controlar límites de consumo de tokens por departamento, registro desglosado por caso de uso, rechazo de solicitudes excedidas y ordenación de equipos.

```python
class CuotaEquipo:
    peticiones_rechazadas = 0

    def __init__(self, equipo, limite_tokens):
        self.equipo = equipo
        self.limite_tokens = limite_tokens
        self.__consumos = []

    def consumido(self):
        return sum(tokens for _, tokens in self.__consumos)

    def restante(self):
        return self.limite_tokens - self.consumido()
    
    def registrar(self, caso_uso, tokens):
        if tokens <= self.restante():
            self.__consumos.append((caso_uso, tokens))
            return True
        else:
            CuotaEquipo.peticiones_rechazadas += 1
            return False

    def porcentaje(self):
        return round((self.consumido() / self.limite_tokens) * 100, 1)

    def top_caso_uso(self):
        if not self.__consumos:
            return None
        totales = {}
        for caso, tokens in self.__consumos:
            totales[caso] = totales.get(caso, 0) + tokens

        return max(totales, key=totales.get)

    def __bool__(self):
        if self.restante() > 0:
            return True
        return False

    def __lt__(self, other):
        return self.porcentaje() < other.porcentaje()

    def __str__(self):
        pct = self.porcentaje()
        num_almohadillas = int(pct // 10)
        barra = "#" * num_almohadillas + "." * (10 - num_almohadillas)
        return f"{self.equipo:<10} [{barra}] {pct:.1f} %"


marketing = CuotaEquipo("Marketing", 50_000)
legal = CuotaEquipo("Legal", 20_000)
soporte = CuotaEquipo("Soporte", 80_000)

marketing.registrar("copys campaña", 18_000)
marketing.registrar("traducciones", 9_000)
marketing.registrar("copys campaña", 5_000)
legal.registrar("resumen contratos", 15_000)
print(legal.registrar("resumen contratos", 6_000))
print(legal.registrar("cláusulas", 5_000))
soporte.registrar("respuestas tickets", 12_000)

panel = sorted([marketing, legal, soporte])
panel.reverse()
for cuota in panel:
    print(cuota)
print("Restante Legal:", legal.restante(), "| ¿Puede seguir?", bool(legal))
print("Top Marketing:", marketing.top_caso_uso())
print("Rechazadas en total:", CuotaEquipo.peticiones_rechazadas)
print(CuotaEquipo("I+D", 10_000).top_caso_uso())
```

### Ejercicio I3 · Regla de calidad de datos
- **Archivo:** [`ejercicios_intermedios/I3.py`](ejercicios_intermedios/I3.py)
- **Mini enunciado:** Clase `ReglaCalidad` para auditar registros de datos tabulares comprobando obligatoriedad de campos, coincidencia de tipos y cumplimiento de valores mínimos.

```python
class ReglaCalidad:
    def __init__(self, columna, tipo, obligatoria = True, minimo = None):
        self.columna = columna
        self.tipo = tipo
        self.obligatoria = obligatoria
        self.minimo = minimo

    def comprobar(self, registro):
        for clave, valor in registro.items():
            if not valor:
                if self.obligatoria:
                    return clave

    def __repr__(self):
        pass
```

### Ejercicio I4 · Franja horaria
- **Archivo:** [`ejercicios_intermedios/I4.py`](ejercicios_intermedios/I4.py)
- **Mini enunciado:** Definición de clase `FranjaHoraria` para representar intervalos temporales definidos por marcas de tiempo de inicio y fin.

```python
class FranjaHoraria:
    def __init__(self, inicio, fin):
        pass
```

### Ejercicio I5 · Corrección de antipatrones: listas compartidas y shadowing
- **Archivo:** [`ejercicios_intermedios/I5.py`](ejercicios_intermedios/I5.py)
- **Mini enunciado:** Análisis y refactorización de `EquipoProyecto`: corrección del antipatrón de listas mutables a nivel de clase y resolución del sombreado de variables de clase al acumular con `self +=`.

```python
# 1. Por qué cada línea de la salida original es incorrecta:
# - Líneas 1 y 2 (Mismos miembros en ambos equipos): 'miembros' era un atributo de clase (lista compartida). 
#   Al hacer self.miembros.append(), se añadían las personas a la misma lista global para todos los equipos.
# - Línea 3 ("0 0"): Los contadores globales de la empresa nunca se actualizaron porque las operaciones '+=' 
#   sobre 'self' crearon copias locales (atributos de instancia) en lugar de modificar los atributos de clase.
# - Línea 4 ("True"): Al ser 'miembros' un atributo de clase, las propiedades 'miembros' de ambas 
#   instancias apuntaban exactamente al mismo objeto en memoria.
#
# 2. Por qué vars(datos) contenía 'equipos_creados' y 'horas_empresa':
# - La sintaxis 'self.equipos_creados += 1' se expande a 'self.equipos_creados = self.equipos_creados + 1'. 
#   Python lee el valor del atributo de clase (0), le suma 1, y la asignación (=) final crea un nuevo 
#   atributo de instancia en ese objeto específico. Esto hace sombra (shadowing) a la variable de clase 
#   y provoca que aparezcan en el diccionario interno del objeto devuelto por vars().


class EquipoProyecto:
    equipos_creados = 0
    horas_empresa = 0

    def __init__(self, nombre):
        self.nombre = nombre
        self.horas = 0
        EquipoProyecto.equipos_creados += 1
        self.miembros = []
        EquipoProyecto.horas_empresa += self.horas_empresa


    def incorporar(self, persona, horas):
        self.miembros.append(persona)
        self.horas += horas
        EquipoProyecto.horas_empresa += horas

    def __str__(self):
        return f"{self.nombre}:{self.miembros} ·{self.horas} h"


datos = EquipoProyecto("Data Lake")
ml = EquipoProyecto("Churn ML")
datos.incorporar("Ana", 120)
datos.incorporar("Luis", 80)
ml.incorporar("Sara", 60)
print(datos)
print(ml)
print(EquipoProyecto.equipos_creados, EquipoProyecto.horas_empresa)
print(datos.miembros is ml.miembros)
print(vars(datos))
```

### Ejercicio I6 · Sistema monetario multidivisa con sobrecarga
- **Archivo:** [`ejercicios_intermedios/I6.py`](ejercicios_intermedios/I6.py)
- **Mini enunciado:** Clase `Precio` multidivisa (EUR, USD, GBP) con tasas de cambio, conversión entre divisas, sobrecarga de operadores (`__add__`, `__mul__`, `__eq__`, `__lt__`), representación `__str__` y actualización de tasas con `@classmethod`.

```python
class Precio:
    TASAS_A_EUR = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}

    def __init__(self, cantidad , divisa = 'EUR'):
        self.cantidad = round(cantidad, 2)
        self.divisa = divisa

    def en_euros(self):
        return self.cantidad * Precio.TASAS_A_EUR[self.divisa]

    def convertir_a(self, divisa):
        nueva_cantidad = self.en_euros() / self.TASAS_A_EUR[divisa]
        return Precio(nueva_cantidad, divisa)

    def __add__(self, otro):
        total_euros = self.en_euros() + otro.en_euros()
        nueva_cantidad = total_euros / self.TASAS_A_EUR[self.divisa]
        return Precio(nueva_cantidad, self.divisa)

    def __mul__(self, n):
        return Precio(self.cantidad * n, self.divisa)

    def __eq__(self, otro):
        if not isinstance(otro, Precio):
            return False
        return round(self.en_euros(), 2) == round(otro.en_euros(), 2)

    def __lt__(self, otro):
        return self.en_euros() < otro.en_euros()

    def float(self, precio):
        return float(round(precio.en_euros(), 2))

    @classmethod
    def actualizar_tasa(divisa, tasa):
        Precio.TASAS_A_EUR[divisa] = tasa

    def __str__(self):
        return f'{self.cantidad} {self.divisa}'
```
