def ahorro_iterativo(capital, anios):
    total = capital
    for _ in range(anios):
        total *= 1.02
    return total


def ahorro_recursivo(capital, anios):
    if anios == 0:
        return capital
    return ahorro_recursivo(capital * 1.02, anios - 1)


print(round(ahorro_iterativo(1000, 5), 2))
print(round(ahorro_recursivo(1000, 5), 2))