from datetime import datetime
fecha = datetime(2026, 11, 9, 14, 30)
print(fecha.strftime("%y-%m-%d %h:%m"))
print("dia de la semana:", fecha.weekday())