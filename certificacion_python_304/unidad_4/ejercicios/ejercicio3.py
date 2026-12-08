texto = input("¿cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados{cantidad}")
except ValueError:
    print(" ecribe un numero entero")
print("fin del registro")