lista=[4,8,3,2,7,5]
print(lista)
elemento = int(input("Ingrese elemento de la lista: "))
ubicacion=lista.index(elemento)
print("la lista desde el elemento insertado es", lista[ubicacion::])