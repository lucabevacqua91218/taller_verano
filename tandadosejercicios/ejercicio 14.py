#ejercicio 14: Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#- Cuántas personas distintas participaron en total.
#- Cuántas participaron en ambas competencias.
#- Cuántas participaron en una sola competencia.
#Ejemplo:
#soccer = ["Ana", "Juan", "Pedro", "Ana"]
#rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
#Resultado: 5 en total, 2 en ambas y 3 en una sola.
OMA=["bachi", "more", "juan cruz", "luca"] #definimos los participantes de la competencia OMA
OAF=["sofi", "mateo", "jose", "luca", "isma"] #definimos los participantes de la competencia OAF

total_participantes = set(OMA + OAF) #usamos set para eliminar los nombres repetidos y obtener el total
print("Cantidad de personas distintas que participaron en total:", len(total_participantes)) #se usan len() para contar la cantidad de elementos en el set

participantes_en_ambas=set(OMA).intersection(set(OAF)) #usamos intersection para obtener los nombres que están en ambas listas
print("Cantidad de personas que participaron en ambas competencias:", len(participantes_en_ambas))

participantes_en_una_sola=set(OMA).symmetric_difference(set(OAF)) #usamos symmetric_difference para obtener los nombres que están en una sola lista y no en ambas
print("Cantidad de personas que participaron en una sola competencia:", len(participantes_en_una_sola))


#feelings: me parecio re util la funcion set(), tiene aura

# Martu: Muy bien resuelto! Los conjuntos son útiles para este tipo de problemas, tienen varias operaciones ya automatizadas. Aunque en realidad, 
# no son muy frecuentes en la práctica.