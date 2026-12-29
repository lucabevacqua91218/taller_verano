#Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5

cadena=input("ingrese una cadena de texto:")

def cadena_count(cadena):
    cantidad=0
    for caracteres in range(len(cadena)):
       if cadena[caracteres]==".":
            cantidad=cantidad+1
            continue # NOTE (Martu): No hace falta poner el continue
       else:
            break
    print("la cantidad de caracteres al principio que coinciden con un punto es de:", cantidad)
    #Gonzalo: no recomiendo poner prints dentro de una función. Que me devuelva las cosas y las imprimo afuera.

cadena_count(cadena)

#esta solucion se me ocurrio pero voy a pensar otra pq al profe gonza no le gusta el break

# Martu: Muy bien!!! Igualmente, yo no estoy encontra de los break :)

def cadena_count(cadena): # Gonzalo: esta es linda!!!!!! ESTA ES LA QUE VALE!!!
    contador=0
    while contador < len(cadena) and cadena[contador] == ".":
        contador += 1

    return contador

cadena=input("ingrese una cadena de texto:")
print(cadena_count(cadena))

#se me ocurrio despues q es mas facil con un while

# Martu: Perfecto!! Con el while se simplifica bastante el código, pero las dos soluciones son válidas.
# Gonzalo: fijate el comentario que te hizo Martu arriba con respecto al continue.