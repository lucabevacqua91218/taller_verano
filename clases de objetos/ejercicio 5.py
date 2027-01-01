# 5. Perro con ficha veterinaria

# Crear la clase Perro, con los siguientes atributos:
# - color
# - nombre
# - raza
# - edad
# - vacunasRecibidas

# a) Crear el constructor (__init__), que recibe color, nombre y raza.
#    La edad comienza en 0 y vacunasRecibidas comienza como una lista vacía.

# b) Crear el atributo vacunasObligatorias, con la lista:
#    ["rabia", "moquillo", "parvovirus"].
#    Pensar si este atributo debe ser de clase o de instancia.

# c) Crear el método etapa(), que devuelve:
#    - "cachorro" si tiene menos de 1 año.
#    - "adulto" si tiene entre 1 y 7 años.
#    - "mayor" si tiene 8 años o más.

# d) Crear el método edadHumana(), que devuelve la edad equivalente
#    en años humanos:
#    - El primer año equivale a 15 años humanos.
#    - El segundo año equivale a 9 años humanos.
#    - Cada año siguiente equivale a 5 años humanos.
#    - Un perro de 0 años tiene 0 años humanos.

# e) Crear el método felizCumple(), que aumenta la edad en 1.
#    Si al cumplir años cambia de etapa, también imprime un aviso.

# f) Crear el método vacunar(vacuna).
#    Si el perro todavía no tiene esa vacuna:
#    - La agrega a vacunasRecibidas.
#    - Devuelve True.
#    Si ya la tiene:
#    - No la agrega nuevamente.
#    - Devuelve False.

# g) Crear el método vacunasFaltantes(), que devuelve una lista
#    con las vacunas obligatorias que todavía no recibió.

# h) Crear el método mostrar(), que imprime la ficha completa
#    del perro con el siguiente formato:

#    Luna (caniche, negro)
#
#    Edad: 3 (29 en años humanos)
#
#    Etapa: adulto
#
#    Le faltan 2 vacunas obligatorias.

# Para pensar:
# ¿Qué pasaría si vacunasRecibidas también fuera un atributo de clase?

class Perro:
    vacunasObligatorias=[ "rabia", "moquillo", "parvovirus" ]
    def __init__(self,color,nombre,raza):
          self.color=color
          self.nombre=nombre
          self.raza=raza
          self.edad=0
          self.vacunasRecibidas=[]

    def etapa(self):
         if self.edad < 1:
             return "cachorro"
         elif self.edad>=8:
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
        etapa_anterior=self.etapa()
        self.edad += 1
        etapaNueva = self.etapa()
        if etapaNueva != etapa_anterior:
              print("El perro cambió de etapa:", etapaNueva)

    def vacunar(self,vacuna):
         if vacuna not in self.vacunasRecibidas:
              self.vacunasRecibidas.append(vacuna)
              return True
         else:
              return False

    def vacunasFaltantes(self):
         faltantes=[]
         for vacuna in self.vacunasObligatorias:
                if vacuna not in self.vacunasRecibidas:
                    faltantes.append(vacuna)
         return faltantes
    
    def mostrar(self):
         print(self.nombre,":", self.raza,"de color", self.color)
         print("Etapa:", self.etapa())
         print("Edad:",self.edad,"(","en edad humana:",self.edadHumana(),")")
         print("Le faltan", len(self.vacunasFaltantes()), "vacunas obligatorias", "(",", ".join(self.vacunasFaltantes()), ")")


Perro1 = Perro("marron", "karen", "caniche")

# Modificar su edad
Perro1.edad = 3

# Aplicar algunas vacunas
Perro1.vacunar("rabia")
Perro1.mostrar()

#bonus:
# Si vacunasRecibidas fuera un atributo de clase, todos los perros compartirían la misma lista de vacunas.
# Por eso debe ser de instancia, para que cada perro tenga sus propias vacunas.

# Gonzalo: excelente!!!