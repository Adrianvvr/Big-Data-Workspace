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
