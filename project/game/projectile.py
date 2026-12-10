import math

import pygame


class Projectile:
    def __init__(
        self,
        x,
        y,
        speed,
        target,
        callback,
    ):
        self.x = float(x)
        self.y = float(y)
        self.speed = speed
        self.target = target
        self.callback = callback
        self.radius = 5

    def update(self, dt):
        """Updates the projectile's position and checks for collision with its target."""
        # Remove the projectile if its target is gone.
        if self.target is None or self.target.is_dead():
            return True

        target_x, target_y = self.target.get_pos()

        dx = target_x - self.x
        dy = target_y - self.y
        # distance formula to get the distance between the projectile and its target.
        distance = math.hypot(dx, dy)
        movement = self.speed * dt

        # Prevent the projectile from skipping over its target.
        if distance <= max(self.radius, movement):
            self.callback(self.target)
            return True

        if distance > 0:
            direction_x = dx / distance
            direction_y = dy / distance

            self.x += direction_x * movement
            self.y += direction_y * movement

        return False

    def draw(self, screen):
        """Draws the projectile on the screen."""
        pygame.draw.circle(
            screen,
            (0, 0, 255),
            (
                int(self.x),
                int(self.y),
            ),
            self.radius,
        )
