#crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. Crear un método que calcule el área. Crear un método que calcule el perímetro.

import math

class circulo: # NOTE (Martu): Las clases SIEMPRE deben empezar con mayúscula! :)
    def __init__(self,radio):
        self.radio=radio
        print(radio) # NO IMPRIMIR COSAS DENTRO DE LOS METODOS! DEVOLVER VALORES E IMPRIMIRLOS DESDE AFUERA.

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

# el resultado de las operaciones para que se vea más prolijo.
# Gonzalo: TODO modificar el código para que los métodos devuelvan los valores y no hagan print. Luego hacer print desde afuera, desde el programa principal en este caso. 