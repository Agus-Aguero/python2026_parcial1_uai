# ejercicio_3.py

palabras = ["hola", "mundo", "python"]

# El Error:
# for palabra in palabras:
#    palabras_mayusculas.append(palabra.upper())

# Corrección: Reemplazamos el bucle for y el .append() por una list
palabras_mayusculas = [palabra.upper() for palabra in palabras]

print(palabras_mayusculas)