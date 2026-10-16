from game.tower import Tower
import time
class freeze_tower(Tower):
    def __init__(self, position, range, damage, cooldown, targeting="first"):
        super().__init__(position, range, damage, cooldown, targeting)
    def callback(self, enemy):
        enemy.damage(self.damage)
        enemy.freeze(1.0)
        self.cooldown_timer = 0
        return
        