import psutil
import time

print("Системный монитор")

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage('/')

print(f"Загрузка CPU: {cpu}%")
print(f"Использовано RAM: {memory.percent}%")
print(f"Загруженность диска: {disk.percent}%")
