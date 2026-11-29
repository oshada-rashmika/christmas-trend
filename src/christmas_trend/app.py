"""Main application lifecycle."""

import pygame

from christmas_trend.config import (
    BACKGROUND_COLOR,
    FPS,
    HEIGHT,
    TITLE,
    WIDTH,
)


def run() -> None:
    pygame.init()

    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT),
        pygame.RESIZABLE,
    )
    pygame.display.set_caption(TITLE)

    clock = pygame.time.Clock()
    running = True

    try:
        while running:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            screen.fill(BACKGROUND_COLOR)
            pygame.display.flip()

    finally:
        pygame.quit()
