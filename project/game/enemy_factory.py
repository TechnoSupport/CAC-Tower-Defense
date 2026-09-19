import json

from game.enemy import Enemy

with open("project/data/enemies.json", "r") as file:
    enemy_data = json.load(file)

enemy_types = enemy_data["enemies"]


def create_enemy(enemy_id, path):
    """
    Creates an enemy using its ID from enemies.json.
    """

    enemy_info = next(enemy for enemy in enemy_types if enemy["id"] == enemy_id)

    return Enemy(
        path,
        reward=enemy_info["reward"],
        health=enemy_info["health"],
        speed=enemy_info["speed"],
    )
    # later we will introduce enemy attributes and complex types. Here we can add to that instead of doing all of the checks in main.py
