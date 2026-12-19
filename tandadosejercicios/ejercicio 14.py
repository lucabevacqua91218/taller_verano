#ejercicio 14: Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#- Cuántas personas distintas participaron en total.
#- Cuántas participaron en ambas competencias.
#- Cuántas participaron en una sola competencia.
#Ejemplo:
#soccer = ["Ana", "Juan", "Pedro", "Ana"]
#rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
#Resultado: 5 en total, 2 en ambas y 3 en una sola.
OMA=["bachi", "sofi", "more", "juan cruz", "luca"]
OAF=["sofi", "mateo", "jose", "luca", "isma"]

total_participantes = set(OMA + OAF)
print("Cantidad de personas distintas que participaron en total:", len(total_participantes))

participantes_en_ambas=set(OMA).intersection(set(OAF))
print("Cantidad de personas que participaron en ambas competencias:", len(participantes_en_ambas))

participantes_en_una_sola=set(OMA).symmetric_difference(set(OAF))
print("Cantidad de personas que participaron en una sola competencia:", len(participantes_en_una_sola))