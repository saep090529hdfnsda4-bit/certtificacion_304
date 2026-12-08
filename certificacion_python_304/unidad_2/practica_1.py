def calcular_promedio(*calificaciones):
    return sum(calificaciones) / len(calificaciones)
c1 = float(input("calificacion 1: "))
c2 = float(input("calificacion 2: "))
c3 = float(input("calificacion 3: "))
c4 = float(input("calificacion 4: "))
print("el promedio es:",calcular_promedio(c1, c2, c3, c4))