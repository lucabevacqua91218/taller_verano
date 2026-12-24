#19. El desafío de Collatz

#Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
#- Si es par, dividirlo por 2.
#- Si es impar, multiplicarlo por 3 y sumarle 1.
#- Terminar cuando el número llegue a 1.
#Imprimir los valores obtenidos y la cantidad de operaciones realizadas.
numero=int(input("Ingrese un valor para este número"))
value =[]
operaciones=0
while numero!=1:
    
    if numero%2==0:
        numero=numero/2
        
    else:
        numero = numero * 3 + 1

    value.append(numero)
    operaciones += 1

print(value)
print("Cantidad de operaciones:", operaciones)

#ejercicio terminadovich :D

# Martu: Muy bien!!