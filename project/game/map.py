import os
import pygame

class Map(pygame.sprite.Sprite):
    def __init__(self, screen, map_image_path=os.path.join("project", "assets", "map.png")):
        super().__init__()
        self.screen = screen
        
        # Load raw image
        raw_image = pygame.image.load(map_image_path).convert_alpha()
        # scale image
        self.map_image = pygame.transform.scale(raw_image, screen.get_size())
        
        self.rect = self.map_image.get_rect()
        self.rect.topleft = (0, 0)

    def draw(self):
        self.screen.blit(self.map_image, self.rect)