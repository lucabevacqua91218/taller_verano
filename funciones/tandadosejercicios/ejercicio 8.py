#ejercicio 8: Dado un número entero, indicar cuál de sus dígitos es el mayor.

numero_entero = 1054 #asignamos un valor a la variable numero_entero
mayor= 0 #asignamos un valor 0 a la variable para almacenear el mayor digito posible (si tuviera otro valor pueden haber problemas al haber digitos menores)

while numero_entero > 0: 
    ultimo = numero_entero % 10 #obtenemos el último dígito del número entero

    if ultimo > mayor:  #si ultimo es mayor que mayor, entonces mayor pasa a ser igual a ultimo
        mayor = ultimo

    numero_entero = numero_entero // 10 #sirve para eliminar el último dígito del número entero, ya que al dividirlo entre 10 y tomar la parte entera, se descarta el último dígito.

print("El dígito mayor es:", mayor)

# Martu: Excelente!! TODO: ¿Se te ocurre alguna manera de resolver este ejercicio sin usar bucles?

numero_entero = 105499

cadena = str(numero_entero)

mayor = max(cadena)

print("El dígito mayor es:", mayor)

#forma alternativa de resolver si blucles (me complique laexistencia en la otra solucion :D)

# Martu: Excelente!! La primera solución era correcta, pero un poco enroscada, esta segunda es más sencilla... :)