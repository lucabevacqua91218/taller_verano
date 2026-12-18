#ejercicio 7: Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual.

lista=[3,5,7,11,13,17,19]
primer_elemento=lista[0]
lista.append(primer_elemento)
del lista[0]
print(lista)

#solucion del ejercicio :D

# Martu: Muy bien!!! TODO: Investigá cómo se puede resolver este ejercicio usando el método .pop() :)

# lista = [4, 8, 3, 2, 7, 5]

# if len(lista) > 1:
#     primero = lista.pop(0) 
#    lista.append(primero) # BUG: Esta línea tiene una indentación incorrecta... (ejecutar esto da error)

# print(lista)

# Martu: Excelente la parte lógica, revisar la sintaxis...