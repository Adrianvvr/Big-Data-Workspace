def total_gastos(gastos):
    if not gastos:
        return 0
    return gastos[0] + total_gastos(gastos[1:])

print(total_gastos([12.5, 30, 7.5, 50]))
print(total_gastos([]))