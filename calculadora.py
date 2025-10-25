def sumar(a, b):
    print("Sumando números:", a, "y", b)
    return a + b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: división por cero"

print("Suma:", sumar(4, 2))
print("División:", dividir(4, 2))