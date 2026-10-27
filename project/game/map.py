import pygame
import os

class Map(pygame.sprite.Sprite):
    def __init__(self, screen, map_image_path=os.path.join("assets", "map.png")):
        super().__init__()
        self.screen = screen
        self.map_image = pygame.image.load(map_image_path).convert_alpha()
        self.rect = self.map_image.get_rect()
        self.rect.topleft = (0, 0)
    def draw(self):
        self.screen.blit(self.map_image, self.rect)
        