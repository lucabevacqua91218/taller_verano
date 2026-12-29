#funciones 7: Dado un número M y una lista con varios diccionarios de la forma {"prod": "manzana", "pre":5.5}, devolver una lista con los M productos más caros. 2, 
productos_super=[{"prod":"gaseosa", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300},{"prod":"pan", "pre": 130}, {"prod":"salmon", "pre": 350}]
#como hay 6 diccionarios dentro de la lista M debe ser menor o igual a 6
M=int(input("ingrese la cantidad de elementos que quiere ordenar del mas caro:"))

if M>len(productos_super):
    print("se estan excediendo la ccantidad de elementos disponibles")
def precios_despensa(mercancia):
    copia = mercancia.copy() #copiamos la lista para hacer cambios en el orden
    copia.sort(key=precio, reverse=True) #con sort se ordena la copia, #key indica q se ordena por el precio
    #reverse true ordena de mayor a menor y sirvepara otras cosas como q tmb
    #sirve para ordenar cualquier lista de mayor a menor o en orden inverso

    resultado = copia[:M] #selecciona desde el principio hasta M
    print(resultado)

def precio(prod): #usamos esta función auxiliar que creamos para que sort() sepa qué tiene que comparar
    return prod["pre"]

#necesitamos otra funcion pq Python, cuando usa sort(), no sabe automáticamente qué dato de un diccionario se busca ordenar.

precios_despensa(productos_super)

#aca use sort pero m di cuenta despues q sorted me facilitaba la existencia






M = int(input("Ingrese la cantidad de productos más caros:"))  # Convierte el dato ingresado a un número entero.

def obtener_precio(producto):  # Define una función que recibe un diccionario de producto.
    return producto["pre"]  # Devuelve el precio asociado a la clave "pre".

def ordenar_precios_mercancia(mercancia):  # Define una función que recibe la lista de productos.
    mercancia_ord = sorted(mercancia, key=obtener_precio, reverse=True)  # sorted() crea una nueva lista ordenada por precio. key indica qué dato usar para ordenar y reverse=True ordena de mayor a menor.
    resultado = mercancia_ord[:M]  # El slicing [:M] selecciona los primeros M productos de la lista.
    return resultado  # Devuelve la lista con los M productos más caros.

if M > len(productos_super):  # len() obtiene la cantidad de elementos de la lista y verifica si M la supera.
    print("Se excede la cantidad de elementos disponibles")  # Muestra un mensaje de error.
else:
    precios_ordenados = ordenar_precios_mercancia(productos_super)  # Llama a la función y guarda el resultado.
    print(precios_ordenados)  # Muestra los productos más caros.

# Martu: ambas soluciones están excelentes! Me gusta más la segunda solución, ya que evita modificar el valor pasado por referencia.
# Gonzalo: si tenés dos soluciones, ahora que los códigos se van a poner más largos, tal vez conviene tener funciones 7 y 7bis, para que no se mezclen los códigos y sea más fácil de leer. Pero ambas soluciones están muy bien!