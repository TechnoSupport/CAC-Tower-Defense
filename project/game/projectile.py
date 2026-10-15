import pygame

class Projectile:
    def __init__(self, x, y, speed, direction, target, callback):
        self.x = x
        self.y = y
        self.speed = speed
        self.direction = direction
        self.target = target
        self.callback = callback

    def update(self, dt):
        self.x += self.direction[0] * self.speed * dt
        self.y += self.direction[1] * self.speed * dt
    def get_position(self):
        return (self.x, self.y)

    def check_collision(self, enemy):
        if enemy.get_position() == (self.x, self.y):
            self.callback()
            return True
        return False
    def draw(self, screen, dt):
        while self.target and not self.target.is_dead():
            pygame.draw.circle(screen, (0, 0, 255), (int(self.x), int(self.y)), 5)  # blue
            target_pos = self.target.get_pos()
            dx = target_pos[0] - self.x
            dy = target_pos[1] - self.y
            distance = (dx ** 2 + dy ** 2) ** 0.5

            if distance < 5:  # If the projectile is close enough to the target
                self.callback(self.target)
                break

            # Normalize direction
            if distance != 0:
                direction_x = dx / distance
                direction_y = dy / distance
                self.x += direction_x * self.speed * dt
                self.y += direction_y * self.speed * dt
    