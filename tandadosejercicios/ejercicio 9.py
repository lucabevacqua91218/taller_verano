#ejercicio 9: Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.

palabra = str(input("Ingrese una palabra:")) #permite al usuario ingresar una palabra

if " " in palabra:#establece que la informacion ingresada no debe contener espacios que puedan afectar la longitud de la palabra
    print("Colocar un espacio en blanco no es válido")

else:
    print("La palabra ingresada es:", palabra)
    
if len(palabra) >= 6:#establece que para que la palabra sea valida su longitud debe ser mayor o igual a 6 caracteres
    print("Longitud válida")

else:#si la palabra no cumple con la condicion de longitud, se imprime el siguiente mensaje
     print("la palabra no es válida ya que posee menos de 6 caracteres alfanuméricos")

#ahora si esta ready profe martu :D

# Martu: Genial!! Me vas a matar, pero yo sólo ejecutaría el segundo bloque condicional si la cadena ingresada no contiene espacios... La
# lógica está bien, pero es un detalle que le da un poco más de sentido a la resolución!! :)
# Este cambio que propongo, evitaría salidas como esta:
"""
Ingrese una palabra:hola q
Colocar un espacio en blanco no es válido
Longitud válida
"""