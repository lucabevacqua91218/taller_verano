#Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un . "esto es ejemplo"->"Esto es ejemplo."

frase=input("Ingrese una cadena de texto para verificar su gramática:")

def gramatica(cadena):
    cadena = cadena.capitalize()
    # Convierte la primera letra de la cadena en mayúscula
    # y todas las demás en minúsculas.

    if cadena[-1] != ".":
        cadena = cadena + "."
        # Si el último carácter no es un punto, lo agrega.

    partes = cadena.split(". ")
    # Separa la cadena cada vez que encuentra un punto seguido de un espacio.
    # Guarda cada oración en una lista.

    for i in range(1, len(partes)):
        # Recorre la lista comenzando desde la segunda oración.
        partes[i] = partes[i].capitalize()
        # Pone la primera letra de cada oración en mayúscula
        # y las demás en minúsculas.

    cadena = ". ".join(partes)
    # Une nuevamente todas las oraciones utilizando ". " como separador.

    return cadena
    # Devuelve la cadena con el formato corregido.

print(gramatica(frase))
# Imprime la cadena corregida.


#ahora si lo corregi y de paso puse un split para que tome como separador el caracter "."
#esto en caso de que haya otro punto para que lo que siga sea una mayuscula tmb

# Martu: Bien! Aunque, en caso de que la cadena sea, por ejemplo, 'hola....', la oración que devuelve la función no es
# gramaticalmente correcta... :) Solo te faltaría manejar ese caso!