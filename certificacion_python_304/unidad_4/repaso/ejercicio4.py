def convertir(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print(f"temperatura invalida '{texto}' no es un numero")
    else:
        metros = centimetros / 100
        return metros
print("convertir('250')", convertir("250"))
print("convertir('dos')", convertir("dos"))