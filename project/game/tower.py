import pygame
import math


class Tower:
    """
    Represents one tower.
    Each tower has: position, range, damage, attack cooldown
    """

    def __init__(self, position, range, damage, cooldown):
        self.position_x = position[0]
        self.position_y = position[1]

        self.range = range
        self.damage = damage

        self.cooldown = cooldown
        self.cooldown_timer = 0

        # Temporary size until you use sprites
        self.radius = 20


    def update(self, dt, enemies):
        if self.cooldown_timer >= self.cooldown:
            self.attack(enemies)
        else:
            self.cooldown_timer += dt


    def attack(self, enemies):
        for enemy in enemies:

            pos = enemy.get_pos()

            dx = pos[0] - self.position_x
            dy = pos[1] - self.position_y

            distance = math.sqrt(dx * dx + dy * dy)

            if distance <= self.range:
                enemy.damage(self.damage)
                self.cooldown_timer = 0
                return


    def draw(self, screen):
        """
        Draws the tower.
        Temporary circle until sprites are added.
        """

        pygame.draw.circle(
            screen,
            (70, 120, 220),
            (self.position_x, self.position_y),
            self.radius
        )