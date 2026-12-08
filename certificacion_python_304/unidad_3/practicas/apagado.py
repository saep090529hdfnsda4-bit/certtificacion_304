import subprocess
from datetime import datetime, timedelta
from math import ceil
ahora = datetime.now()
hora_apagado = ahora.replace(hour=22, minute=0, second=0, microsecond=0)
if hora_apagado <= ahora:
    hora_apagado += timedelta(days=1)
segundos = int((hora_apagado - ahora).total_seconds())
print(segundos)
subprocess.run(["shutdown", "/s", "/t", str(segundos)], check=True)
print(f"apagado programado para el {hora_apagado:%d/%m/%Y a las %H:%M}.")