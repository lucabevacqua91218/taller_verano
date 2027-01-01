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
    def __init__(self, fuerza):
        self.fuerza = fuerza
        self.vivo = True

    def agregar_fuerza(self, valor):
        self.fuerza = self.fuerza + valor
        if self.fuerza > 10:
            self.fuerza = 10

    def luchar(self, otroRobot):
        if self.fuerza > otroRobot.fuerza:
            self.fuerza = self.fuerza - otroRobot.fuerza
            otroRobot.vivo = False
            print("El robot fue vencedor:") #Gonzalo: no imprimir cosas dentro de los métodos. Devolver valores (como el True en este caso)
            return True
        else:
            self.vivo = False
            print("El otro robot fue vencedor:") #Gonzalo: Idem comentario anterior. BUG ¿Cómo queda la fuerza del otro robot?
            return False


r1 = Robot_Lucha(6)
r2 = Robot_Lucha(8)

print(r1.fuerza)
print(r2.fuerza)

print(r1.luchar(r2))

print(r1.fuerza)
print(r2.vivo)



#ejercciios corregidos profe martu :p
# Gonzalo: TODO ver los comentarios y corregir. 