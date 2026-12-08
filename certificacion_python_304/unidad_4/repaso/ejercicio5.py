entradas = ("12", "doce", "0", "101", "25", "8", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        cantidad = int(texto)

    
        if 1<= cantidad <= 100:
                print(f"{texto} aceptada")
                total_piezas =total_piezas + cantidad
                entradas_aceptadas  = entradas_aceptadas + 1
        else:
                print(f"{texto} rechaza por cantidad fuera de rango")

    except ValueError:
            print(f"{texto} rechazada por formato")
    finally:
            print("fin del intento")

print("tota de piezas:", total_piezas)
print("entradas aceptada:", entradas_aceptadas)
