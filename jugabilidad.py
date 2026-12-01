# jugabilidad
import random

DIRECCIONES = {
    "w": (-1, 0),
    "s": (1, 0),
    "a": (0, -1),
    "d": (0, 1),
}

EFECTOS_OBJETOS = {
    "$": ("oro", 5),
    "+": ("vida", 4),
    "!": ("poder", 2),
}


def crear_grid(mapa):
    return [list(fila) for fila in mapa]


def crear_jugador():
    return {
        "pos": (1, 1),
        "hp": 10,
        "hp_max": 10,
        "ataque": 3,
        "oro": 0,
        "inventario": [],
        "logros": set(),
    }


def recoger_objeto(jugador, simbolo):
    tipo, cantidad = EFECTOS_OBJETOS[simbolo]
    jugador["logros"].add(tipo)
    jugador["inventario"].append(simbolo)

    if tipo == "oro":
        jugador["oro"] += cantidad
        return f"Oro +{cantidad}"
    if tipo == "vida":
        jugador["hp"] = min(jugador["hp"] + cantidad, jugador["hp_max"])
        return f"Vida +{cantidad}"
    jugador["ataque"] += cantidad
    return f"Ataque +{cantidad}"


def combate(jugador, enemigo):
    registro = []
    while enemigo["hp"] > 0 and jugador["hp"] > 0:
        daño = random.randint(jugador["ataque"] - 1, jugador["ataque"] + 1)
        daño = max(daño, 0)
        enemigo["hp"] -= daño
        registro.append(f"Le pegas a {enemigo['nombre']}: {daño} daño")

        if enemigo["hp"] <= 0:
            break

        recibido = random.randint(enemigo["dmg"] - 1, enemigo["dmg"] + 1)
        recibido = max(recibido, 0)
        jugador["hp"] -= recibido
        registro.append(f"{enemigo['nombre']} te pega: {recibido} daño")

    if jugador["hp"] <= 0:
        return "jugador_muerto", registro
    return "derrotado", registro


def mover_jugador(grid, jugador, enemigos, tecla):
    resultado = {"estado": "continuar", "mensaje": "", "registro": []}

    if tecla not in DIRECCIONES:
        resultado["estado"] = "tecla_invalida"
        return resultado

    dy, dx = DIRECCIONES[tecla]
    fila, columna = jugador["pos"]
    nueva_fila, nueva_columna = fila + dy, columna + dx

    dentro = 0 <= nueva_fila < len(grid) and 0 <= nueva_columna < len(grid[0])
    if not dentro:
        return resultado

    destino = grid[nueva_fila][nueva_columna]

    if destino == "#":
        resultado["estado"] = "pared"
        return resultado

    enemigo_en_destino = None
    for enemigo in enemigos:
        if enemigo["pos"] == (nueva_fila, nueva_columna):
            enemigo_en_destino = enemigo
            break

    if enemigo_en_destino is not None:
        estado_combate, registro = combate(jugador, enemigo_en_destino)
        resultado["registro"] = registro
        if estado_combate == "jugador_muerto":
            resultado["estado"] = "game_over"
            return resultado
        enemigos.remove(enemigo_en_destino)
        grid[nueva_fila][nueva_columna] = "."
        resultado["estado"] = "combate_ganado"
        return resultado

    if destino in EFECTOS_OBJETOS:
        resultado["mensaje"] = recoger_objeto(jugador, destino)
        grid[nueva_fila][nueva_columna] = "."

    if destino == "D":
        if len(enemigos) == 0:
            resultado["estado"] = "siguiente_nivel"
            return resultado
        resultado["estado"] = "puerta_bloqueada"
        return resultado

    jugador["pos"] = (nueva_fila, nueva_columna)
    return resultado
