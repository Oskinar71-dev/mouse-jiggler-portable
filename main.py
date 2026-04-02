import sys
import time
import threading

import pystray
from PIL import Image, ImageDraw

from agent_a import Strategist
from agent_b import Observer

# Estado global
_running = True
_paused = False
_tray_icon = None


def create_icon():
    """Dibuja un icono simple: círculo verde sobre fondo negro."""
    img = Image.new("RGB", (64, 64), color=(30, 30, 30))
    draw = ImageDraw.Draw(img)
    draw.ellipse((12, 12, 52, 52), fill=(50, 200, 80))
    return img


def toggle_pause(icon, item):
    global _paused
    _paused = not _paused
    icon.menu = build_menu()
    icon.update_menu()


def quit_app(icon, item):
    global _running
    _running = False
    icon.stop()


def build_menu():
    label = "▐▐  Pausar" if not _paused else "▶  Reanudar"
    return pystray.Menu(
        pystray.MenuItem(label, toggle_pause),
        pystray.MenuItem("✕  Salir", quit_app),
    )


def jiggler_loop(observer, strategist):
    global _running, _paused
    while _running:
        if _paused:
            time.sleep(1)
            continue
        if observer.is_user_active():
            time.sleep(5)
            continue
        next_wait = strategist.move()
        # Esperar en trozos para reaccionar a pausa/salida rápido
        elapsed = 0
        while elapsed < next_wait and _running and not _paused:
            time.sleep(1)
            elapsed += 1


def main():
    global _tray_icon

    observer = Observer(check_interval=3)
    strategist = Strategist(base_interval=135, deviation=45)
    observer.start()

    thread = threading.Thread(target=jiggler_loop, args=(observer, strategist), daemon=True)
    thread.start()

    _tray_icon = pystray.Icon(
        "mouse-jiggler",
        create_icon(),
        "Mouse Jiggler",
        menu=build_menu(),
    )
    _tray_icon.run()

    observer.stop()


if __name__ == "__main__":
    main()
