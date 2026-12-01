# principal
import sys

sys.stdout.reconfigure(encoding="utf-8")

from jugabilidad import crear_grid, crear_jugador, mover_jugador
from niveles import NIVELES
import graficos


def jugar_nivel(numero, jugador):
    datos = NIVELES[numero]
    grid = crear_grid(datos["mapa"])
    enemigos = [dict(e) for e in datos["enemigos"]]
    jugador["pos"] = datos["inicio"]

    while True:
        graficos.dibujar_nivel(grid, jugador, numero)
        tecla = input("> ").strip().lower()

        if tecla == "q":
            return "salir"

        resultado = mover_jugador(grid, jugador, enemigos, tecla)
        estado = resultado["estado"]

        if resultado["registro"]:
            graficos.mostrar_combate(resultado["registro"])
        if resultado["mensaje"]:
            graficos.mostrar_mensaje(resultado["mensaje"])
        if estado == "pared":
            graficos.mostrar_mensaje("Hay una pared")
        elif estado == "tecla_invalida":
            graficos.mostrar_mensaje("Tecla invalida")
        elif estado == "puerta_bloqueada":
            graficos.mostrar_mensaje("Faltan enemigos")

        if estado in ("game_over", "siguiente_nivel"):
            return estado


def main():
    graficos.pantalla_titulo()
    jugador = crear_jugador()
    nivel = 1
    total = len(NIVELES)

    while nivel <= total:
        resultado = jugar_nivel(nivel, jugador)

        if resultado == "salir":
            print("Hasta pronto")
            return
        if resultado == "game_over":
            graficos.pantalla_derrota(nivel)
            return
        nivel += 1

    graficos.pantalla_victoria(jugador)


if __name__ == "__main__":
    main()
