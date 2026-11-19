from game.enemy import Enemy



class Virus(Enemy):
    def __init__(self, path, reward=10, health=10, speed=100):
        super().__init__(path, reward, health, speed)
    def is_dead(self):
        if self.health <= 0:
            
            return True
        return False
    def spawn_sub_enemies(self):
        x, y, path, index = self.get_path_info()
        
