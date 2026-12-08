#pedro vadhyr sanchez esquivel
def promedio(n1, n2, n3):
    resultado = (n1 + n2 + n3) / 3
    if resultado > 10:
        raise ValueError("el promedio no debe ser mayor a 10")
    return resultado
n1 = float(input("ingresa el primer numero: "))
n2 = float(input("ingresa el segundo numero: "))
n3 = float(input("ingresa el tercer numero: "))
print("el promedio es:",promedio(n1, n2, n3))
    