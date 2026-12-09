import json

from game.enemy import Enemy
from game.enemies.virus_enemy import Virus
with open("project/data/enemies.json", "r") as file:
    enemy_data = json.load(file)

enemy_types = enemy_data["enemies"]


def create_enemy(enemy_id, game, path, path_index = 1, pos = None):
    """
    Creates an enemy using its ID from enemies.json.
    """

    enemy_info = next(enemy for enemy in enemy_types if enemy["id"] == enemy_id)
    if enemy_info["subclass"] == True:
        if enemy_info["id"] == "virus":
            return Virus(
                path,
                game,
                reward=enemy_info["reward"],
                health=enemy_info["health"],
                speed=enemy_info["speed"],
                path_index=path_index,
                pos=pos
            )
    return Enemy(
        path,
        game,
        reward=enemy_info["reward"],
        health=enemy_info["health"],
        speed=enemy_info["speed"],
        path_index=path_index,
        pos=pos
    )
    # later we will introduce enemy attributes and complex types. Here we can add to that instead of doing all of the checks in main.py
