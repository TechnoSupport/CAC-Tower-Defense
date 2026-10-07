from abc import ABC, abstractmethod

# the ability functionality is a work in progress
class Tower_Ability(ABC):
    def __init__(self, cooldown):
        self.cooldown = cooldown
        self.cooldown_remaining = 0

    def update(self, dt):
        self.cooldown_remaining = max(
            0,
            self.cooldown_remaining - dt
        )

    def is_ready(self):
        return self.cooldown_remaining <= 0

    def try_activate(self, tower, enemies):
        if not self.is_ready():
            return False

        activated = self.activate(tower, enemies)

        if activated:
            self.cooldown_remaining = self.cooldown

        return activated

    @abstractmethod
    def activate(self, tower, enemies):
        pass