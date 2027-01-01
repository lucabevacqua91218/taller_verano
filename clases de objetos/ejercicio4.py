# Crear la clase RobotLucha, que representa a un robot que puede luchar.
# Tiene dos atributos:
# - fuerza: un valor entre 1 y 10.
# - vivo: puede ser True o False y comienza en True.
#
# Crear el constructor que recibe la fuerza inicial del robot.
#
# Crear un método agregarFuerza(valor), que aumenta la fuerza del robot
# según el valor recibido, sin permitir que supere 10.
#
# Crear un método de instancia luchar(otroRobot), que recibe otro robot
# y determina si el robot que ejecuta el método gana o pierde.
# Debe devolver True si gana y False si pierde.
#
# Al luchar, el robot que ejecuta el método disminuye su fuerza
# en la cantidad de fuerza que tenía el otro robot.
#
# El robot que pierde debe cambiar su atributo vivo a False.



class Robot_Lucha:
    def __init__ (self,fuerza,vivo): # NOTE (Martu): El parámetro vivo no es necesario, siempre empieza en True.
        self.fuerza=fuerza
        self.vivo=True
    def agregar_fuerza(self,valor):
        self.fuerza=self.fuerza+valor
        if self.fuerza>10:
            self.fuerza=10
    def luchar(self,otroRobot):
        if self.fuerza>otroRobot.fuerza:
            self.fuerza=self.fuerza-otroRobot.fuerza
            otroRobot.vivo=False
            print("El robot fue vencedor:")
            return True
        else:
            otroRobot.fuerza=otroRobot.fuerza-self.fuerza # Martu: No hace falta, el enunciado solo pide disminuir 
                                                            # la fuerza del robot que inicia la lucha (no hace falta que borres la línea).
            otroRobot.vivo=True
            print("El robot fue vencedor:")
            return False

r1 = Robot_Lucha(6,True)  # Crea el primer robot con fuerza 8.
r2 = Robot_Lucha(8,True)  # Crea el segundo robot con fuerza 6.

print(r1.fuerza)  # Muestra la fuerza del primer robot: 8.
print(r2.fuerza)  # Muestra la fuerza del segundo robot: 6.

print(r1.luchar(r2))  # El primer robot gana y devuelve True.

print(r1.fuerza)  # Muestra la fuerza restante del primer robot: 2.
print(r2.vivo)  # Muestra False porque el segundo robot perdió.

# Martu: Excelente! Lo único que te quedaría por corregir es cambiar el estado de vivo del robot que pierde en la función luchar! :)