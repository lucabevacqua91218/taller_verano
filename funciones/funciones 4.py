#Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un . "esto es ejemplo"->"Esto es ejemplo."
frase=input("Ingrese una cadena de texto para verificar su gramática:")

def gramatica(cadena):
    if cadena[0].isupper() and cadena[-1]==".":
        print("El formato de la cadena es correcto")
    else:
        print("Formato incorrecto")
        print("Nota: Una oración debe empezar con mayúscula y terminar con un punto")

gramatica(frase)

# Martu: Rehacer. El ejercicio pide que se devuelva la cadena en formato correcto, no solo verificarla. Es útil saber que 
# las funciones siempre tienen que devolver algo!! :)