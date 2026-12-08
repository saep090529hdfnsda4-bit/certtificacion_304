#pedro vadhyr sanchez esquivel
#ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
def crear_archivo():
    try:
        with open("datos.txt","x", encoding="utf-8") as  archivo:
            archivo.write(input("coloca tu nombre:"))
            archivo.write(input("ingresa tu grupo:"))
            archivo.write(input("ingresa tu promedio:"))
            print("archivo creado")
    except FileExistsError:
        print("el archivo ya existe")
def leer_archivo():
    with open("datos.txt","r", encoding="utf-8") as  archivo:
     archivo.seek(0)
     #recorre las linas una por una.
    for linea in archivo:
        print(linea.rstrip("\n"))
print("1.crear archivo")
print("2.leer archivo")
opcion=int(input("introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()