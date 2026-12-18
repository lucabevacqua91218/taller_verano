#ejercicio 9: Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.

palabra = str(input("Ingrese una palabra:")) #permite al usuario ingresar una palabra
if len(palabra) >= 6:#establece que para que la palabra sea valida su longitud debe ser mayor o igual a 6 caracteres
    print("Longitud válida")

else:#si la palabra no cumple con la condicion de longitud, se imprime el siguiente mensaje
     print("la palabra no es válida ya que posee menos de 6 caracteres alfanuméricos")

if " " in palabra:#establece que la informacion ingresada no debe contener espacios que puedan afectar la longitud de la palabra
    print("Colocar un espacio en blanco no es válido")

# Martu: Muy bien!! Igualmente, te recomiendo que primero que todo verifiques si la palabra contiene espacios antes de evaluar su longitud,
# ya que, como vos bien indicaste, no es válido hacer la verificación de longitud si la palabra contiene espacios.