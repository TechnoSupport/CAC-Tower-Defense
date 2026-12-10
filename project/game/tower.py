import math
import random
import pygame

from game.projectile import Projectile
from game.sprites import load_sprite


class Tower:
    sprite_name = "server tower defult0.png"

    def __init__(
        self,
        position,
        range,
        damage,
        cooldown,
        targeting="first",
    ):
        self.position_x = position[0]
        self.position_y = position[1]

        self.range = range
        self.damage = damage
        self.cooldown = cooldown
        self.cooldown_timer = 0

        self.targeting = targeting
        self.radius = 20

        # Keep every active projectile.
        self.projectiles = []

    def update(self, dt, enemies):
        """Updates the tower's state, including cooldown and projectiles."""
        self.cooldown_timer += dt

        if self.cooldown_timer >= self.cooldown:
            self.attack(enemies)

        # Update projectiles and remove finished ones.
        for projectile in self.projectiles[:]:
            finished = projectile.update(dt)

            if finished:
                self.projectiles.remove(projectile)

    def attack(self, enemies):
        """Attacks an enemy based on the tower's targeting strategy. Currently is only set to attack the first enemy in the list, but functionality is there to target the strongest, weakest, or random enemy in range."""
        attackable = []

        for enemy in enemies:
            if enemy.is_dead():
                continue

            enemy_x, enemy_y = enemy.get_pos()

            distance = math.hypot(
                enemy_x - self.position_x,
                enemy_y - self.position_y,
            )

            if distance <= self.range:
                attackable.append(enemy)

        if not attackable:
            return

        if self.targeting == "random":
            target = random.choice(attackable)

        elif self.targeting == "strongest":
            target = max(
                attackable,
                key=lambda enemy: enemy.get_health(),
            )

        elif self.targeting == "weakest":
            target = min(
                attackable,
                key=lambda enemy: enemy.get_health(),
            )

        else:
            # First enemy in the supplied enemy list.
            target = attackable[0]

        projectile = Projectile(
            x=self.position_x,
            y=self.position_y,
            speed=500,
            target=target,
            callback=self.callback,
        )

        self.projectiles.append(projectile)
        self.cooldown_timer = 0

    def callback(self, enemy):
        """Callback function for when a projectile hits an enemy. Damages the enemy.
        Mainly added this to expand on it further when we have other types of projectiles that do more than just damage, like freezing or poisoning.
        """
        if not enemy.is_dead():
            enemy.damage(self.damage)

    def draw(self, screen):
        """Draws the tower and its projectiles on the screen."""
        sprite = load_sprite(self.sprite_name, self.radius * 2)
        center = (int(self.position_x), int(self.position_y))
        screen.blit(sprite, sprite.get_rect(center=center))

        for projectile in self.projectiles:
            projectile.draw(screen)
