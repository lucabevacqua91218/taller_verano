#Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres. Si tiene un nro impar de caracteres, completar el último par con guión bajo. "Un ejemplar"->["Un", " e", "je", "mp","la", "r_"]

def cadena_en_caracteres(cadena):
    lista=[]
    for i in range (0,len(cadena),2):
        lista.append(cadena[i:i+2])
    if len(cadena) %2 !=0:
       lista[-1]=lista[-1]+"_"
    return lista
    print(lista) #logramos que el programa devuelva la lista tanto asi como abajo

print(cadena_en_caracteres("El profe gonza es el mejor")) #Gonzalo: :)!!!

#el print de abajo es efectivo ya que toma cadena de caracteres e imprime 
# sus cambios posteriores en la función 

# Martu: Excelente!! Te recomiendo que para clarificar un poco el código, escribas el nombre de la función separando cada palabra con "_". 
# También, podrías eliminar la primer llamada a la función, y solo dejar la del print!

# Martu: Bien!
#Gonzalo: perfecto!
