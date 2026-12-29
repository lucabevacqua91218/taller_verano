#Dado una cadena, devolver la cadena con cada palabra invertida. La cadena tiene sólo caracteres alfanuméricos y espacios. "Esto es ejemplo"->"otsE se olpmeje"

cadena=input("Ingrese una cadena de texto para que las palabras sean invertidas:")

def palabras_alberres(frase):
    palabras = frase.split()

    for word in range(len(palabras)):
        palabras[word] = palabras[word][::-1]
    nueva = " ".join(palabras)
    return nueva

resultado=palabras_alberres(cadena)
print(resultado)
# Martu: Perfecto! Te recomiendo que en lugar de hacer un print dentro de la función, devuelvas la nueva cadena con return.

# Martu: Excelente!
#Gonzalo: ahora perfecto, sin prints destructivos dentro de las funciones!!!