import threading
import time
import pyautogui
from pynput import keyboard


class Observer:
    """Agente B: Monitoriza la actividad real del usuario."""

    def __init__(self, check_interval=3):
        self.check_interval = check_interval
        self._last_pos = pyautogui.position()
        self._user_active = False
        self._lock = threading.Lock()
        self._running = False
        self._keyboard_listener = keyboard.Listener(on_press=self._on_key)

    def _on_key(self, key):
        with self._lock:
            self._user_active = True

    def _monitor(self):
        while self._running:
            time.sleep(self.check_interval)
            current_pos = pyautogui.position()
            with self._lock:
                if current_pos != self._last_pos:
                    self._user_active = True
                self._last_pos = current_pos

    def start(self):
        self._running = True
        self._keyboard_listener.start()
        self._thread = threading.Thread(target=self._monitor, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        self._keyboard_listener.stop()

    def is_user_active(self):
        """Devuelve True si el usuario estuvo activo desde la última consulta y resetea el estado."""
        with self._lock:
            active = self._user_active
            self._user_active = False
            return active
