# ejercicio 11: Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.
lista=[2,3,5,7,11,13,17,19] #definimos lista con valores entremos
N=int(input("ingrese el valor de N:")) #pedimos al usuario que ingrese el valor de N
print("N=",N)
if N >= len(lista):
    print("El valor de N es mayor que la longitud de la lista, ingrese otro valor.") #evita que N sea mayor que la longitud de la lista
else:
    lista = lista[N:] + lista[:N] #lista[N:] toma todos los elementos de la lista desde el índice N hasta el final, mientras que lista[:N] toma los primeros N elementos de la lista. Al concatenar estas dos partes, se obtiene una nueva lista con los primeros N elementos desplazados al final.
    print(lista)

#agrego explicación (tuve que comitear dos veces pq escribi mal explicación)

# Martu: Genial!