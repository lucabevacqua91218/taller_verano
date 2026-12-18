cadena = "Y va el tercero y va el tercero y gol de river gol de river gooooool"
separador = cadena.find(" ")
if separador != -1:
    print(cadena[0:separador])
else:
    print(cadena)
# !=-1 significa que si el separador no se encuentra en la cadena, entonces se imprime la cadena completa.
