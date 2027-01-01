#18. Descarga de una batería
#El programa genera un número secreto entre 1 y 100. 
#import random # poner esta línea al principio para importar la librería de generación de números aleatorios.

#nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!

#El usuario debe intentar adivinarlo ingresando números.
#Después de cada intento, el programa debe indicar si el número secreto #es mayor o menor que el ingresado.
#Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de #intentos realizados.

import random
numero=random.randint(1,100)
N=int(input("Ingrese un valor para N:"))
intentos=0
while N != numero:

    intentos += 1

    if numero > N:
        print("El número secreto es mayor.")

    elif numero < N:
        print("El número secreto es menor.")

    N = input("Ingresá un nuevo número: ")

    while not N.isdigit(): #Repite la condición de isdigit() de mas arriba en el bucle
        print("El valor ingresado no es un entero.")
        N = input("Ingresá un número entero: ") 

    N = int(N) #convierte el valor en un entero

intentos += 1 #va agregando a la variable intentos un numero

print("¡FELICIDADES! Adivinaste el número.")
print("Cantidad de intentos:", intentos)

# Martu: Excelente!!