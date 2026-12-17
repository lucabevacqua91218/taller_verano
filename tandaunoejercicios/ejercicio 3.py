lista=[4,8,3,2,7,5]
print(lista)
elemento = int(input("Ingrese elemento de la lista: "))

if elemento not in lista:
    print("El elemento no fue encontrado en la lista.")
else:
    print("Elemento válido")
    ubicacion=lista.index(elemento)
    print("la lista desde el elemento insertado es", lista[ubicacion::])
    
# trabajito con condicionales listo :D

# Martu: Excelente!!