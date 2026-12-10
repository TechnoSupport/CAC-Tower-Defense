from functools import lru_cache
from pathlib import Path

import pygame

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


# Caching the loaded sprites to avoid reloading and scaling them multiple times, fixed game from lagging during high intensity waves
@lru_cache(maxsize=None)
def load_sprite(filename, size, *, crop=True):
    image = pygame.image.load(str(ASSETS_DIR / filename)).convert_alpha()
    if crop:
        image = image.subsurface(image.get_bounding_rect())

    width, height = image.get_size()
    scale = size / max(width, height)
    scaled_size = (max(1, round(width * scale)), max(1, round(height * scale)))

    return pygame.transform.scale(image, scaled_size)  # return the scaled image


# AI helped with this, because I was having issues with the scaling of the sprites, and it was causing lag in the game. The caching of the sprites is a big help, because it avoids reloading and scaling them multiple times.
