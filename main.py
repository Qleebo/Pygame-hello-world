"""QLEEBO Pygame hello-world: opens a 400x300 window titled 'Hello World!'.

Run:  pip install -r requirements.txt && python main.py
Close the window (or press Esc / Q) to quit.
"""
import sys

import pygame
from pygame.locals import KEYDOWN, K_ESCAPE, K_q, QUIT


def main() -> int:
    pygame.init()
    screen = pygame.display.set_mode((400, 300))
    pygame.display.set_caption("Hello World!")
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN and event.key in (K_ESCAPE, K_q):
                running = False
        screen.fill((0, 0, 0))
        pygame.display.update()
        clock.tick(60)
    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
