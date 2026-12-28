#funciones 6:Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
cadena=input("ingrese una cadena de texto para contar sus digitos:")

def digitos_cadena(cadena):
    contador=0
    for elements in cadena:
       if elements.isdigit():
            contador=contador+1
    print("la cantidad de digitos en la cadena es de:",contador)

digitos_cadena(cadena)

# Martu: Muy bien!!! Idem del comentario del ejercicio anterior :).