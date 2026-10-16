from game.tower import Tower
import time
class freeze_tower(Tower):
    def __init__(self, position, range, damage, cooldown, targeting="first"):
        super().__init__(position, range, damage, cooldown, targeting)
    def callback(self, enemy):
        og_speed = enemy.speed
        enemy.speed = 0
        enemy.damage(self.damage)
        self.cooldown_timer = 0
        time.sleep(1)
        enemy.speed = enemy.speed
        return
        