#solicitamos el dato cliente
cliente= input("nombre:").strip()
#solicitamos el dato cantidad
cantidad=int(input("cantidad:"))
#solicitamos el dato precio
precio=float(input("precio por unidad"))
#calcular el subtotal
subtotal=precio*cantidad
#mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")
