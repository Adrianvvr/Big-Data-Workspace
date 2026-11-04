# Clase 18 · Clases y objetos

## Progreso
-[x] Ejemplos de teoría (`teoria/`)
-[ ] Ejercicios básicos (`ejercicios_basicos/`)
-[ ] Ejercicios intermedios (`ejercicios_intermedios/`)
-[ ] Ejercicios avanzados (`ejercicios_avanzados/`)
-[ ] Caso de estudio (`caso_estudio/`)

---

## Ejemplos de teoría (`teoria/`)

### Ejemplo 1.1 · Tipos integrados como objetos
- **Archivo:** [`teoria/Ejemplo_1_1_ejemplos_pragmaticos.py`](teoria/Ejemplo_1_1_ejemplos_pragmaticos.py)
- **Mini enunciado:** Demostración de cómo en Python las variables de tipos primitivos y estructuras de datos estándar (`float`, `str`, `list`, `tuple`) son objetos instanciados de sus respectivas clases.

```python
a = 3.14  # a es un objeto de la clase float
s = "Marge"  # s es un objeto de la clase str
lst = [19, 20, 30]  # lst es un objeto de la clase list
tpl = ('a', 'b', 'c')  # tpl es un objeto de la clase tuple

s1 = 'Sonia'  # s1 es un objeto de tipo str
s2 = 'Greta'  # s2 es un objeto de tipo str
```

### Ejemplo 1.2 · Clase definida por el usuario
- **Archivo:** [`teoria/Ejemplo_1_2_Clase_sefinida_por_el_usuario.py`](teoria/Ejemplo_1_2_Clase_sefinida_por_el_usuario.py)
- **Mini enunciado:** Definición de una clase personalizada `Empleado` con métodos para asignar y mostrar datos (`set_data`, `display_data`), método constructor `__init__`, e instanciación de objetos.

```python
class Empleado:
    def set_data(self, n, e, s):
        self.nombre = n
        self.edad = e
        self.salario = s

    def display_data(self):
        print(self.nombre, self.edad, self.salario)

    def __init__(self, nombre, edad, salario):
        self.nombre = nombre
        self.edad = edad
        self.salario = salario

e = Empleado('Ana', 25, 30000)  # Se inicializa de inmediato

e1 = Empleado()
e1.set_data('Julian', 23, 25000)
e1.display_data()

e2 = Empleado()
e2.set_data('Thomas', 25, 30000)
e2.display_data()

e3 = Empleado()
e3.nombre = 'Ana'
e3.edad = 25
e3.salario = 30000
e3.display_data()

# Ejemplo ilustrativo
e = Empleado()
e.set_data('Ana', 25, 30000)
```

### Ejemplo 1.3 · Variables de clase
- **Archivo:** [`teoria/Ejemplo_1_3_clase_coche.py`](teoria/Ejemplo_1_3_clase_coche.py)
- **Mini enunciado:** Uso de variables o atributos de clase compartidos entre todas las instancias (`total_coches`) para llevar un contador global al crear nuevos objetos `Coche`.

```python
class Coche:
    total_coches = 0  # Variable de clase

    def __init__(self, marca):
        self.marca = marca  # Variable de instancia
        Coche.total_coches += 1  # Incrementa la variable de clase

# Creando instancias
coche1 = Coche("Toyota")
coche2 = Coche("Honda")

# Accediendo a la variable de clase
print(Coche.total_coches)  # Salida: 2
```

### Ejemplo 1.4 · Métodos de clase (@classmethod)
- **Archivo:** [`teoria/Ejemplo_1_4_clase_estudiante.py`](teoria/Ejemplo_1_4_clase_estudiante.py)
- **Mini enunciado:** Declaración y llamada a métodos de clase con el decorador `@classmethod` para modificar y consultar variables a nivel de clase recibiendo `cls`.

```python
class Estudiante:
    total_estudiantes = 0  # Variable de clase

    @classmethod
    def incrementar_contador(cls):
        cls.total_estudiantes += 1
        return cls.total_estudiantes

    @classmethod
    def obtener_total(cls):
        return cls.total_estudiantes

# Usando los métodos de clase
Estudiante.incrementar_contador()  # Añade 1 estudiante
Estudiante.incrementar_contador()  # Añade otro estudiante

print(Estudiante.obtener_total())  # Salida: 2
```

### Ejemplo 1.5 · Variables y métodos de instancia vs clase
- **Archivo:** [`teoria/ejemplo_1_5_variables_metodos_de_instancia.py`](teoria/ejemplo_1_5_variables_metodos_de_instancia.py)
- **Mini enunciado:** Comparativa práctica entre atributos y métodos de instancia (`nombre`, `ladrar`) frente a atributos y métodos de clase (`total_perros`, `contar_perros`) en la clase `Perro`.

```python
class Perro:
    # Variable de clase
    total_perros = 0

    def __init__(self, nombre):
        # Variable de instancia
        self.nombre = nombre
        Perro.total_perros += 1

    # Método de instancia
    def ladrar(self):
        return f"{self.nombre} está ladrando!"

    # Método de clase
    @classmethod
    def contar_perros(cls):
        return f"Total de perros: {cls.total_perros}"

# Creando instancias
perro1 = Perro("Rex")
perro2 = Perro("Luna")

# Accediendo a variables y métodos
print(perro1.nombre)  # Salida: Rex (variable de instancia única por objeto)
print(perro2.nombre)  # Salida: Luna (variable de instancia única por objeto)
print(Perro.total_perros)  # Salida: 2 (variable de clase compartida)
print(perro1.ladrar())  # Salida: Rex está ladrando! (método de instancia)
print(Perro.contar_perros())  # Salida: Total de perros: 2 (método de clase)
```

### Ejemplo 1.6 · Inspección con vars() y dir()
- **Archivo:** [`teoria/ejemplo_1_6_vars_dir.py`](teoria/ejemplo_1_6_vars_dir.py)
- **Mini enunciado:** Inspección y reflexión en Python utilizando las funciones integradas `vars()` y `dir()` aplicadas al módulo estándar `math`.

```python
import math  # módulo estándar

print("--- Atributos del módulo 'math' (vars) ---")
print("Estos son los atributos y sus valores definidos en el diccionario interno de 'math':")
print(vars(math)) 
print("\n" + "="*50 + "\n") # Separador para mayor claridad

print("--- Lista de atributos y métodos del módulo 'math' (dir) ---")
print("Estos son todos los nombres (atributos y métodos) accesibles en el módulo 'math':")
print(dir(math))
print("\n" + "="*50 + "\n") # Separador final
```

### Ejemplo 1.7 · Inspección de clases con vars() y dir()
- **Archivo:** [`teoria/ejemplo_1_7_claseFruta_dir_var.py`](teoria/ejemplo_1_7_claseFruta_dir_var.py)
- **Mini enunciado:** Exploración de los atributos y métodos internos de una clase propia (`Fruta`) utilizando las funciones `vars()` y `dir()`.

```python
class Fruta:
    count = 0

    def __init__(self, nombre='', tamaño=0, color=''):
        self._nombre = nombre
        self._tamaño = tamaño
        self._color = color
        Fruta.count += 1

    def display():
        print(Fruta.count)

f1 = Fruta('Banana', 5, 'Amarillo')
print(vars(Fruta))
print(dir(Fruta))
```

### Ejemplo 2.1 · Creación e instanciación de objetos
- **Archivo:** [`teoria/ejemplo_2_1_crear_objetos.py`](teoria/ejemplo_2_1_crear_objetos.py)
- **Mini enunciado:** Creación de instancias básicas de una clase (`Pedido`), comprobación de tipo con `type()`, verificación de tipo con `isinstance()` y comparación de identidad en memoria con `is`.

```python
class Pedido:
    pass

pedido_a = Pedido()
pedido_b = Pedido()

print(type(pedido_a))
print(type(pedido_a).__name__)
print(isinstance(pedido_a, Pedido))
print(isinstance("PED-1001", Pedido))
print(pedido_a is pedido_b)
```

### Ejemplo 2.2 · Asignación dinámica de atributos
- **Archivo:** [`teoria/ejemplo_2_2_atributos_a_mano.py`](teoria/ejemplo_2_2_atributos_a_mano.py)
- **Mini enunciado:** Asignación dinámica de atributos a instancias en tiempo de ejecución, verificación de existencia con `hasattr()` e inspección con `vars()`.

```python
class Pedido:
    pass

pedido_a = Pedido()
pedido_a.codigo = "PED-1001"
pedido_a.importe = 149.90

pedido_b = Pedido()
pedido_b.codigo = "PED-1002"

print(pedido_a.codigo, pedido_a.importe)
print(pedido_b.codigo)
print(hasattr(pedido_a, "importe"))
print(hasattr(pedido_b, "importe"))
print(vars(pedido_a))
print(vars(pedido_b))
```

### Ejemplo 3.1 · Constructor __init__ y atributos de instancia
- **Archivo:** [`teoria/ejemplo_3_1_fuente_datos.py`](teoria/ejemplo_3_1_fuente_datos.py)
- **Mini enunciado:** Inicialización explícita de atributos (`nombre`, `tipo`, `ubicacion`) en el constructor `__init__` para modelar una `FuenteDatos`.

```python
class FuenteDatos:
    def __init__(self, nombre, tipo, ubicacion):
        self.nombre = nombre
        self.tipo = tipo
        self.ubicacion = ubicacion

crm = FuenteDatos("crm_clientes", "api", "https://api.crm.empresa.com/v2")
erp = FuenteDatos("erp_facturas", "fichero", "/landing/erp/facturas/")

print(crm.nombre, "|", crm.tipo, "|", crm.ubicacion)
print(erp.nombre, "|", erp.tipo, "|", erp.ubicacion)
print(vars(erp))
```

### Ejemplo 3.2 · Parámetros opcionales y estado inicial
- **Archivo:** [`teoria/ejemplo_3_2_tarea_ingesta.py`](teoria/ejemplo_3_2_tarea_ingesta.py)
- **Mini enunciado:** Inicialización de tareas de ingesta (`TareaIngesta`) con parámetros opcionales con valores por defecto (`formato="csv"`, `reintentos_max=3`) y seguimiento de estado.

```python
class TareaIngesta:
    def __init__(self, nombre, origen, formato="csv", reintentos_max=3):
        self.nombre = nombre
        self.origen = origen
        self.formato = formato
        self.reintentos_max = reintentos_max
        self.estado = "pendiente"
        self.filas_cargadas = 0

t1 = TareaIngesta("ventas_diarias", "sftp_tiendas")
t2 = TareaIngesta("clics_web", "blob_logs", formato="json", reintentos_max=5)

for tarea in [t1, t2]:
    print(f"{tarea.nombre:<15} formato={tarea.formato:<5} reintentos={tarea.reintentos_max} "
          f"estado={tarea.estado} filas={tarea.filas_cargadas}")
```

### Ejemplo 3.3 · Atributos derivados y calculados en __init__
- **Archivo:** [`teoria/ejemplo_3_3_archivo_landing.py`](teoria/ejemplo_3_3_archivo_landing.py)
- **Mini enunciado:** Cálculo automático de atributos derivados (nombre de archivo, extensión, tamaño en MB y condición booleana `es_grande`) durante la instanciación de `ArchivoLanding`.

```python
class ArchivoLanding:
    def __init__(self, ruta, tamano_bytes):
        self.ruta = ruta
        self.tamano_bytes = tamano_bytes
        self.nombre = ruta.split("/")[-1]
        self.extension = self.nombre.split(".")[-1].lower()
        self.tamano_mb = round(tamano_bytes / (1024 * 1024), 2)
        self.es_grande = self.tamano_mb > 100

archivo = ArchivoLanding("/landing/ventas/2026/10/ventas_tienda_07.CSV", 157_286_400)

print(archivo.nombre)
print(archivo.extension)
print(archivo.tamano_mb)
print(archivo.es_grande)
```

### Ejemplo 4.1 · Métodos de instancia y acumulación de datos
- **Archivo:** [`teoria/ejemplo_4_1_lote_datos.py`](teoria/ejemplo_4_1_lote_datos.py)
- **Mini enunciado:** Definición de métodos de instancia en `LoteDatos` para añadir registros a una lista interna, obtener el recuento total y calcular el importe acumulado.

```python
class LoteDatos:
    def __init__(self, id_lote):
        self.id_lote = id_lote
        self.registros = []

    def agregar(self, registro):
        self.registros.append(registro)

    def total_registros(self):
        return len(self.registros)

    def importe_total(self):
        total = 0
        for registro in self.registros:
            total += registro["importe"]
        return round(total, 2)

lote = LoteDatos("L-2026-10-26-01")
lote.agregar({"ticket": "T1", "importe": 23.50})
lote.agregar({"ticket": "T2", "importe": 8.75})
lote.agregar({"ticket": "T3", "importe": 112.00})

print(lote.id_lote)
print(lote.total_registros())
print(lote.importe_total())
print(LoteDatos.total_registros(lote))
```

### Ejemplo 4.2 · Control de ciclo de vida y transición de estados
- **Archivo:** [`teoria/ejemplo_4_2_ciclo_vida_tarea.py`](teoria/ejemplo_4_2_ciclo_vida_tarea.py)
- **Mini enunciado:** Modelado del ciclo de vida de una tarea (`TareaIngesta`) con validación de transiciones entre estados (`pendiente`, `en_ejecucion`, `completada`).

```python
class TareaIngesta:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estado = "pendiente"
        self.filas_cargadas = 0

    def iniciar(self):
        if self.estado != "pendiente":
            print(f"[{self.nombre}] No se puede iniciar: estado actual '{self.estado}'")
            return
        self.estado = "en_ejecucion"
        print(f"[{self.nombre}] Iniciada")

    def cargar(self, filas):
        if self.estado != "en_ejecucion":
            print(f"[{self.nombre}] Carga rechazada: la tarea no está en ejecución")
            return
        self.filas_cargadas += filas
        print(f"[{self.nombre}] +{filas} filas (acumulado:{self.filas_cargadas})")

    def finalizar(self):
        if self.estado == "en_ejecucion":
            self.estado = "completada"
        print(f"[{self.nombre}] Estado final:{self.estado} con{self.filas_cargadas} filas")

tarea = TareaIngesta("ventas_diarias")
tarea.cargar(500)
tarea.iniciar()
tarea.cargar(12000)
tarea.cargar(8500)
tarea.iniciar()
tarea.finalizar()
```

### Ejemplo 4.3 · Modelado de negocio: Factura
- **Archivo:** [`teoria/ejemplo_4_3_factura.py`](teoria/ejemplo_4_3_factura.py)
- **Mini enunciado:** Gestión integral de una `Factura`: agregado de líneas con cantidades y precios, cálculo de subtotal, impuestos (IVA), total e impresión con formato tabular.

```python
class Factura:
    def __init__(self, numero, cliente, tipo_iva=0.21):
        self.numero = numero
        self.cliente = cliente
        self.tipo_iva = tipo_iva
        self.lineas = []

    def agregar_linea(self, concepto, cantidad, precio_unitario):
        self.lineas.append({"concepto": concepto, "cantidad": cantidad, "precio": precio_unitario})

    def subtotal(self):
        return round(sum([linea["cantidad"] * linea["precio"] for linea in self.lineas]), 2)

    def impuestos(self):
        return round(self.subtotal() * self.tipo_iva, 2)

    def total(self):
        return round(self.subtotal() + self.impuestos(), 2)

    def imprimir(self):
        print(f"Factura{self.numero} · Cliente:{self.cliente}")
        for linea in self.lineas:
            importe = linea["cantidad"] * linea["precio"]
            print(f"{linea['concepto']:<22}{linea['cantidad']:>3} x{linea['precio']:>8.2f} ={importe:>9.2f}")
        print(f"{'Subtotal':<38}{self.subtotal():>9.2f}")
        print(f"{'IVA ' + str(int(self.tipo_iva * 100)) + '%':<38}{self.impuestos():>9.2f}")
        print(f"{'TOTAL':<38}{self.total():>9.2f}")

factura = Factura("F-2026-0412", "Logística Iberia S.L.")
factura.agregar_linea("Licencia ETL (usuario)", 3, 49.90)
factura.agregar_linea("Soporte anual", 1, 1200.00)
factura.agregar_linea("Formación (jornada)", 2, 350.00)
factura.imprimir()
```

### Ejemplo 5.1 · Atributos de clase en sensores
- **Archivo:** [`teoria/ejemplo_5_1_sensor.py`](teoria/ejemplo_5_1_sensor.py)
- **Mini enunciado:** Uso de atributos de clase para valores constantes compartidos (`unidad = "°C"`) y contadores globales de instancias (`total_sensores`) en la clase `Sensor`.

```python
class Sensor:
    unidad = "°C"
    total_sensores = 0

    def __init__(self, codigo, ubicacion):
        self.codigo = codigo
        self.ubicacion = ubicacion
        Sensor.total_sensores += 1

    def describir(self, valor):
        return f"{self.codigo} ({self.ubicacion}):{valor}{self.unidad}"

s1 = Sensor("TMP-01", "Cámara frigorífica A")
s2 = Sensor("TMP-02", "Cámara frigorífica B")
s3 = Sensor("TMP-03", "Muelle de carga")

print(s1.describir(-18.4))
print(s3.describir(12.1))
print("Sensores registrados:", Sensor.total_sensores)
print(s2.total_sensores)
```

### Ejemplo 5.2 · Modificación de atributos de clase vs instancia
- **Archivo:** [`teoria/ejemplo_5_2_regla_calidad.py`](teoria/ejemplo_5_2_regla_calidad.py)
- **Mini enunciado:** Definición de un umbral compartido (`umbral_nulos`) en `ReglaCalidad`, sobrescritura específica en una instancia individual y posterior actualización global en la clase.

```python
class ReglaCalidad:
    umbral_nulos = 0.05

    def __init__(self, columna):
        self.columna = columna

    def evaluar(self, nulos, total):
        ratio = nulos / total
        resultado = "OK" if ratio <= self.umbral_nulos else "FALLO"
        return f"{self.columna}:{ratio:.1%} nulos (umbral{self.umbral_nulos:.0%}) ->{resultado}"

r_email = ReglaCalidad("email")
r_telefono = ReglaCalidad("telefono")
r_telefono.umbral_nulos = 0.20

print(r_email.evaluar(80, 1000))
print(r_telefono.evaluar(150, 1000))
print(vars(r_email))
print(vars(r_telefono))

ReglaCalidad.umbral_nulos = 0.10
print(r_email.evaluar(80, 1000))
print(r_telefono.evaluar(150, 1000))
```

### Ejemplo 5.3 · Antipatrón de atributo de clase mutable
- **Archivo:** [`teoria/ejemplo_5_3_cola_mensajes_error.py`](teoria/ejemplo_5_3_cola_mensajes_error.py)
- **Mini enunciado:** Demostración del efecto colateral al usar una lista mutable compartida como atributo de clase en `ColaMensajes`, provocando que todas las instancias compartan los mismos mensajes.

```python
class ColaMensajes:
    mensajes = []          # atributo de clase mutable: compartido por todas las colas

    def __init__(self, topic):
        self.topic = topic

    def publicar(self, mensaje):
        self.mensajes.append(mensaje)

pedidos = ColaMensajes("pedidos")
pagos = ColaMensajes("pagos")
pedidos.publicar("pedido 501 creado")
pagos.publicar("pago 77 confirmado")

print(pedidos.topic, pedidos.mensajes)
print(pagos.topic, pagos.mensajes)
print(pedidos.mensajes is pagos.mensajes)
```

### Ejemplo 6.1 · Representación de objetos con __str__ y __repr__
- **Archivo:** [`teoria/ejemplo_6_1_producto.py`](teoria/ejemplo_6_1_producto.py)
- **Mini enunciado:** Implementación de los métodos especiales `__str__` (para presentación legible al usuario final) y `__repr__` (para inspección técnica y desarrollo) en la clase `Producto`.

```python
class Producto:
    def __init__(self, sku, nombre, precio):
        self.sku = sku
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} ({self.sku}) -{self.precio:.2f} €"

    def __repr__(self):
        return f"Producto(sku='{self.sku}', nombre='{self.nombre}', precio={self.precio})"

p = Producto("SKU-4471", "Auriculares BT", 59.9)

print(p)
print(str(p))
print(repr(p))
print(f"Producto destacado:{p}")

catalogo = [p, Producto("SKU-1020", "Cargador USB-C", 19.95)]
print(catalogo)
```

### Ejemplo 6.2 · Formateo de eventos de log con __str__ y __repr__
- **Archivo:** [`teoria/ejemplo_6_2_evento_log.py`](teoria/ejemplo_6_2_evento_log.py)
- **Mini enunciado:** Modelado de eventos de registro (`EventoLog`) con representación formateada para salida en pantalla y representación inequívoca para filtrado y depuración en listas.

```python
class EventoLog:
    def __init__(self, timestamp, nivel, servicio, mensaje):
        self.timestamp = timestamp
        self.nivel = nivel
        self.servicio = servicio
        self.mensaje = mensaje

    def __str__(self):
        return f"{self.timestamp} [{self.nivel:<5}]{self.servicio:<12} |{self.mensaje}"

    def __repr__(self):
        return f"EventoLog('{self.timestamp}', '{self.nivel}', '{self.servicio}')"

eventos = [
    EventoLog("2026-10-26 02:00:01", "INFO", "ingesta", "Inicio de carga de ventas"),
    EventoLog("2026-10-26 02:03:47", "WARN", "ingesta", "Fichero tienda_12 llega vacío"),
    EventoLog("2026-10-26 02:05:10", "ERROR", "transform", "Columna 'importe' con texto no numérico"),
    EventoLog("2026-10-26 02:09:33", "INFO", "carga", "Lote publicado en zona curated"),
]

for evento in eventos:
    print(evento)

errores = [e for e in eventos if e.nivel == "ERROR"]
print(errores)
```

### Ejemplo 7.1 · Referencias, mutabilidad e identidad
- **Archivo:** [`teoria/ejemplo_7_1_referencias.py`](teoria/ejemplo_7_1_referencias.py)
- **Mini enunciado:** Paso de objetos como referencia a funciones, creación de alias de variables y distinción entre igualdad de identidad (`is`) e igualdad de valor (`==`) en `ClienteFidelidad`.

```python
class ClienteFidelidad:
    def __init__(self, id_cliente, puntos=0):
        self.id_cliente = id_cliente
        self.puntos = puntos

    def sumar_puntos(self, cantidad):
        self.puntos += cantidad

def aplicar_bono_bienvenida(cliente):
    cliente.sumar_puntos(200)

original = ClienteFidelidad("C-88", 100)
alias = original
alias.sumar_puntos(50)
print(original.puntos)
print(alias is original)

otro = ClienteFidelidad("C-88", 150)
print(otro is original)
print(otro.puntos == original.puntos)

aplicar_bono_bienvenida(otro)
print(otro.puntos)
print(original.puntos)
```

### Ejemplo 7.2 · Procesamiento de colecciones de objetos
- **Archivo:** [`teoria/ejemplo_7_2_envios.py`](teoria/ejemplo_7_2_envios.py)
- **Mini enunciado:** Operaciones sobre listas de objetos `Envio`: cálculo de métricas agregadas (peso total), filtrado por comprensión, agrupación por destino y ordenación con `sorted()` mediante función clave.

```python
class Envio:
    def __init__(self, id_envio, destino, peso_kg, entregado):
        self.id_envio = id_envio
        self.destino = destino
        self.peso_kg = peso_kg
        self.entregado = entregado

    def __repr__(self):
        return f"Envio({self.id_envio},{self.destino},{self.peso_kg} kg)"

def obtener_peso(envio):
    return envio.peso_kg

envios = [
    Envio("E-01", "Madrid", 2.5, True),
    Envio("E-02", "Sevilla", 14.0, False),
    Envio("E-03", "Madrid", 0.8, True),
    Envio("E-04", "Bilbao", 7.2, False),
    Envio("E-05", "Sevilla", 3.1, True),
]

peso_total = sum([e.peso_kg for e in envios])
pendientes = [e.id_envio for e in envios if not e.entregado]

envios_por_destino = {}
for e in envios:
    envios_por_destino[e.destino] = envios_por_destino.get(e.destino, 0) + 1

mas_pesados = sorted(envios, key=obtener_peso, reverse=True)[:2]

print("Peso total:", round(peso_total, 2), "kg")
print("Pendientes:", pendientes)
print("Envíos por destino:", envios_por_destino)
print("Los 2 más pesados:", mas_pesados)
```

### Ejemplo 7.3 · Composición de objetos: Pipeline y Etapas
- **Archivo:** [`teoria/ejemplo_7_3_pipeline_etapas.py`](teoria/ejemplo_7_3_pipeline_etapas.py)
- **Mini enunciado:** Patrón de composición donde una clase `Pipeline` gestiona y ejecuta secuencialmente una lista de objetos `Etapa`, calculando además la duración total del proceso.

```python
class Etapa:
    def __init__(self, nombre, duracion_seg):
        self.nombre = nombre
        self.duracion_seg = duracion_seg
        self.ejecutada = False

    def ejecutar(self):
        self.ejecutada = True
        return f"  OK{self.nombre} ({self.duracion_seg}s)"

class Pipeline:
    def __init__(self, nombre):
        self.nombre = nombre
        self.etapas = []

    def agregar_etapa(self, etapa):
        self.etapas.append(etapa)

    def duracion_total(self):
        return sum([etapa.duracion_seg for etapa in self.etapas])

    def ejecutar(self):
        print(f"Pipeline '{self.nombre}' ({len(self.etapas)} etapas)")
        for etapa in self.etapas:
            print(etapa.ejecutar())
        print(f"Duración total:{self.duracion_total()}s")

pipeline = Pipeline("ventas_nocturno")
pipeline.agregar_etapa(Etapa("extraer_ficheros_tiendas", 120))
pipeline.agregar_etapa(Etapa("validar_esquema", 35))
pipeline.agregar_etapa(Etapa("deduplicar_tickets", 48))
pipeline.agregar_etapa(Etapa("publicar_zona_curated", 60))

print([etapa.ejecutada for etapa in pipeline.etapas])
pipeline.ejecutar()
print([etapa.ejecutada for etapa in pipeline.etapas])
```

