#ejercicio 9: Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.

palabra = str(input("Ingrese una palabra:"))

if " " in palabra:
    print("Colocar un espacio en blanco no es válido")

else:
    print("La palabra ingresada es:", palabra)

    if len(palabra) >= 6:
        print("Longitud válida")
    else:
          print("La palabra no es válida ya que posee menos de 6 caracteres")

#ahi lo ize komo me zujeria profe :P

# Martu: Excelente!