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