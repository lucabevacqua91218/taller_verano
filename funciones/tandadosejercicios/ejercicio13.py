#ejercicio 13: Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, o False en caso contrario:
#- Tiene exactamente nueve caracteres.
#- Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
#- Los tres caracteres centrales son diferentes entre sí.
#Ejemplo: "ABC123CBA" → True.
#
#Ejemplo: "ABC121CBA" → False.

cadena = input("Ingrese una cadena de texto: ")

if len(cadena) == 9:#SOLO SI LA LONGITUD ES 9 EMPIEZA A HACER EL RESTO DE LA COMPROBACION
    caracter_a = cadena[0]
    caracter_b = cadena[1]
    caracter_c = cadena[2]
    caracter_d = cadena[3]
    caracter_e = cadena[4]
    caracter_f = cadena[5]
    caracter_g = cadena[6]
    caracter_h = cadena[7]
    caracter_i = cadena[8]  #Definimos la posicion de cada caracter para poder compararlos entre si

    if caracter_a == caracter_i and caracter_b == caracter_h and caracter_c == caracter_g:
        if caracter_d != caracter_e and caracter_d != caracter_f and caracter_e != caracter_f:
            print("True")
 
    else:
        print("False")

    #Explicação concluída :)

# Martu: Bien!! Como TODO, te invito a que trates de usar bucles, slcicing y distintas estructuras que fuimos viendo en clase para poder
# simplificar el código y, por ejemplo, evitar definir cada caracter de la cadena individualmente... :)

cadena = input("Ingrese una cadena de texto: ")

if len(cadena) == 9:
   if cadena[0:3] == cadena[8:5:-1]:
       if cadena[3] != cadena[4] and cadena[3] != cadena[5] and cadena[4] != cadena[5]:
            print("True")
       else:
           print("False")
   else:
       print("False")
else:
   print("False")


#METODO USANDO SLICING Y CONDICIONALES
#Gonzalo: Perfecta esta segunda versión, me gusta mucho más que la primera. 
# Martu: Comparto!!!