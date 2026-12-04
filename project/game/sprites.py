from functools import lru_cache
from pathlib import Path

import pygame

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


@lru_cache(maxsize=None)
def load_sprite(filename, size):
    image = pygame.image.load(str(ASSETS_DIR / filename)).convert_alpha()
    image = image.subsurface(image.get_bounding_rect())

    width, height = image.get_size()
    scale = size / max(width, height)
    scaled_size = (max(1, round(width * scale)), max(1, round(height * scale)))

    return pygame.transform.scale(image, scaled_size)