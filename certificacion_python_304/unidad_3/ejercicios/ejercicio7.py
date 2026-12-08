"""demuestra como crear, verificar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory
#crear una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    #contruye la ruta de borrador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta,"borrador.txt")
    #el modo x crea un archivo nuevo y evita sobreescribirlo
    with open(ruta,"x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion")
    #exist() comprueba si la ruta existe en isfale() comprueba
    # si el archivo existe
    print("existe", os.path.exists(ruta))
    print("es archivo", os.path.isfile(ruta))
    #el bloque with open() ya cerro el archivo ahoa se puede eliminar 
    os.remove(ruta)
    print("aun existe",os.path.exists(ruta))