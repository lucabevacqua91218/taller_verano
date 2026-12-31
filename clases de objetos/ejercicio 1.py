#Crear la clase Perro, con los atributos color, nombre, edad, raza. Crear el constructor que recibe color, nombre y raza. 
# La edad por defecto es 0. Crear un método que imprima todos los atributos. Crear un método de instancia felizCumple, 
# que aumenta la edad en 1.

class Perro:
    def __init__(self, col, nom, raz):
        self.color = col
        self.nombre = nom
        self.raza = raz
        self.edad = 0

    def imprimir(self):
        print("Color:", self.color)
        print("Nombre:", self.nombre)
        print("Raza:", self.raza)
        print("Edad:", self.edad)

    def felizCumple(self):
        self.edad += 1


perro1 = Perro("marron", "firulais", "callejero")
perro2 = Perro("blanco", "oto", "husky")
perro3 = Perro("negro", "jarvis", "rottweiler")
perro4 = Perro("blanco con manchas", "toto", "dalmata")

perro3.felizCumple()
perro3.felizCumple()
perro3.imprimir()

# Martu: Excelente!