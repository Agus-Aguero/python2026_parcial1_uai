# ejercicio_5.py
import csv

# El Error: with open(r"C:\Users\Navegador\Downloads\estudiantes.csv", mode="r", encoding="utf-8") as archivo:
# Corrección: Usamos una ruta relativa para garantizar la portabilidad del código
with open("estudiantes.csv", mode="r", encoding="utf-8") as archivo:
    
    lector_dict = csv.DictReader(archivo)
    
    for fila in lector_dict:
        print(fila["nombre"])