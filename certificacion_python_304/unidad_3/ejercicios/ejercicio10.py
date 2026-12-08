import sys

if len(sys.argv) !=3:
    sys.exit("uso: python ejercicio10.py nombre repeticiones")

nombre = sys.argv[1]
repeticiones = int(sys.argv[2])
print(f"hola, {nombre}. repeticiones {repeticiones}")