# ejercicio 11: Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.
lista=[2,3,5,7,11,13,17,19]
N=int(input("ingrese el valor de N:"))
print("N=",N)
if N >= len(lista):
    print("El valor de N es mayor que la longitud de la lista, ingrese otro valor.")
else:
    lista = lista[N:] + lista[:N]
    print(lista)

