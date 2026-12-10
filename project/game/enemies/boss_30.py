from game.enemy import Enemy


class Boss30(Enemy):
    IDLE_SPRITE = "boss/sprite_0.png"
    ABILITY_SPRITE = "boss/sprite_1.png"
    HEAL_INTERVAL = 10.0
    ABILITY_DURATION = 1.0
    crop_sprite = False  # Keep both boss frames aligned to their shared canvas.

    def __init__(self, game, path, reward=100, health=1000, speed=50):
        super().__init__(path, reward=reward, health=health, speed=speed)
        self.game = game
        self.radius = 35
        self.enraged = False
        self.heal_timer = 0.0
        self.ability_timer = 0.0

    @property  # what this does is it allows us to access the method like an attribute, so you can do boss.sprite_name instead of boss.sprite_name()
    def sprite_name(self):
        if self.ability_timer > 0:
            return self.ABILITY_SPRITE
        return self.IDLE_SPRITE

    def update(self, dt):
        """Updates the boss's state, including health, ability timers, and spawning sub-enemies."""
        if self.is_dead() or self.reached_end():
            return

        self.ability_timer = max(0.0, self.ability_timer - dt)
        if not self.enraged and self.health <= self.max_health / 2:
            self.enraged = True
            self.speed *= 1.5
            self.radius = round(self.radius * 1.5)
            # Release the reinforcements during the fight so death can end the level.
            self.spawn_sub_enemies()
            self.ability_timer = self.ABILITY_DURATION

        self.heal_timer += dt
        if self.heal_timer >= self.HEAL_INTERVAL:
            self.heal_timer %= self.HEAL_INTERVAL
            for enemy in self.game.enemies:
                if (
                    enemy is not self
                    and not enemy.is_dead()
                    and not enemy.reached_end()
                ):
                    enemy.heal(enemy.max_health * 0.1)
            self.ability_timer = self.ABILITY_DURATION

        super().update(dt)

    def spawn_sub_enemies(self):
        """Spawns 10 sub-enemies at the boss's current position."""
        x, y, path, index = self.get_path_info()
        for _ in range(10):
            self.game.enemies.append(
                Enemy(
                    path, reward=10, health=50, speed=100, path_index=index, pos=(x, y)
                )
            )
