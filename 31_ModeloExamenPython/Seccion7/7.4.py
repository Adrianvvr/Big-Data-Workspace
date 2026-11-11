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