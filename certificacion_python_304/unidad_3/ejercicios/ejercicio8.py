"""intentar eliminar u archivo y avisa si el archivo existe"""
import os

try:
    #busca el archivo en la carpeta de trabajo
    #eh intenta eliminarlo
    os.remove("borrador_inexistente.txt")
except FileNotFoundError:
    print("el borrador  ya no existe")
    
