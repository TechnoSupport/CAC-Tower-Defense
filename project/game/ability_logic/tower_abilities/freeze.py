from game.ability_logic.tower_abilities.tower_ability import Ability

# not implemented yet, I don't really know how I want to go about implmenting abilities and their subclasses so I hard coded this into towers/enemies for now
class freeze(Ability):
    def __init__(self, cooldown, damage, duration):
        super().__init__(cooldown)
        self.damage = damage

    def activate(self, tower, enemies):
        for enemy in enemies:
            enemy.apply_attribute("frozen")
            enemy.damage(self.damage)
        return True
