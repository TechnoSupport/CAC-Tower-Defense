import pygame
import math
from abc import ABC, abstractmethod

class Enemy:
    """
    Represents one enemy. Each enemy has:
    position, health, speed, and follows a list of path points.
    """

    def __init__(self, path, reward=10, health=10, speed=100):
        """
        runs whenever we create a new enemy
        ie. enemy = Enemy(path, speed=120)
        path: a list of of x, y coordinates that the enemy will follow
        speed: how many pixels per second the enemy moves
        """
        # Save path, movement speed, and start enemy at the first point in the declared path
        self.path = path
        self.speed = speed
        self.x, self.y = self.path[0]
        # first point is where we started so first target is path[1]
        self.path_index = 1

        # replace with image/sprite at later date.
        self.radius = 15
        self.health = health
        self.max_health = health
        self.reward = reward
        # Attributes
        self.active_atributes = []
        self.possible_attributes = ["frozen","poison"]
        # finished will be true if the enemy reaches the base.
        self.finished = False
    def update(self, dt):
        """
        This will update the enemy's position. Called once per frame.
        dt: delta time - how much time has passed since last frame.
        ie. dt = 0.016 - 16 milliseconds, roughly one frame.
        """
        if self.finished:
            return
        if self.path_index >= len(self.path):
            self.finished = True
            return

        target_x, target_y = self.path[self.path_index]

        dx = target_x - self.x
        dy = target_y - self.y
        distance = math.sqrt(dx * dx + dy * dy)

        if distance == 0:
            self.path_index += 1
            return
        move_distance = self.speed * dt
        if move_distance >= distance:
            self.x = target_x
            self.y = target_y
            self.path_index += 1
        else:
            direction_x = dx / distance
            direction_y = dy / distance

            self.x += direction_x * move_distance
            self.y += direction_y * move_distance

    def draw(self, screen):
        """
        draws enemy on the game window
        for now im gonna use a red circle, but later we will use sprites.
        """
        health_ratio = self.health / self.max_health
        bar_width = 60

        pygame.draw.circle(
            screen, (220, 70, 70), (int(self.x), int(self.y)), self.radius  # red
        )
        pygame.draw.rect(
            screen, (100, 100, 100), (int(self.x - 30), int(self.y - 30), bar_width, 10)
        )
        pygame.draw.rect(
            screen,
            (220, 70, 70),
            (int(self.x - 30), int(self.y - 30), bar_width * health_ratio, 10),
        )

    def get_health(self):
        return self.health

    def damage(self, amt):
        self.health -= amt
        return self.health

    def heal(self, amt):
        self.health += amt
        return self.health

    def get_pos(self):
        return (self.x, self.y)

    def is_dead(self):
        if self.health <= 0:
            return True
        return False
    def apply_attribute(self, attribute) -> bool:
        if attribute in self.possible_attributes:
            self.active_atributes.append(attribute)
            return True
        return False
    def has_attribute(self, attribute) -> bool:
        if attribute in self.active_atributes:
            return True
        return False

    def reached_end(self):
        """
        returns true if the enemy reaches end.
        to do:
        damage players base
        remove enenmy
        animation ?
        """
        return self.finished
