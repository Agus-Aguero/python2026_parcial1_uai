# Video de recuperación — [Agustin Aguero]

**Fecha:** [16/07/2026]  
**Link al video:** [https://drive.google.com/drive/folders/1bvcbKqi0KbrwSC0zpCZL6ZKsVx4lHAf6?usp=sharing]  
**Duración:** [10 minutos]

---

## Transcripción


EJERCICIO 1
"Hola, voy a explicar la corrección del Ejercicio 1.
Por qué la versión original estaba mal: En mi entrega original, en la última línea usé print("Hola,", nombre). El error conceptual acá fue usar la concatenación por coma que trae por defecto la función print, en lugar de usar un método real de formateo de strings. La coma simplemente le pasa dos argumentos separados al print y este les inyecta un espacio en el medio, pero es una mala práctica si queremos tener control total sobre el texto o armar mensajes más complejos.
Cómo resolví la nueva versión paso a paso:
1.	Primero, mantuve el input pidiéndole el nombre al usuario.
2.	Luego, dejé las validaciones donde uso el método .strip() para limpiar espacios accidentales y el método .title() para que el formato quede con la inicial en mayúscula.
3.	Finalmente, apliqué la corrección en la última línea: reemplacé la coma por una f-string. Puse la letra 'f' antes de las comillas y encerré la variable 'nombre' entre llaves.
De esta forma, usando print(f"Hola, {nombre}"), el código ahora inserta la variable directamente adentro del string, siendo una solución mucho más limpia, legible y acorde a las buenas prácticas de Python. No me surgió ninguna duda adicional al hacer esta corrección."


EJERCICIO 3
"Voy a explicar la corrección del Ejercicio 3.
Por qué la versión original estaba mal: En mi primera entrega, utilicé un bucle for tradicional, creando primero una lista vacía y luego usando el método .append() en cada iteración para agregar las palabras en mayúscula. El concepto que me faltó aplicar acá es el de las list comprehensions o comprensión de listas. Si bien el for con .append() funciona, en Python se considera una mala práctica para este caso específico, ya que es más lento y requiere más líneas de código que la alternativa nativa 
Cómo resolví la nueva versión paso a paso:
1.	Mantuve la lista original llamada palabras con los strings iniciales.
2.	Eliminé la declaración de la lista vacía palabras_mayusculas y el bloque del bucle for.
3.	En su lugar, inicialicé la variable palabras_mayusculas asignándole directamente el resultado de una list comprehension: [palabra.upper() for palabra in palabras].
4.	Esta sintaxis evalúa la expresión palabra.upper() para cada elemento dentro de la lista iterada, construyendo la nueva lista en una sola línea de manera mucho más eficiente y limpia. Finalmente, dejé el print para mostrar el resultado.

EJERCICIO 5
"Voy a explicar la corrección del Ejercicio 5.
Por qué la versión original estaba mal: En el código original, abría el archivo utilizando una ruta absoluta apuntando directamente a la carpeta de descargas de mi usuario en Windows. El concepto que no tuve en cuenta acá fue el de la portabilidad del software. Hardcodear una ruta absoluta hace que el script solo funcione en mi entorno local. Si otra persona clona el repositorio o si el código se ejecuta en un entorno de producción o en un sistema operativo distinto, el programa va a fallar con un FileNotFoundError porque esa ruta de archivos no existe en su máquina.
Cómo resolví la nueva versión paso a paso:
1.	Mantuve la importación del módulo csv y la estructura del administrador de contexto with open.
2.	Corregí el primer argumento de la función open(), eliminando toda la cadena de directorios locales de Windows y reemplazándola simplemente por "estudiantes.csv".
3.	Al usar esta ruta relativa, el intérprete de Python va a buscar el archivo de datos en el mismo directorio desde donde se está ejecutando el script. Esto garantiza que el proyecto sea modular y portable, permitiendo que corra correctamente al ser evaluado en el repositorio remoto.
4.	El resto de la lógica para leer las filas con DictReader e imprimir el campo nombre se mantuvo exactamente igual, ya que su funcionamiento era correcto.
Con este cambio el ejercicio queda resuelto bajo las buenas prácticas de desarrollo. No se presentaron más dudas sobre este punto."



EJERCICIO 8
" Paso a explicar la resolución del Ejercicio 8.
Por qué la versión original estaba mal: En mi entrega original del parcial, directamente no incluí este ejercicio porque se me pasó por alto por una cuestión de tiempo y organización, por lo que no hubo un error de código sino una omisión completa.
Cómo resolví la nueva versión paso a paso:
1.	El objetivo era crear una clase sencilla, así que definí class Libro.
2.	Luego implementé el método inicializador __init__, que actúa como el constructor de la clase. Le pasé el parámetro self y los atributos titulo y autor para instanciar el objeto.
3.	El paso clave fue implementar el método mágico __str__. Esto es fundamental para que el objeto tenga una representación en texto legible. Si no incluyera el __str__, al imprimir el objeto solo vería su referencia en memoria. Lo configuré para que retorne una f-string con el formato 'Título por Autor'.
4.	Finalmente, instancié un objeto de la clase pasando 'El Aleph' y 'Jorge Luis Borges', y al hacer un print(libro), el sistema llama automáticamente al método __str__ y muestra el texto correctamente formateado.
Al ver el tema con tranquilidad, los conceptos de clases y constructores en Python me resultaron claros y no me quedaron dudas sobre esta resolución."
