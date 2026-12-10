from game.tower import Tower


# Cannon Tower, will have a special ability which is why we have the subclass, but not implemented yet.
class cannon_tower(Tower):
    def __init__(self, position, range, damage, cooldown, targeting="first"):
        super().__init__(position, range, damage, cooldown, targeting)

    def draw():
        pass
