#Dado un número entero, imprimir la cantidad de ceros que hay al final del número. 

numero=int(input("Ingrese un número entero:"))
if "0" not in str(numero): #si el número cero directamente no está no hay que contar nada
    print("El número no contiene dígitos iguales a 0")

else:
    cantidad = str(numero).count("0") #str(numero) convierte el número entero en una cadena de caracteres
    print("La cantidad de dígitos cero es de:", cantidad)

#la función count() cuenta cuántas veces aparece un carácter específico en una cadena de caracteres.

#ready la tareita :p 

# Martu: Rehacer. La función "count" me dice la cantidad total de ceros, o sea que, si hay ceros en medio del número también los cuenta. 
# Lo que queremos es contar solo los ceros al final del número... :) Tenés que recorrer el número de una manera que te asegure que sólo se
# cuentan los ceros al final del número!