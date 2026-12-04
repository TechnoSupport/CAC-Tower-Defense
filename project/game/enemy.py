import pygame
import math
from abc import ABC, abstractmethod
from game.sprites import load_sprite

class Enemy:
    """
    Represents one enemy. Each enemy has:
    position, health, speed, and follows a list of path points.
    """

    def __init__(self, path, reward=10, health=10, speed=100, path_index=1, pos=None):
        """
        runs whenever we create a new enemy
        ie. enemy = Enemy(path, speed=120)
        path: a list of of x, y coordinates that the enemy will follow
        speed: how many pixels per second the enemy moves
        """
        # Save path, movement speed, and start enemy at the first point in the declared path
        self.path = path
        self.speed = speed
        if not pos: pos = self.path[0]
        self.x, self.y = pos
        # first point is where we started so first target is path[1]
        self.path_index = 1
        self.angle = 0
        # replace with image/sprite at later date.
        self.radius = 15
        self.health = health
        self.max_health = health
        self.reward = reward
        # Attributes
        self.active_attributes = []
        self.possible_attributes = ["frozen","poison"]
        self.freeze_timer = 0.0
        # finished will be true if the enemy reaches the base.
        self.finished = False
    def update(self, dt):
        """
        Update the enemy once per frame.

        dt is measured in seconds.
        """

        if self.finished:
            return

        if self.path_index >= len(self.path):
            self.finished = True
            return

        if self.freeze_timer > 0:
            self.freeze_timer = max(
                0.0,
                self.freeze_timer - dt,
            )

            movement_speed = 0

            if self.freeze_timer == 0:
                if "frozen" in self.active_attributes:
                    self.active_attributes.remove(
                        "frozen"
                    )
        else:
            movement_speed = self.speed

        target_x, target_y = self.path[
            self.path_index
        ]

        dx = target_x - self.x
        dy = target_y - self.y

        distance = math.hypot(
            dx,
            dy,
        )

        if distance == 0:
            self.path_index += 1
            return

        move_distance = movement_speed * dt
        if move_distance > 0:
            self.angle = math.degrees(math.atan2(-dy, dx)) - 90
        if move_distance >= distance:
            self.x = target_x
            self.y = target_y
            self.path_index += 1
        else:
            direction_x = dx / distance
            direction_y = dy / distance

            self.x += (
                direction_x
                * move_distance
            )

            self.y += (
                direction_y
                * move_distance
            )
    def draw(self, screen):
        """
        draws enemy on the game window
        for now it will be a red circle, but later we will use sprites.
        """
    
        health_ratio = self.health / self.max_health
        bar_width = 60
        sprite = load_sprite("Bug default0.png", self.radius * 2)
        center = (int(self.x), int(self.y))
        rotated_sprite = pygame.transform.rotate(sprite, self.angle)
        screen.blit(rotated_sprite, rotated_sprite.get_rect(center=center))

        # pygame.draw.circle(
        #     screen, (220, 70, 70), (int(self.x), int(self.y)), self.radius  # red
        # )
        # pygame.draw.rect(
        #     screen, (100, 100, 100), (int(self.x - 30), int(self.y - 30), bar_width, 10)
        # ) prior placeholder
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
        if attribute in self.active_attributes:
            return True
        return False
    def freeze(self, duration):
        self.freeze_timer = max(
            self.freeze_timer,
            duration,
        )

        if "frozen" not in self.active_attributes:
            self.active_attributes.append("frozen")
    def get_path_info(self):
        return self.x, self.y, self.path, self.path_index
    def reached_end(self):
        """
        returns true if the enemy reaches end.
        to do:
        damage players base
        remove enenmy
        animation ?
        """
        return self.finished
