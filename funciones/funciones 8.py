#funciones 8:Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que parecae C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None. "Esto es una estatua", "st"->13 / "Esto es una estatua", "una" -> None

c1=input("Ingrese una cadena de texto:")
c2=input("Ingrese la porcion de cadena para buscar en la segunda posición:")

def segunda_aparicion(c1,c2):
   posicion=c1.find(c2)
   if posicion == -1:
    return None

   segunda_posicion=c1.find(c2,posicion+1)
   if segunda_posicion == -1:
        return None
   else:
    return (segunda_posicion)
   
print(segunda_aparicion(c1,c2))

#corregido el tema de las mayusculas

# Martu: Muy bien! Recordá la indentación en el else :)
#Gonzalo: perfecto! Ahora sí, muy bien!