import random

def numero_ancho():
    return random.randint(0, 15)

def numero_alto():
    return random.randint(0, 10)

# Objetos
objeto_random = [
    [numero_ancho(), numero_alto()],
    [numero_ancho(), numero_alto()],
    [numero_ancho(), numero_alto()],
    [numero_ancho(), numero_alto()]
]

# Bonus
bonus_random = [
    [numero_ancho(), numero_alto()],
    [numero_ancho(), numero_alto()],
    [numero_ancho(), numero_alto()]
]
