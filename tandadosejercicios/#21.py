#21. Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho. Un obstáculo se considera cercano cuando está a menos de 20 cm.

#Generar aleatoriamente para cada sensor un nro entre 1 y 40 (frontal, izquierdo, derecho).
#Determinar qué acción debe realizar el robot según las siguientes reglas:
#- Si no tiene un obstáculo cercano adelante, avanzar.
#- Si tiene un obstáculo adelante y ambos lados tienen obstáculo, retroceder.
#- Si tiene un obstáculo adelante y ambos lados están libres, girar hacia el lado que tenga mayor distancia. En caso de empate, girar a la derecha.
#- Si tiene un obstáculo adelante y sólo uno de los lados está libre, girar hacia ese lado.
#Ejemplo: frontal = 10 cm, izquierdo = 35 cm, derecho = 60 cm.

#Resultado: "Girar a la derecha".

#Esta acción se debe repetir 20 veces (que genere los nros aleatorios y que luego imprima hacia dónde va).


import random  # Importamos la librería random para generar números aleatorios.

for _ in range(20):  # Repetimos todo el proceso 20 veces.

    sensor_frontal = random.randint(1, 40)  # Generamos un número aleatorio para el sensor
    sensor_izquierdo = random.randint(1, 40)
    sensor_derecho = random.randint(1,  40)

    obstaculo_frontal = sensor_frontal < 20  
    obstaculo_izquierdo = sensor_izquierdo < 20
    obstaculo_derecho = sensor_derecho < 20 

    if not obstaculo_frontal:  # Si NO hay un obstáculo adelante (False), se cumple esta condición.
        accion = "Avanzar" 

    elif obstaculo_izquierdo and obstaculo_derecho and obstaculo_frontal:  # Si hay obstáculos en los tres sensores.
        accion = "Retroceder"

    elif obstaculo_frontal and not obstaculo_izquierdo and not obstaculo_derecho:  # Si hay obstáculo adelante, pero los dos lados están libres.
        if sensor_izquierdo > sensor_derecho:  # Comparamos las distancias para saber qué lado tiene más espacio.
            accion = "Girar a la izquierda"  
        else:  # Si la distancia derecha es mayor o igual a la izquierda.
            accion = "Girar a la derecha"

    elif obstaculo_frontal and obstaculo_derecho and not obstaculo_izquierdo:  # Si hay obstáculo adelante y a la derecha, pero no a la izquierda.
        accion = "Girar a la izquierda"

    elif obstaculo_frontal and obstaculo_izquierdo and not obstaculo_derecho:  # Si hay obstáculo adelante y a la izquierda, pero no a la derecha.
        accion = "Girar a la derecha"  

    print(f"Frontal: {sensor_frontal} cm, Izquierdo: {sensor_izquierdo} cm, Derecho: {sensor_derecho} cm -> {accion}")
      
      # f"..." permite insertar variables dentro de un texto; {sensor_frontal}, {sensor_izquierdo} y {sensor_derecho} muestran las distancias de cada sensor
      # {accion} muestra la decisión que tomó el robot.

# Martu: Impecable!!