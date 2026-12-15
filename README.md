# Pygame Hello World

Minimal Pygame window (400×300, "Hello World!"), originally a Replit template.

## Run
```bash
pip install -r requirements.txt
python main.py
```
Close the window or press Esc/Q to quit. Headless smoke test:
`SDL_VIDEODRIVER=dummy timeout 3 python main.py` (exit 124 = loop ran fine).
