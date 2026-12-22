#EJERCICIO 12: Dada una cadena, generar una nueva cadena colocando primero los caracteres pares y luego los impares
#A partir de la cadena cifrada, reconstruir la cadena original. Debe funcionar tanto para cadenas de longitud par como impar.
#Ejemplo: "ABCDEFG" → "ACEGBDF" → "ABCDEFG"

cadena = input("Ingrese una cadena: ")

cifrada = cadena[::2] + cadena[1::2] #implica que se toma primero los caracteres de las posiciones pares y luego los de las posiciones impares
print("Cadena cifrada:", cifrada)

original = ""# Crea una cadena vacía donde se reconstruirá la cadena original.

for caracteres in range(0, len(cadena), 2): #esto para que se recorra la cadena de dos en dos, ya que se van a ir agregando los caracteres de las posiciones pares e impares
    original += cifrada[caracteres//2] #Agrega a la cadena original el carácter que corresponde a la posición par de la cadena cifrada. i//2 permite obtener su posición correcta.
    if caracteres+1 < len(cadena):
        original += cifrada[(len(cadena)+1)//2 + caracteres//2]#quiere decir que se va a ir agregando los caracteres de las posiciones impares de la cadena cifrada a la cadena 

print("Cadena original:", original)

#(len(cadena)+1)//2 calcula dónde comienza la parte de los caracteres impares dentro de la cadena cifrada, mientras que i//2 permite avanzar por esa parte.

# Martu: Muy bien!!