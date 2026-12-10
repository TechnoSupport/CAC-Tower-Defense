from game.enemy import Enemy


class Trojan_horse(Enemy):
    """Trojan_horse enemy class. InProgress, will be a mini-boss enemy that spawns sub enemies when it dies."""

    def __init__(self, path, reward=100, health=1000, speed=50):
        super().__init__(path, reward, health, speed)

    def is_dead(self):
        if self.health <= 0:

            return True
        return False
