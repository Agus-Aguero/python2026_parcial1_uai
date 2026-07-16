# ejercicio_1.py
nombre = input("Ingresá tu nombre: ")

nombre = nombre.strip()
nombre = nombre.title()

# El Error: print("Hola,", nombre)
# Corrección: Usamos f-string para formatear el mensaje
print(f"Hola, {nombre}")