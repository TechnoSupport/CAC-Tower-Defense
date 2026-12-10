import json
from pathlib import Path

from game.enemies.boss_30 import Boss30
from game.enemy import Enemy

with (Path(__file__).resolve().parents[1] / "data" / "enemies.json").open(
    encoding="utf-8"
) as file:
    enemy_data = json.load(file)

enemy_types = enemy_data["enemies"]


def create_enemy(enemy_id, path, *, game=None):
    """
    Creates an enemy using its ID from enemies.json.
    """

    enemy_info = next(enemy for enemy in enemy_types if enemy["id"] == enemy_id)

    stats = {key: enemy_info[key] for key in ("reward", "health", "speed")}
    if enemy_id == "boss_30":
        return Boss30(game, path, **stats)
    return Enemy(path, **stats)
    # later we will introduce enemy attributes and complex types. Here we can add to that instead of doing all of the checks in main.py
