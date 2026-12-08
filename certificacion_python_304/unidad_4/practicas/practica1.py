def convertir_minutos_a_horas(minutos):
    return minutos / 60
try:
    minutos = float(input("ingresa los minutos: "))
except ValueError:
    print("error: debes ingresar un numero ")
else:
    convertir_horas_a_minutos(horas)
    print(f"{minutos} minutos son {horas:.2f} horas")
finally:
    print("programa finalizado")