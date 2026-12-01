# Mazmorra de Texto

Juego de mazmorras (estilo Isaac) hecho en Python, que corre directo en la terminal. Tiene 4 niveles con enemigos, objetos para recoger y un jefe final.

## Requisitos

- Python 3 (no necesita ninguna librería externa, solo usa módulos que ya vienen con Python: `sys`, `os` y `time`).
- Una terminal que soporte UTF-8 y colores ANSI. Casi cualquier terminal de Linux (GNOME Terminal, Konsole, xterm, Alacritty, etc.) ya lo soporta por defecto.

## Archivos del juego

Estos 4 archivos deben estar juntos, en la misma carpeta:

```
main.py
jugabilidad.py
graficos.py
niveles.py
```

## Instalar Python en Debian (y derivados: Ubuntu, Mint, etc.)

En Debian casi siempre ya viene Python 3 instalado. Para asegurarte o actualizarlo:

```
sudo apt update
sudo apt install python3
```

## Instalar Python en Arch (y derivados: Manjaro, EndeavourOS, etc.)

```
sudo pacman -Syu
sudo pacman -S python
```

## Cómo jugar

1. Descarga o copia los 4 archivos del juego en una misma carpeta.
2. Abre una terminal y entra a esa carpeta:

   ```
   cd ruta/a/la/carpeta
   ```

3. Ejecuta el juego:

   ```
   python3 main.py
   ```

4. Presiona `Enter` en la pantalla de título para empezar.

## Controles

- `w` `a` `s` `d` — mover (arriba, izquierda, abajo, derecha)
- `q` — salir del juego
- `Enter` — confirmar / avanzar en las pantallas

Cada tecla se escribe y se confirma con `Enter` (no es necesario mantenerla presionada).

## Notas

- Si ves los caracteres especiales (como `☠` o `♥`) mal dibujados, revisa que la terminal esté usando codificación UTF-8 (en Debian y Arch normalmente ya viene así por defecto).
- Si los colores no se ven, prueba con otra terminal; algunas terminales muy antiguas o ciertos emuladores dentro de un IDE no soportan colores ANSI.
