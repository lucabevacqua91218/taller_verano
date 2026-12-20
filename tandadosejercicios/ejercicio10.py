#Dado un número entero, imprimir la cantidad de ceros que hay al final del número. 

numero = int(input("Ingrese un número entero: "))
contador=0
if numero % 10 !=0: # Comprueba si el resto de dividir el número por 10 es distinto de 0, es decir, si no termina en cero.
    print("el número insertado no termina en cero")

while numero % 10==0:
    contador +=1
    numero=numero//10 # Divide el número por 10 eliminando el último dígito (el cero final).

print("cantidad de ceros final:",contador)

#para resolver esto se me  usar el concepto de modulo aritmetico ya que cualquier numero terminado en cero es divisible por 10 
#esto significa que al dar un resto cero podemos repetir este proceso de dividir entre diez hasta que el resto sea distinto de cero
#ademas de ir gradualmente removiendo las ultimas cifras

# Martu: Impecable! Si quisieras, también podrías resolver este ejercicio usando un bucle for que, por lo menos a mí, me resulta más intuitivo!
