import pygame

from game.sprites import ASSETS_DIR


class Map(pygame.sprite.Sprite):
    def __init__(self, screen, map_image_path=ASSETS_DIR / "map.png"):
        super().__init__()
        self.screen = screen

        # Load raw image
        raw_image = pygame.image.load(map_image_path).convert_alpha()
        # scale image
        self.map_image = pygame.transform.scale(raw_image, screen.get_size())

        self.rect = self.map_image.get_rect()
        self.rect.topleft = (0, 0)

    def draw(self):
        """Draws the map on the screen."""
        self.screen.blit(self.map_image, self.rect)
