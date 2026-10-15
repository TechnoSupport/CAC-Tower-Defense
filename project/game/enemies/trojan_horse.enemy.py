from game.enemy import Enemy

class Trojan_horse(Enemy):
    def __init__(self, path, reward=100, health=1000, speed=50):
        super().__init__(path, reward, health, speed)