# graficos
import os
import time

ROJO = "\033[91m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
MORADO = "\033[95m"
CIAN = "\033[96m"
GRIS = "\033[90m"
NEGRITA = "\033[1m"
RESET = "\033[0m"

COLOR_CELDA = {
    "#": GRIS,
    "@": CIAN,
    "r": VERDE,
    "ñ": MORADO,
    "☠": GRIS,
    "B": ROJO,
    "$": AMARILLO,
    "+": ROJO,
    "!": MORADO,
    "D": VERDE,
}


def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def pintar(caracter):
    color = COLOR_CELDA.get(caracter)
    if color:
        return f"{color}{caracter}{RESET}"
    return caracter


def barra_vida(jugador):
    llenos = jugador["hp"]
    vacios = jugador["hp_max"] - llenos
    return ROJO + "♥" * llenos + RESET + GRIS + "♡" * vacios + RESET


def dibujar_nivel(grid, jugador, nivel):
    limpiar()
    print(f"{NEGRITA}Nivel {nivel} de 4{RESET}")
    print(barra_vida(jugador))
    print(f"{AMARILLO}Oro {jugador['oro']}{RESET}  Ataque {jugador['ataque']}")
    print()

    fila_j, col_j = jugador["pos"]
    for i, fila in enumerate(grid):
        linea = ""
        for j, celda in enumerate(fila):
            if (i, j) == (fila_j, col_j):
                linea += pintar("@")
            else:
                linea += pintar(celda)
        print(linea)

    print()
    print("w a s d mover    q salir")


def mostrar_mensaje(mensaje):
    print(mensaje)
    time.sleep(1.25)


def mostrar_combate(registro):
    for linea in registro:
        print(linea)
        time.sleep(1.25)


def pantalla_titulo():
    limpiar()
    print(f"{NEGRITA}{CIAN}⚔ MAZMORRA DE TEXTO ⚔{RESET}")
    print("Estilo Isaac, 4 niveles")
    print()
    print("w a s d mover    q salir")
    print()
    input("Enter para empezar")


def pantalla_victoria(jugador):
    limpiar()
    print(f"{NEGRITA}{AMARILLO}¡Victoria!{RESET}")
    print(barra_vida(jugador))
    print(f"Oro final: {jugador['oro']}")
    print(f"Objetos: {jugador['logros']}")


def pantalla_derrota(nivel):
    limpiar()
    print(f"{NEGRITA}{ROJO}☠ Has muerto ☠{RESET}")
    print(f"Llegaste al nivel {nivel}")
