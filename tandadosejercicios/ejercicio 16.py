#16. Análisis de palabras
# Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras y cuyos valores sean la cantidad de letras.

#Ejemplo:
#["robot", "sensor", "pala", "motor"]
#Resultado:
#{"robot": 5, "sensor": 6, "pala": 4, "motor": 5}

lista=["o","python","computadora","pala","Sensor","CAETI"]
diccionario={}

for elements in lista:
    diccionario[elements]=len(elements) # define cada elemento como su longitud  y agerga al dicccionario
print("diccionario:",diccionario)

#diccionario[elements] accede a la clave (posición)elements del diccionario
#luego define su valor como len(elements), osea la cantidad de caracteres
# Martu: Excelente!