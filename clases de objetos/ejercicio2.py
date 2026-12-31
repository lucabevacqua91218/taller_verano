class Perro:
    def __init__(self, color, nombre, raza,edad=0):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.hambre=3

    def imprimir(self):
        print("Color:", self.color)
        print("Nombre:", self.nombre)
        print("Raza:", self.raza)
        print("Edad:", self.edad)
        print("Hambre:",self.hambre)

    def felizCumple(self):
        self.edad += 1
    def alimentarse(self,comida):
        self.hambre=self.hambre-comida
        if self.hambre < 0:
            self.hambre = 0

        if self.hambre == 0:
            print("Estoy lleno!")

perro1 = Perro("marron", "firulais", "callejero")
perro2 = Perro("blanco", "oto", "husky")
perro3 = Perro("negro", "jarvis", "rottweiler")
perro4 = Perro("blanco con manchas", "toto", "dalmata")

perro1.alimentarse(1)
perro1.alimentarse(1)
print(perro1.hambre)
