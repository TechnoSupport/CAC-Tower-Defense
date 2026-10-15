import pygame
import math
import random
from game.projectile import Projectile
from abc import ABC, abstractmethod


class Tower:
    """
    Represents one tower.
    Each tower has: position, range, damage, attack cooldown
    temp: targeting options: strongest, weakest, first, random
    """
    
    def __init__(self, position, range, damage, cooldown, targeting = "first"):
        self.position_x = position[0]
        self.position_y = position[1]

        self.range = range
        self.damage = damage

        self.cooldown = cooldown
        self.cooldown_timer = 0
        #targeting
        self.targeting = targeting
        # Temporary size until we use sprites
        self.radius = 20

    def update(self, dt, enemies):
        if self.cooldown_timer >= self.cooldown:
            self.attack_first(enemies)
        else:
            self.cooldown_timer += dt

    def attack_first(self, enemies):
        for enemy in enemies:

            pos = enemy.get_pos()

            dx = pos[0] - self.position_x
            dy = pos[1] - self.position_y

            distance = math.sqrt(dx * dx + dy * dy)

            if distance <= self.range:
                projectile = Projectile(self.position_x, self.position_y, 300, (dx, dy), enemy, callback=self.callback)
                self.cooldown_timer = 0
                return
    def attack_random(self, enemies): 
        for enemy in enemies: 
            attackable_enemies = []
            pos = enemy.get_pos()
            dx = pos[0] - self.position_x
            dy = pos[1] - self.position_y
            distance = math.sqrt(dx * dx + dy * dy)
            if distance <= self.range:
                attackable_enemies.append(enemy)
            if len(attackable_enemies) == 0: 
                return None
        attackable_enemies[random.randint(0,len(attackable_enemies)-1)].damage(self.damage)
    def attack_strongest(self, enemies): 
        for enemy in enemies: 
            pos = enemy.get_pos()
            dx = pos[0] - self.position_x
            dy = pos[1] - self.position_y
            distance = math.sqrt(dx * dx + dy * dy)
            ch = 0
            strongest_enemy = None
            if distance <= self.range:
                if enemy.get_health() > ch:
                    strongest_enemy = enemy
                    ch = enemy.get_health()
        if strongest_enemy:
            strongest_enemy.damage(self.damage)
    def attack_weakest(self,enemies): 
        for enemy in enemies:
            pos = enemy.get_pos()
            dx = pos[0] - self.position_x
            dy = pos[1] - self.position_y
            distance = math.sqrt(dx * dx + dy * dy)
            ch = 0
            weakest_enemy = None
            if distance <= self.range:
                if enemy.get_health() < ch or ch == 0:
                    weakest_enemy = enemy
                    ch = enemy.get_health()
        if weakest_enemy:
            weakest_enemy.damage(self.damage)
    def draw(self, screen):
        """
        Draws the tower.
        Temporary circle until sprites are added.
        """

        pygame.draw.circle(
            screen, (70, 120, 220), (self.position_x, self.position_y), self.radius
        )
    @abstractmethod
    def callback(self, enemy):
        enemy.damage(self.damage)
        self.cooldown_timer = 0
