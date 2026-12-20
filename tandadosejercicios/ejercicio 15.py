#ejercicio 15: . Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas (x, y) y cuyos valores indican el contenido de cada posición.
#mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}

#Dada la posición actual del robot y un desplazamiento (dx, dy):
#- Calcular las coordenadas de destino.
#- Indicar si el destino pertenece a la zona explorada.
#- Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no contener un obstáculo).
#El programa debe funcionar también cuando el destino no existe en el diccionario, sin generar un error.


mapa = {(0, 0): "libre", (1, 0): "obstaculo", (2, 0): "libre", (0, 1): "victima", (1, 1): "libre"} # Creamos un diccionario donde las claves son tuplas (coordenadas) y los valores representan lo que hay en cada posición.

x = 0 # Guardamos la coordenada x actual del robot.
y = 0 # Guardamos la coordenada y actual del robot.

dx = int(input("Ingrese desplazamiento en x: ")) # input() solicita un dato al usuario e int() convierte ese dato de texto a número entero.
dy = int(input("Ingrese desplazamiento en y: ")) # Solicitamos el desplazamiento vertical y lo convertimos a entero.

destino = (x + dx, y + dy) # Sumamos las coordenadas actuales con los desplazamientos y creamos una tupla con el destino.

print("Coordenadas de destino:", destino) # print() muestra en pantalla las coordenadas calculadas.

if destino in mapa: # El operador in comprueba si la tupla destino existe entre las claves del diccionario mapa.
    print("El destino pertenece a la zona explorada") # Mostramos que la posición está registrada.

    if mapa[destino] != "obstaculo": # mapa[destino] accede al valor asociado a esa clave y != comprueba que sea diferente de "obstaculo".
        print("Es posible desplazarse hasta allí") # Si no hay obstáculo, el robot puede avanzar.
    else: # Se ejecuta cuando el valor de la posición es "obstaculo".
        print("No es posible desplazarse: hay un obstáculo") # Informamos que el robot no puede avanzar.

else: # Se ejecuta cuando destino no existe entre las claves del diccionario.
    print("El destino no pertenece a la zona explorada") # Informamos que esa posición no está registrada.
    print("No es posible desplazarse hasta allí") # El robot no puede avanzar hacia una posición desconocida.

    #feelings: me costó un toque pensar la logica de este :/

# Martu: Muy bien la resolución! Cuando es difícil pensar la lógica de un problema, te recomiendo que, primero, enteindas qué es lo que te pide resolver
# el problema planteado. Después, pensá en los distintos subproblemas que tenés que resolver para poder llegar a la solución final. Por último,
# planteá en lenguaje natural el paso a paso de cómo resolver cada subproblema. Una buena manera de hacer este método, y de ir aclarando la mente,
# es documentar todo este proceso en un cuaderno; esta es la manera en la que yo encaro los problemas complejos :).