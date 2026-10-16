import pygame
import json

from game.enemy import Enemy
from game.wave import Wave
from game.tower import Tower
from game.enemy_factory import create_enemy
from ui.hud import HUD
from ui.tower_select import TowerSelectUI
from game.towers.freeze_tower import freeze_tower

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cyber Defense")

clock = pygame.time.Clock()


# GAME STATE

base_health = 100
money = 100
game_over = False
game_completed = False
wave_number = 0
tower_menu_open = False
tower_is_selected = {"value": False, "id": None}

# HUD

hud = HUD()


# LOAD JSON DATA

with open("project/data/towers.json", "r") as file:
    tower_data = json.load(file)

tower_types = tower_data["towers"]

tower_select = TowerSelectUI(tower_types)

with open("project/data/waves.json", "r") as file:
    wave_data = json.load(file)

waves = wave_data["waves"]

# helper functions


def can_place_tower(position, path, tower_menu_open):
    mouse_x, mouse_y = position

    # Don't place towers over the tower menu area
    if tower_menu_open and mouse_y >= 600:
        return False

    # Don't place towers too close to the enemy path
    for point in path:
        point_x, point_y = point

        dx = mouse_x - point_x
        dy = mouse_y - point_y

        distance = (dx * dx + dy * dy) ** 0.5

        if distance < 40:
            return False

    return True


def return_active_wave(wave_number):
    wave = waves[wave_number]
    enemy_data = wave["enemy_data"]
    duration = wave["duration"]
    return Wave(duration, enemy_data)


def draw_range_preview(screen, position, tower_range):
    # Make a transparent surface large enough for the range circle
    range_surface = pygame.Surface((tower_range * 2, tower_range * 2), pygame.SRCALPHA)

    # Draw transparent circle
    pygame.draw.circle(
        range_surface,
        (70, 120, 220, 60),  # R, G, B, Alpha
        (tower_range, tower_range),
        tower_range,
    )

    # Position it so the center matches the mouse
    screen.blit(range_surface, (position[0] - tower_range, position[1] - tower_range))


# ENEMY PATH

path = [
    (0, 350),
    (200, 350),
    (200, 150),
    (500, 150),
    (500, 500),
    (800, 500),
    (800, 350),
    (1000, 350),
]


# ACTIVE OBJECTS

enemies = []
towers = []
wave = return_active_wave(wave_number)

# for wave in waves:
#   enemy_data = wave["enemy_data"] changing from preprocessing to active processing

# MAIN LOOP

running = True

while running:

    dt = clock.tick(60) / 1000

    # -------------------------
    # EVENTS
    # -------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and tower_is_selected["value"]:

                mouse_pos = pygame.mouse.get_pos()

                if can_place_tower(mouse_pos, path, tower_menu_open):

                    selected_tower_data = next(
                        tower
                        for tower in tower_types
                        if tower["id"] == tower_is_selected["id"]
                    )

                    if money >= selected_tower_data["cost"]:
                        if selected_tower_data["subclass"]:
                            if selected_tower_data["id"] == "freeze":
                                towers.append(
                                    freeze_tower(
                                        mouse_pos,
                                        selected_tower_data["range"],
                                        selected_tower_data["damage"],
                                        selected_tower_data["cooldown"],
                                    )
                                )
                        towers.append(
                            Tower(
                                mouse_pos,
                                selected_tower_data["range"],
                                selected_tower_data["damage"],
                                selected_tower_data["cooldown"],
                            )
                        )
                        money -= selected_tower_data["cost"]

        # Open / close tower menu
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_e:
                tower_menu_open = not tower_menu_open
                tower_is_selected = {"value": False, "id": None}
                tower_select.clear_selection()

        # Only let tower UI receive clicks while open
        if tower_menu_open:

            selected_tower = tower_select.handle_event(event)

            if selected_tower:
                tower_is_selected = {"value": True, "id": selected_tower}

    # GAME UPDATE

    if not game_over and not game_completed:
        if wave.check_finished():
            wave_number += 1
            if wave_number < len(waves):
                wave = return_active_wave(wave_number)
            elif wave.check_finished() and len(enemies) == 0:
                print("All waves completed")
                game_completed = True

        wave.update(dt)

        enemy_type = wave.get_enemy_to_spawn()

        if enemy_type is not None:
            print("Spawn:", enemy_type)
            new_enemy = create_enemy(enemy_type, path)
            enemies.append(new_enemy)

            wave.enemy_spawned()

        # Update enemies
        for enemy in enemies:

            enemy.update(dt)

            # Enemy reached base
            if enemy.reached_end():
                base_health -= enemy.get_health()
        # update towers
        for tower in towers:
            tower.update(dt, enemies)

        # Reward player for dead enemies
        for enemy in enemies:

            if enemy.is_dead():
                wave.enemy_dead()
                money += enemy.reward

        # Remove enemies that died or reached base
        enemies = [
            enemy
            for enemy in enemies
            if not enemy.reached_end() and not enemy.is_dead()
        ]

        # Game over
        if base_health <= 0:

            base_health = 0
            game_over = True

    # DRAWING

    screen.fill((30, 30, 30))

    # Draw path
    pygame.draw.lines(screen, (100, 100, 100), False, path, 30)

    # Draw base
    pygame.draw.rect(screen, (70, 120, 220), (930, 300, 60, 100))

    # Draw enemies
    for enemy in enemies:
        enemy.draw(screen)
    for tower in towers:
        tower.draw(screen)

    # Draw HUD
    hud.draw(screen, base_health, money, game_over)

    # Draw tower menu only when open
    if tower_menu_open:
        tower_select.draw(screen, money)

    if tower_is_selected["value"]:
        selected_tower_data = next(
            tower
            for tower in tower_types
            if tower["id"] == tower_is_selected["id"]
                            )
        draw_range_preview(screen, pygame.mouse.get_pos(), int(selected_tower_data["range"]))
        pygame.draw.circle(screen, (70, 120, 220), pygame.mouse.get_pos(), 20)

    pygame.display.flip()


pygame.quit()
