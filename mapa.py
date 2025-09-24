import os
from panelControl import cargarPanel
from database.objetos import objeto_random, bonus_random

WIDTH_MAPA = 15
HEIGHT_MAPA = 15

espacio_vacio = "   "

coordenada_personaje = [8,10]
personaje = "🡹"
movimiento = 30 
puntos = 0       

lista_objetos = objeto_random
lista_bonus = bonus_random
ico_objeto = "❤"
ico_bonus = "+3"

# Movimiento inicial de ejemplo
coordenada_personaje[1] = (coordenada_personaje[1] + 1) % WIDTH_MAPA
coordenada_personaje[0] = (coordenada_personaje[0] + 1) % HEIGHT_MAPA

def cargar_mapa(movimiento_personaje):
    global movimiento, personaje, coordenada_personaje, puntos

    os.system('cls')

    # Movimiento del personaje
    if movimiento_personaje == 'w':
        coordenada_personaje[0] = (coordenada_personaje[0] - 1) % HEIGHT_MAPA
        personaje = '🐱🡹'
    elif movimiento_personaje == 's':
        coordenada_personaje[0] = (coordenada_personaje[0] + 1) % HEIGHT_MAPA
        personaje = '🐱🡻'
    elif movimiento_personaje == 'a':
        coordenada_personaje[1] = (coordenada_personaje[1] - 1) % WIDTH_MAPA
        personaje = '🐱🡸'
    elif movimiento_personaje == 'd':
        coordenada_personaje[1] = (coordenada_personaje[1] + 1) % WIDTH_MAPA
        personaje = '🐱🡺'

    # Restar movimiento
    movimiento -= 1

    # Cargar panel
    cargarPanel(coordenada_personaje, personaje, movimiento, len(lista_objetos))

    # Dibujar mapa
    print("╔" + "═" * (WIDTH_MAPA * 3) + "╗")
    for fila in range(HEIGHT_MAPA):
        print("║", end="")
        for columna in range(WIDTH_MAPA):
            estado = 0

            # Personaje
            if [fila, columna] == coordenada_personaje:
                print(f" {personaje} ", end="")
                # Objetos
                for obj in lista_objetos:
                    if [fila, columna] == obj:
                        lista_objetos.remove(obj)
                        puntos += 1  
                # Bonus
                for bonus in lista_bonus:
                    if [fila, columna] == bonus:
                        lista_bonus.remove(bonus)
                        movimiento += 3  
                        puntos += 3    
            else:
                # Dibujar objetos
                for obj in lista_objetos:
                    if [fila, columna] == obj:
                        print(f" {ico_objeto} ", end="")
                        estado = -1
                # Dibujar bonus
                for bonus in lista_bonus:
                    if [fila, columna] == bonus:
                        print(f" {ico_bonus} ", end="")
                        estado = -1
                if estado == 0:
                    print(espacio_vacio, end="")
        print("║")
    print("╚" + "═" * (WIDTH_MAPA * 3) + "╝")

    # Mostrar puntaje
    print(f"🎯 Puntos: {puntos}")
