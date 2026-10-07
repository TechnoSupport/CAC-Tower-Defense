from game.ability_logic.tower_abilities.tower_ability import Ability


class freeze(Ability):
    def __init__(self, cooldown, damage, duration):
        super().__init__(cooldown)
        self.damage = damage
    def activate(self, tower, enemies):
        for enemy in enemies:
            enemy.apply_attribute("frozen")
            enemy.damage(self.damage)
        return True