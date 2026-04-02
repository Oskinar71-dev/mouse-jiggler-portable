# Mouse Jiggler Portable

A lightweight, intelligent mouse jiggler for Windows that prevents screen lock and idle detection — without interfering with your actual work.

## Features

- **Smart activity detection** — pauses automatically when real mouse or keyboard input is detected, resuming only when the user goes idle
- **Humanized movement** — cursor follows smooth Bezier curves to random screen positions, mimicking natural motion
- **Randomized intervals** — moves occur every 90–180 seconds (uniform random), avoiding predictable patterns
- **System tray interface** — runs silently in the background with a tray icon; pause/resume or quit from the context menu
- **Zero dependencies at runtime** — distributed as a single portable `.exe`, no installation required

## Architecture

The application uses a two-agent design:

| Agent | Class | Role |
|-------|-------|------|
| **Strategist** (A) | `agent_a.py` | Decides when and how to move the cursor. Generates Bezier-curve paths and randomizes timing. |
| **Observer** (B) | `agent_b.py` | Monitors real user activity (mouse position changes + keyboard events). Signals the Strategist to hold when the user is active. |

```
main.py
 ├── Observer  →  detects real user activity
 ├── Strategist  →  executes humanized mouse movements
 └── pystray icon  →  tray menu (pause / quit)
```

## Usage

### Option A — Run the portable executable

Download `mouse-jiggler.exe` from [Releases](https://github.com/Oskinar71-dev/mouse-jiggler-portable/releases) and double-click it. A green circle icon will appear in the system tray.

**Tray menu options:**
- `▐▐ Pausar` / `▶ Reanudar` — toggle the jiggler on/off
- `✕ Salir` — exit the application

### Option B — Run from source

```bash
pip install -r requirements.txt
python main.py
```

## Build from source

Requires Python 3.10+ and PyInstaller.

```bash
pip install pyinstaller pyautogui pynput pillow pystray
pyinstaller --onefile --noconsole --name mouse-jiggler main.py
```

Output: `dist/mouse-jiggler.exe`

## Requirements (source)

```
pyautogui
pynput
pystray
pillow
```

## How it works

1. **Observer** starts a background thread that polls the cursor position every 3 seconds and listens for any keypress via `pynput`.
2. **Main loop** checks `observer.is_user_active()` before each move — if the user has been active, it sleeps 5 seconds and checks again.
3. When idle, **Strategist** moves the cursor along a quadratic Bezier curve (25–60 interpolated steps, ~10–25 ms per step) to a random target within the screen bounds.
4. After each move, the Strategist returns a random wait time in `[90, 180]` seconds; the main loop sleeps in 1-second slices so it can react immediately to pause or quit signals.

## License

MIT
