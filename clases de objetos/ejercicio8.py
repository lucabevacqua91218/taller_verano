# 8. Torneo de robots
#
# Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"),
# fuerza (valor entre 1 y 10), vivo (arranca en True) y victorias (arranca en 0).
#
# a) Crear estos atributos decidiendo si son de clase o de instancia:
# - fuerzaMaxima, con valor 10.
# - bonus, con valor 3.
# - ventajas, con el diccionario {"fuego": "planta", "planta": "agua", "agua": "fuego"}.
#   Significa que fuego le gana a planta, planta le gana a agua y agua le gana a fuego.
#
# b) Crear el constructor, que recibe nombre, tipo y fuerza.
#    Si la fuerza es menor a 1, queda en 1. Si supera la máxima, queda en la máxima.
#
# c) Crear el método agregarFuerza(valor), que aumenta la fuerza sin superar la máxima.
#    Si el robot no está vivo, no hace nada.
#
# d) Crear el método poder(otroRobot), que devuelve la fuerza con la que pelea contra ese rival:
#    su fuerza, más el bonus si su tipo le gana al tipo del otro.
#
# e) Crear el método luchar(otroRobot), que devuelve el robot ganador, con estas reglas:
#    Si alguno de los dos no está vivo, o si es el mismo robot, no hay pelea:
#    devuelve None y no cambia nada.
#
#    Gana el que tiene más poder. Al ganador se le resta de su fuerza el poder del perdedor
#    (pero nunca baja de 1) y suma una victoria. El perdedor deja de estar vivo.
#
#    Si tienen el mismo poder, los dos dejan de estar vivos y devuelve None.
#
# f) Fuera de la clase, crear la función torneo(robots), que recibe una lista de robots.
#    El primero pelea con el segundo, el que gana pelea con el tercero, y así sucesivamente.
#    Después de cada pelea, el ganador recupera 4 de fuerza.
#    Si hay empate, el siguiente robot de la lista ocupa el lugar vacío y espera rival.
#    Devuelve el campeón, o None si no quedó ninguno.
#
# Para pensar:
# Si después de crear los robots escribo RobotLucha.fuerzaMaxima=20,
# ¿qué robots cambian? ¿Y si escribo r1.fuerzaMaxima=20? 

class RobotLucha:
    fuerzaMaxima=10
    bonus=3
    ventajas={"fuego": "planta", "planta": "agua", "agua": "fuego"}

    def __init__(self,nombre,tipo,fuerza):
        self.nombre=nombre
        self.tipo=tipo
        self.fuerza=fuerza
        self.vivo=True
        self.victorias=0
        if fuerza<1:
            self.fuerza=1
        elif fuerza > RobotLucha.fuerzaMaxima:
            self.fuerza = RobotLucha.fuerzaMaxima

    def agregarFuerza(self,valor):
        if self.vivo==True:
            self.fuerza = min(self.fuerza + valor, self.fuerzaMaxima)  # Suma fuerza sin superar el máximo.

    def poder(self, otroRobot):
        poder = self.fuerza

        if self.ventajas[self.tipo] == otroRobot.tipo:
            poder += self.bonus

        return poder

    def luchar(self,otroRobot):
        if not self.vivo or not otroRobot.vivo or self==otroRobot:
            return None
        poder1 = self.poder(otroRobot) # el contrincante está entre parentesis ya que estamos llamando a un método y le estamos pasando otro robot como argumento.
        poder2 = otroRobot.poder(self)

        if poder1 > poder2:
            otroRobot.vivo=False
            self.fuerza = max(1, self.fuerza - poder2)
            self.victorias += 1
            return self
        elif poder2 > poder1:
            self.vivo=False
            otroRobot.fuerza = max(1, otroRobot.fuerza - poder1) #devuelve el valor final pero se establece que no puede ser menor a uno la fuerza
            otroRobot.victorias += 1
            return otroRobot
        else:
            self.vivo=False
            otroRobot.vivo=False
            return None

def torneo(robots):
    if not robots:
        return None
    campeon=robots[0]
 
    for robot in robots[1:]:
           if campeon is None:
                campeon=robot
           else:
                campeon=campeon.luchar(robot)
                if campeon is not None:
                    campeon.agregarFuerza(4)
    return campeon

r1 = RobotLucha("Jarvis", "fuego", 8)
r2 = RobotLucha("Atlas", "planta", 7)
r3 = RobotLucha("Bachi", "agua", 9)
r4 = RobotLucha("Magneto", "fuego", 6)

robots = [r1, r2, r3, r4]
campeon = torneo(robots)
print("El campeón es:", campeon.nombre if campeon else "Ninguno")

# Gonzalo: brillante!!!