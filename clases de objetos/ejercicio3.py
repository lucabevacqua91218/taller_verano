#crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. Crear un método que calcule el área. Crear un método que calcule el perímetro.

import math

class circulo: # NOTE (Martu): Las clases SIEMPRE deben empezar con mayúscula! :)
    def __init__(self,radio):
        self.radio=radio
        print(radio)

    def calcular_area(self):
        area=math.pi* self.radio**2
        print("La superficie para el radio",self.radio,"es:",round(area,2))

    def calcular_circunferencia(self):
        circunferencia=2*math.pi*self.radio
        print("El perimetro para el radio",self.radio,"es:",round(circunferencia,2))

radio1=circulo(5)
radio2=circulo(3)
radio3=circulo(7)

radio1.calcular_area()
radio1.calcular_circunferencia()

radio2.calcular_area()
radio2.calcular_circunferencia()

radio3.calcular_area()
radio3.calcular_circunferencia()

# Martu: Está muy bien!! Tené cuidado con la sintaxis y revisá los comentarios. Como sonejo final, podrías reondear 
# el resultado de las operaciones para que se vea más prolijo.