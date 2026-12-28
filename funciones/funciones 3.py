#Dado un conjunto de números, y un número aparte, devolver cuál es el número del conjunto más cercano al dado. {4,6,12,15,22}, 9->6 (podría haber devuelto 12 también)

import random
conjunto = set(random.sample(range(10000), 20))
N=int(input("Ingrese un número entero para determinar la proximidad con elementos del conjunto:"))
def numero_proximo(numero):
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
       
numero_proximo(N) # TODO (Martu): Eliminar esta llamada.
print(conjunto)
print(numero_proximo(N))

#estaba aburrido  m puse a hacer un conjunto de numeros random jeje

# Martu: Está muy bien!! Aunque te recomiendo que no uses variables globales... Es preferible que pases el conjunto como parámetro a 
# la función...