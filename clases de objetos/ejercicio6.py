# Continuar con la clase Perro del ejercicio 5, pero crearla en otro archivo.
#
# a) Agregar dos atributos de instancia:
# - hambre: comienza en 3 y debe mantenerse entre 0 y 5.
# - energia: comienza en 5 y debe mantenerse entre 0 y 5.
#
# b) Crear el método alimentar(cantidad):
# - Disminuye el hambre según la cantidad recibida.
# - Devuelve la comida que sobró.
# - Si el hambre llega a 0, imprime el nombre del perro y "Estoy lleno!".
#
# c) Crear el método puedeJugar():
# - Devuelve True si tiene al menos 2 de energía y su hambre es menor a 5.
# - En caso contrario, devuelve False.
#
# d) Crear el método jugar(otroPerro):
# - Recibe otro perro como parámetro.
# - Si ambos pueden jugar y no son el mismo perro:
#   - Cada uno pierde 2 de energía.
#   - Cada uno suma 1 de hambre.
#   - Devuelve True.
# - Si alguno no puede jugar o es el mismo perro, no modifica nada y devuelve False.
#
# e) Crear el método dormir():
# - Lleva la energía a 5.
# - Suma 1 de hambre, sin superar el máximo de 5.
#
# f) Fuera de la clase, crear la función repartirComida(perros, porciones):
# - Recibe una lista de perros y una cantidad de porciones.
# - Reparte las porciones de a una.
# - Siempre alimenta al perro que tenga más hambre en ese momento.
# - Si hay empate, elige al primero de la lista.
# - Termina cuando no quedan porciones o cuando ningún perro tiene hambre.
# - Devuelve la cantidad de porciones que sobraron.


class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.hambre = 3
        self.energia = 5
        self.vacunasRecibidas = []

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad >= 8:
            return "mayor"
        else:
            return "adulto"

    def edadHumana(self):
        if self.edad == 0:
            return 0
        elif self.edad == 1:
            return 15
        elif self.edad == 2:
            return 24
        else:
            return 24 + (self.edad - 2) * 5

    def felizCumple(self):
        etapa_anterior = self.etapa()
        self.edad += 1
        etapaNueva = self.etapa()

        if etapaNueva != etapa_anterior:
            print("El perro cambió de etapa:", etapaNueva)

    def vacunar(self, vacuna):
        if vacuna not in self.vacunasRecibidas:
            self.vacunasRecibidas.append(vacuna)
            return True
        else:
            return False

    def vacunasFaltantes(self):
        faltantes = []
        for vacuna in self.vacunasObligatorias:
            if vacuna not in self.vacunasRecibidas:
                faltantes.append(vacuna)
        return faltantes

    def alimentar(self, cantidad):
        comida_sobrante = cantidad - self.hambre

        if cantidad >= self.hambre:
            self.hambre = 0
            print(self.nombre, "Estoy lleno!")
        else:
            self.hambre = self.hambre - cantidad
            comida_sobrante = 0

        return comida_sobrante

    def puedeJugar(self):
        if self.energia >= 2 and self.hambre < 5:
            return True
        else:
            return False

    def jugar(self, otroPerro):
        if self == otroPerro:
            return False

        if self.puedeJugar() and otroPerro.puedeJugar():
            self.energia -= 2
            otroPerro.energia -= 2
            self.hambre += 1
            otroPerro.hambre += 1
            return True
        else:
            return False

    def dormir(self):
        self.energia = 5

        if self.hambre < 5:
            self.hambre += 1

    def mostrar(self):
        print(self.nombre, ":", self.raza, "de color", self.color)
        print("Etapa:", self.etapa())
        print("Edad:", self.edad, "(en edad humana:", self.edadHumana(), ")")
        print("Le faltan", len(self.vacunasFaltantes()),
              "vacunas obligatorias", "(", ", ".join(self.vacunasFaltantes()), ")")
        print("Hambre:", self.hambre)
        print("Energía:", self.energia)


def repartirComida(perros, porciones):
    while porciones > 0:
        perroMayorHambre = None

        for perro in perros:
            if perro.hambre > 0:
                if perroMayorHambre == None or perro.hambre > perroMayorHambre.hambre:
                    perroMayorHambre = perro

        if perroMayorHambre == None:
            break

        porciones -= perroMayorHambre.alimentar(1) #Gonzalo: mmmm, hay algún problema acá.

    return porciones


# Crear perros
Perro1 = Perro("marron", "karen", "caniche")
Perro2 = Perro("blanco", "Martinez Quarta", "de container")

# Probar jugar
print("¿Pudieron jugar?", Perro1.jugar(Perro2))

Perro1.mostrar()
Perro2.mostrar()

# Repartir comida
sobrante = repartirComida([Perro1, Perro2], 5)
print("Porciones sobrantes:", sobrante)

# Probar dormir
Perro1.dormir()

# Mostrar fichas actualizadas
Perro2.mostrar()

#Gonzalo: los nombres de las instancias, por convención, comienzan en minúsculas. Las clases, en mayúsculas. TODO Corregir.
# Gonzalo: fijate en lo que te agregué. Los hacés jugar, mostramos luego la ficha y no están llenos. Y sin embargo, cuando
# repartimos comida, sobra todo lo que mandaste.... BUG