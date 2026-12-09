from multiprocessing import spawn

from game.enemy import Enemy
class Virus(Enemy):
    def __init__(self, path, game, reward=10, health=10, speed=100, path_index=1, pos=None):
        super().__init__(path, game, reward, health, speed, path_index, pos)
    def is_dead(self, dt=-1):
        if self.health <= 0:
            self.spawn_sub_enemies(dt)
            return True
        return False
    def update(self, dt):
        super().update(dt)
        self.is_dead(dt)
    def spawn_sub_enemies(self, dt):
        if dt == -1:
            return
        x, y, path, index = self.get_path_info()
        timer = 1.0
        spawned = 0
        for i in range(2):
            self.game.append_enemy(Enemy(path, self.game, reward=10, health=10, speed=100, path_index=index, pos=self.get_pos()))

        """
        while self.is_dead() and spawned < 5:
            self.update(dt)
            if timer <= 0:
                create_enemy("basic", path, path_index=index, pos=(x, y))
                spawned+=1
        """
