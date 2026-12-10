from game.ability_logic.tower_abilities.tower_ability import Ability


class test_ability(Ability):
    def __init__(self, cooldown, damage):
        super().__init__(cooldown)
        self.damage = damage

    # needs to have an activate function due to it being an abstract method.
    def activate(self, tower, enemies):
        for enemy in enemies:
            enemy.damage(self.damage)

        return True
