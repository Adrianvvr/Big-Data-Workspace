class Empleado:

    def __init__(self, id_empleado, nombre, salario_base, departamento):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self. departamento = departamento

    def mostrar_informacion(self):
        print(f"ID: {self.id_empleado} | Nombre: {self.nombre}")
        print(
        f"Departamento: {self.departamento} | Salario Base:"
        f" {self.salario_base} €"
        )

class Desarrollador(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, lenguaje_principal, nivel):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.lenguaje_principal = lenguaje_principal
        self.nivel = nivel

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Rol: Desarrollador ({self.nivel})")
        print(f"Lenguaje Principal: {self.lenguaje_principal}")

class AnalistaDatos(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, herramienta_bi, especialidad):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.herramienta_bi = herramienta_bi
        self.especialidad = especialidad

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Rol: Analista de Datos")
        print(
            f"Herramienta BI: {self.herramienta_bi} | Especialidad:"
            f" {self.especialidad}"
    )

class AdministradorSistemas(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento, sistema_operativo, certificacion):
        super().__init__(id_empleado, nombre, salario_base, departamento)
        self.sistema_operativo = sistema_operativo
        self.certificacion = certificacion

    def mostrar_informacion(self) -> None:
        super().mostrar_informacion()
        print(f"Rol: Administrador de Sistemas")
        print(
            f"SO Principal: {self.sistema_operativo} | Certificación:"
            f" {self.certificacion}"
        )




dev1 = Desarrollador(
    "DEV-01", "Lucía Santos", 38000.0, "Ingeniería", "Python", "Senior"
)
dev2 = Desarrollador(
    "DEV-02", "Carlos Vera", 28000.0, "Ingeniería", "TypeScript", "Junior"
)

analista1 = AnalistaDatos(
    "DAT-01",
    "Elena Morales",
    35000.0,
    "Business Intelligence",
    "Power BI",
    "Finanzas",
)
analista2 = AnalistaDatos(
    "DAT-02",
    "Javier Ruiz",
    42000.0,
    "Business Intelligence",
    "Tableau",
    "Machine Learning",
)

sysadmin1 = AdministradorSistemas(
    "SYS-01",
    "Marcos Gil",
    36000.0,
    "Infraestructura",
    "Linux / Debian",
    "RHCE",
)
sysadmin2 = AdministradorSistemas(
    "SYS-02",
    "Sara Ortega",
    40000.0,
    "Infraestructura",
    "Windows Server / Azure",
    "AZ-104",
)

empleados = [dev1, dev2, analista1, analista2, sysadmin1, sysadmin2]

print("=== REGISTRO GENERAL DE EMPLEADOS ===")
for empleado in empleados:
  empleado.mostrar_informacion()
  print("-" * 40)