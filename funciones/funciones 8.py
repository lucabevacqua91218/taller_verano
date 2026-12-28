#funciones 8:Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None. "Esto es una estatua", "st"->13 / "Esto es una estatua", "una" -> None

C1=input("Ingrese una cadena de texto:")
C2=input("Ingrese la porcion de cadena para buscar en la segunda posición:")

def cadenas_detexto(C1,C2): # NOTE (Martu): Podrías renombrar la función a algo más descriptivo, como "segunda_ocurrencia".
   posicion=C1.find(C2)
   if posicion == -1:
    return None

   segunda_posicion=C1.find(C2,posicion+1)
   if segunda_posicion == -1:
        return None
   else:
    return (segunda_posicion)
   
print(cadenas_detexto(C1,C2))

# Martu: Impecable!! Eso sí, te recomiendo que no declares C1/2 como constantes (o sea, con mayúsculas), ya que son variables que 
# provienen del input...