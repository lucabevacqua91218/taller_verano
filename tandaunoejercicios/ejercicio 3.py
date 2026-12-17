lista=[4,8,3,2,7,5]
print(lista)
elemento = int(input("Ingrese elemento de la lista: "))
ubicacion=lista.index(elemento)
print("la lista desde el elemento insertado es", lista[ubicacion::])

# Martu: Muy bien resuelto!! Si querés ir un poco más allá, te recomiendo que investigues un poco de condicionales y hagas que, en caso de que el usuario 
# ingrese un elemento que no está dentro de la lista, se le muestre un mensaje de que el elemento no fue encontrado en lugar de que el programa falle (de error).