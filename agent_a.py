import random
import time
import pyautogui


class Strategist:
    """Agente A: Determina cuándo y cómo mover el ratón con movimientos humanizados."""

    def __init__(self, base_interval=30, deviation=10):
        self.base_interval = base_interval  # μ (segundos)
        self.deviation = deviation           # σ
        pyautogui.FAILSAFE = False

    def _next_interval(self):
        """Ts = μ + σ · random(-1, 1)"""
        ts = self.base_interval + self.deviation * random.uniform(-1, 1)
        return max(90, ts)

    @staticmethod
    def _bezier(p0, p1, p2, t):
        """Punto en curva de Bézier cuadrática."""
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        return int(x), int(y)

    def move(self):
        """Ejecuta un movimiento suave hacia un punto aleatorio de la pantalla."""
        screen_w, screen_h = pyautogui.size()
        x0, y0 = pyautogui.position()

        x1 = random.randint(100, screen_w - 100)
        y1 = random.randint(100, screen_h - 100)

        # Punto de control aleatorio para la curva
        cx = random.randint(min(x0, x1), max(x0, x1) or x0 + 1)
        cy = random.randint(min(y0, y1), max(y0, y1) or y0 + 1)

        steps = random.randint(25, 60)
        step_delay = random.uniform(0.01, 0.025)

        for i in range(steps + 1):
            t = i / steps
            px, py = self._bezier((x0, y0), (cx, cy), (x1, y1), t)
            pyautogui.moveTo(px, py)
            time.sleep(step_delay)

        return self._next_interval()
