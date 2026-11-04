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


    
