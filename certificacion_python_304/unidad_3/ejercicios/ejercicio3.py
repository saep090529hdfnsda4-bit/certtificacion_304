#definir texto base con {}
plantilla="{}|subtotal|{:.2f}"
cliente="pedro"
subtotal=300.67
expresion=plantilla.format(cliente,subtotal)
print(expresion)

