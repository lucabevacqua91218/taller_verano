# 7. Círculos en el mapa
#
# Crear la clase Circulo, que representa una zona peligrosa
# en el mapa de un robot de rescate.
#
# La clase tiene tres atributos:
# - x: posición horizontal del centro.
# - y: posición vertical del centro.
# - radio: tamaño del círculo.
#
# a) Crear el constructor __init__(), que recibe x, y y radio
#    y guarda esos valores como atributos de instancia.
#
# b) Crear los métodos:
#    - area(): calcula y devuelve el área del círculo.
#    - perimetro(): calcula y devuelve el perímetro del círculo.
#
# c) Crear el método escalar(factor), que multiplica el radio
#    por el factor recibido.
#
# d) Crear el método distancia(x, y), que calcula y devuelve
#    la distancia entre el centro del círculo y un punto.
#    Se utiliza la raíz cuadrada de las diferencias al cuadrado.
#
# e) Crear el método contienePunto(x, y), que devuelve True
#    si el punto está dentro del círculo o sobre su borde.
#    En caso contrario, devuelve False.
#
# f) Crear el método relacion(otroCirculo), que compara
#    dos círculos según la distancia entre sus centros:
#    - "separados": si la distancia es mayor que la suma
#      de sus radios.
#    - "uno dentro del otro": si la distancia es menor o igual
#      a la diferencia entre el radio mayor y el menor.
#    - "se tocan": en cualquier otro caso.
#
# g) Fuera de la clase, crear la función esSeguro(x, y, zonas),
#    que recibe un punto y una lista de círculos.
#    Devuelve True si el punto no está dentro de ningún círculo.
#
# h) Fuera de la clase, crear la función caminoSeguro(puntos, zonas),
#    que recibe una lista de puntos (tuplas x, y) y una lista
#    de círculos.
#    Devuelve el primer punto peligroso del camino.
#    Si todos los puntos son seguros, devuelve None.




import math

# 7. Círculos en el mapa

class Circulo:

    # a) Constructor
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio

    # b) Calcular el área
    def area(self):
        area = math.pi * self.radio**2
        return round(area, 2)

    # b) Calcular el perímetro
    def perimetro(self):
        circunferencia = 2 * math.pi * self.radio
        return round(circunferencia, 2)

    # c) Multiplicar el radio por un factor
    def escalar(self, factor):
        self.radio *= factor

    # d) Calcular la distancia entre el centro y un punto
    def distancia(self, x, y):
        # Restamos las coordenadas, elevamos las diferencias al cuadrado,
        # las sumamos y calculamos la raíz cuadrada.
        distancia = math.sqrt((x - self.x)**2 + (y - self.y)**2)
        return distancia

    # e) Comprobar si un punto está dentro del círculo
    def contienePunto(self, x, y):
        # Si la distancia es menor o igual al radio,
        # el punto está dentro del círculo o justo en el borde.
        distancia = self.distancia(x, y)

        if distancia <= self.radio:
            return True
        else:
            return False

    # f) Comparar la relación entre dos círculos
    def relacion(self, otroCirculo):

        # Calculamos la distancia entre los centros de ambos círculos.
        distancia = self.distancia(otroCirculo.x, otroCirculo.y)

        if distancia > self.radio + otroCirculo.radio:
            return "separados"

        elif distancia <= abs(self.radio - otroCirculo.radio):
            return "uno dentro del otro"

        else:
            return "se tocan"


# g) Comprobar si un punto es seguro
def esSeguro(x, y, zonas):

    # Recorremos todos los círculos de la lista.
    for circulo in zonas:

        if circulo.contienePunto(x, y):
            return False

    return True


# h) Encontrar el primer punto peligroso del camino
def caminoSeguro(puntos, zonas):

    for punto in puntos:

        x = punto[0]
        y = punto[1]

        if not esSeguro(x, y, zonas):
            return punto

    return None


# Crear algunos círculos
circulo1 = Circulo(0, 0, 5)
circulo2 = Circulo(10, 0, 3)

# Probar los métodos
print("Área:", circulo1.area())
print("Perímetro:", circulo1.perimetro())

print("Distancia:", circulo1.distancia(3, 4))

print("¿Contiene el punto?:", circulo1.contienePunto(3, 4))

print("Relación:", circulo1.relacion(circulo2))


# Crear una lista de zonas peligrosas
zonas = [circulo1, circulo2]

# Comprobar si un punto es seguro
print("¿Es seguro?:", esSeguro(20, 20, zonas))

# Crear un camino con distintos puntos
puntos = [(20, 20), (15, 10), (2, 2), (30, 30)]

# Buscar el primer punto peligroso
print("Primer punto peligroso:", caminoSeguro(puntos, zonas))

# Gonzalo: Perfecto!!!!