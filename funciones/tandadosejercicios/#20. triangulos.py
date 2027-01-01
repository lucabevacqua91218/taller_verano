#20. Clasificación de triángulos

#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#- No forman un triángulo válido.
#- Forman un triángulo equilátero.
##- Forman un triángulo escaleno.
#Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

print("Bienvenido al menu de tipos de triángulo")
lado_A=int(input("ingrese el valor del primer lado:"))
lado_B=int(input("ingrese el valor del segundo lado:"))
lado_C=int(input("ingrese el valor del tercer lado"))
triangulo=""
while triangulo=="":
    if lado_A<=0 or lado_B<=0 or lado_C<=0 or lado_A+lado_B<=lado_C or lado_A+lado_C<=lado_B or lado_B+lado_C<=lado_A:
        triangulo="No válido"
        print("Los valores ingresados no forman un triángulo válido")
    else:
        if lado_A==lado_B and lado_A==lado_C and lado_C==lado_B:
            triangulo="Equilátero"
            print("El triángulo ABC es equilátero")
        elif lado_A!=lado_B and lado_A!=lado_C and lado_B!=lado_C:
            triangulo="Escaleno"
            print("El triángulo ABC es escaleno")
        else:
            triangulo="Isósceles"
            print("El triángulo ABC es isósceles")

# Martu: Muy bien!! También, podrías simplificar un poco el ejercicio usando conjuntos :)


lado_A = int(input("Ingrese un valor para el primer lado: "))
lado_B = int(input("Ingrese un valor para el segundo lado: "))
lado_C = int(input("Ingrese un valor para el tercer lado: "))

triangulo = ""

while triangulo == "":
    if lado_A <= 0 or lado_B <= 0 or lado_C <= 0 or lado_A + lado_B <= lado_C or lado_A + lado_C <= lado_B or lado_B + lado_C <= lado_A:
        triangulo = "No válido"
        print("Los valores ingresados no forman un triángulo válido")

    else:
        lados = set([lado_A, lado_B, lado_C]) # Creamos un conjunto (set) con los tres lados del triángulo, eliminando automáticamente los valores repetidos.

        if len(lados) == 1: #Si el conjunto tiene 1 elemento, significa que los tres lados son iguales.
            triangulo = "Equilátero"

        elif len(lados) == 2:#si contiene dos elementos significa que hay uno distinto
            triangulo = "Isósceles"

        else: #con un else hacemos que por descarte el otro sea escaleno
            triangulo = "Escaleno"

        print("El triángulo es", triangulo)


        #agrego mi solución con conjuntos usando el set

# Martu: Excelente!! Si quisieras, también podrías simplificar un poco el if del triángulo válido... :)