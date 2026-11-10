def es_palindromo(texto):
    if len(texto) <= 1:
        return True
    if texto[0] != texto[-1]:
        return False
    return es_palindromo(texto[1:-1])


print(es_palindromo("reconocer"))
print(es_palindromo("radar"))
print(es_palindromo("python"))