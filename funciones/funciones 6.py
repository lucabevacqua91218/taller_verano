#funciones 6:Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
cadena=input("ingrese una cadena de texto para contar sus digitos:")

def digitos_cadena(cadena):
    contador=0
    for elements in cadena:
       if elements.isdigit():
            contador=contador+1
    return(contador)

con_digitos=digitos_cadena(cadena)
print(con_digitos)
# Martu: Muy bien!!! Idem del comentario del ejercicio anterior :).

# Martu: :)
# Gonzalo: idem comentario anterior también! Muy bien! :)