from abc import ABC, abstractmethod


# the ability functionality is a work in progress
class Tower_Ability(ABC):
    """Handles cooldowns for abilities that towers can use."""

    def __init__(self, cooldown):
        self.cooldown = cooldown
        self.cooldown_remaining = 0  # The ability starts ready to use.

    def update(self, dt):
        # Count down by the time since the last frame and stop at zero.
        self.cooldown_remaining = max(0, self.cooldown_remaining - dt)

    def is_ready(self):
        return self.cooldown_remaining <= 0

    def try_activate(self, tower, enemies):
        if not self.is_ready():
            return False

        activated = self.activate(tower, enemies)

        # Start the cooldown only if the ability succeeded.
        if activated:
            self.cooldown_remaining = self.cooldown

        return activated

    @abstractmethod
    def activate(self, tower, enemies):
        """Each ability subclass defines its effect and returns True if it activates."""
        pass
