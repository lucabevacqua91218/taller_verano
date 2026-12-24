#17. Diferencias entre mediciones

#Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga las diferencias entre cada medición y la anterior.
#Ejemplo:
#[100, 85, 70, 75, 50]
#Resultado:
#[-15, -15, 5, -25]

mediciones=[100, 85, 70, 75, 50]
nueva=[]
for i in range(1, len(mediciones)): #se define el rango desde el 1 ya que buscamos restar el elemento anterior
    diferencia = mediciones[i]-mediciones[i-1] #i es el valor impar,y restando uno tenemos el valor anterior
    nueva.append(diferencia) #agregamos a nueva usando append
print(nueva)

# Martu: Muy bien!!