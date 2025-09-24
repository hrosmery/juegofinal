import readchar
import mapa

estado_juego = True

mapa.cargar_mapa("inicio")

def juego1():
    global estado_juego
    tecla = readchar.readchar()

    if tecla == 'w':
        mapa.cargar_mapa(tecla)
        if mapa.movimiento <= 0:
            estado_juego = False
    elif tecla == 's':
        mapa.cargar_mapa(tecla)
        if mapa.movimiento <= 0:
            estado_juego = False
    elif tecla == 'a':
        mapa.cargar_mapa(tecla)
        if mapa.movimiento <= 0:
            estado_juego = False
    elif tecla == 'd':
        mapa.cargar_mapa(tecla)
        if mapa.movimiento <= 0:
            estado_juego = False
    elif tecla == "q":
        estado_juego = False

while estado_juego:
    juego1()
