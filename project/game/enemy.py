import pygame
import math
from abc import ABC, abstractmethod
from game.sprites import load_sprite


class Enemy:
    """
    Represents one enemy. Each enemy has:
    position, health, speed, and follows a list of path points.
    """

    sprite_name = "Bug default0.png"
    crop_sprite = True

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
        self.x, self.y = self.path[0] if pos is None else pos
        # first point is where we started so first target is path[1]
        self.path_index = path_index
        self.angle = 0
        # replace with image/sprite at later date.
        self.radius = 15
        self.health = health
        self.max_health = health
        self.reward = reward
        # Attributes
        self.active_attributes = []
        self.possible_attributes = ["frozen", "poison"]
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
        # If the enemy is frozen, reduce the freeze timer and set movement speed to 0. Otherwise, use the normal speed.
        if self.freeze_timer > 0:
            self.freeze_timer = max(
                0.0,
                self.freeze_timer - dt,
            )

            movement_speed = 0

            if self.freeze_timer == 0:
                if "frozen" in self.active_attributes:
                    self.active_attributes.remove("frozen")
        else:
            movement_speed = self.speed

        target_x, target_y = self.path[self.path_index]
        # distance formula to get the distance between the enemy and the next point in the path.
        dx = target_x - self.x
        dy = target_y - self.y

        distance = math.hypot(
            dx,
            dy,
        )

        if distance == 0:
            self.path_index += 1
            self.finished = self.path_index >= len(self.path)
            return

        move_distance = movement_speed * dt
        if move_distance > 0:
            self.angle = (
                math.degrees(math.atan2(-dy, dx)) - 90
            )  # Used AI on this to figure out how to rotate the sprite to face the direction of movement. The -90 is because the sprite is facing up by default, so we need to rotate it 90 degrees counter-clockwise to face the right direction.
        if move_distance >= distance:
            # Move the enemy directly to the next point in the path and update the path index.
            self.x = target_x
            self.y = target_y
            self.path_index += 1
            self.finished = self.path_index >= len(self.path)
        else:
            # Move the enemy towards the next point in the path.
            direction_x = dx / distance
            direction_y = dy / distance

            self.x += direction_x * move_distance

            self.y += direction_y * move_distance

    def draw(self, screen):
        """
        Draws enemy on the game window.
        """
        health_ratio = self.health / self.max_health
        bar_width = 60
        sprite = load_sprite(self.sprite_name, self.radius * 2, crop=self.crop_sprite)
        center = (int(self.x), int(self.y))
        rotated_sprite = pygame.transform.rotate(sprite, self.angle)
        screen.blit(rotated_sprite, rotated_sprite.get_rect(center=center))
        pygame.draw.rect(
            screen,
            (220, 70, 70),
            (
                int(self.x - 30),
                int(self.y - self.radius - 15),
                bar_width * health_ratio,
                10,
            ),
        )

    def get_health(self):
        """
        Returns the current health of the enemy."""
        return self.health

    def damage(self, amt):
        """
        Damages the enemy by a given amount.
        Returns the new health value.
        """
        self.health -= amt
        return self.health

    def heal(self, amt):
        """
        Heals the enemy by a given amount, without exceeding max health.
        Returns the new health value."""
        self.health = min(self.max_health, self.health + amt)
        return self.health

    def get_pos(self):
        """
        Returns the current position of the enemy as a tuple (x, y)."""
        return (self.x, self.y)

    def is_dead(self):
        """
        Returns True if the enemy is dead (health <= 0), False otherwise."""
        if self.health <= 0:
            return True
        return False

    def apply_attribute(self, attribute) -> bool:
        """Applies the given attribute to the enemy if it is a possible attribute. Returns True if the attribute was applied, False otherwise."""
        if attribute in self.possible_attributes:
            self.active_atributes.append(attribute)
            return True
        return False

    def has_attribute(self, attribute) -> bool:
        """
        Returns True if the enemy has the given attribute."""
        if attribute in self.active_attributes:
            return True
        return False

    def freeze(self, duration):
        """
        Freezes the enemy for a given duration in seconds."""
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
        Returns True if the enemy has reached the end of its path."""
        return self.finished
