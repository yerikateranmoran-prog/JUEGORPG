import random

from colores import Color, texto
from animaciones import (
    limpiar_pantalla, pausar_continuar, mostrar_titulo,
    abrir_cofre, animar_entrenamiento, animar_mision,
    animar_combate, animar_compra, animar_nivel, mostrar_derrota)

from personaje import (dibujar_personaje, animar_equipar, mostrar_eleccion_genero)


class GestorAventura:

    def __init__(self):
        print("hola, bienvenido a la aventura!")

    def jugar(self):
        limpiar_pantalla()
        mostrar_titulo("Simulador de Aventura RPG", Color.CYAN)
        nombre_ingresado = input(texto("Ingresa el nombre de tu personaje: ", Color.CYAN)).strip()
        if nombre_ingresado == "":
            self.nombre = nombre_ingresado
        self. elegir_genero()
        pausar_continuar("presiona Enter para comenzar tu aventura...")

        jugando = True
        while jugando:
            pass