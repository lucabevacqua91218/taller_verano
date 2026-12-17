cadena="Y va el tercero y va el tercero y gol de river gol de river gooooool"
print(cadena[0:1])
#si fuera una palabra mas larga el rango es (0:1+n)
#como las cadenas son solo letras y palabras si se queire imprimir otra palabra se debe utilizar un rango como en este caso:
#print(cadena[8:15])
#aca se imprime la palabra tercero

# TODO (Martu): Rehacer! Es correcto slicear la cadena, pero pensá en qué tipo de caracter separa cada una de las palabras de la cadena y 
# hallá su índice para saber qué slice del string tomar! :) 
# NOTE: La resolución que propusiste, es a lo que llamamos hardcoding, lo que quiere decir que estás escribiendo
# los índices de manera fija en el código, en lugar de calcularlos dinámicamente según la posición de los caracteres que te interesan.