#crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. Crear un método que calcule el área. Crear un método que calcule el perímetro.

import math

class circulo:
    def __init__(self,radio):
        self.radio=radio
        print(radio)

    def calcular_area(self):
        radio=self.radio
        area=math.pi* radio**2
        print("La superficie para el radio",radio,"es:",area)

    def calcular_circunferencia(self):
        radio=self.radio
        circunferencia=2*math.pi*radio
        print("El perimetro para el radio",radio,"es:",circunferencia)

radio1=circulo(5)
radio2=circulo(3)
radio3=circulo(7)

radio1.calcular_area()
radio1.calcular_circunferencia()

radio2.calcular_area()
radio2.calcular_circunferencia()

radio3.calcular_area()
radio3.calcular_circunferencia()