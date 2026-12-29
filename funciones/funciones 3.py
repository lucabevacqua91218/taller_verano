import random

conjunto = set(random.sample(range(10000), 20))
N=int(input("Ingrese un número entero para determinar la proximidad con elementos del conjunto:"))

def numero_proximo(numero, conjunto):
    diccionario={}
    for values in conjunto:
        diccionario[values]=abs(values-numero)

    cercano = min(diccionario, key=diccionario.get) 
    # diccionario.get: obtiene el valor asociado a cada clave.
    #min(): busca la clave cuyo valor sea menor.

    cercano = min(clave for clave in diccionario if diccionario[clave] == diccionario[cercano])
    return cercano
       # Recorre las claves del diccionario que tienen la misma diferencia mínima.
       # Compara esas claves entre sí.
       # Devuelve la clave menor usando min().

print(conjunto)
print(numero_proximo(N, conjunto))

#estaba aburrido  m puse a hacer un conjunto de numeros random jeje
#Correccion lista, no se pq no se me ocurrio poner conjunto como parametro

# Martu: Está muy bien!! Aunque te recomiendo que no uses variables globales... Es preferible que pases el conjunto como parámetro a 
# la función...

# Martu: Excelente!
# Gonzalo: impecable!
