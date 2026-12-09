
import json
from pathlib import Path

import pygame
from game.map import Map
from game.enemy_factory import create_enemy
from game.tower import Tower
from game.towers.freeze_tower import freeze_tower as FreezeTower
from game.wave import Wave
from ui.hud import HUD
from ui.tower_select import TowerSelectUI
from ui.tower_panel import TowerPanel


class Game:
    WIDTH = 1000
    HEIGHT = 700
    FPS = 60

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (
                self.WIDTH,
                self.HEIGHT,
            )
        )

        pygame.display.set_caption(
            "Cyber Defense"
        )

        self.clock = pygame.time.Clock()
        self.running = True

        # Game state
        self.base_health = 100
        self.money = 100
        self.game_over = False
        self.game_completed = False

        # Wave state
        self.wave_number = 0
        self.wave = None

        # Tower-selection state
        self.tower_menu_open = False
        self.selected_tower_id = None

        # Active game objects
        self.enemies = []
        self.towers = []

        self.tower_panel = TowerPanel(self.towers, None)

        # Enemy path
        # Updated enemy path (centered on track)
# Updated enemy path (centered on track)
# Enemy path: (X = horizontal position, Y = vertical position)
        self.path = [
            (0, 350),      # Entrance (X=0, Y=355)
            (195, 350),    # Turn 1: Stop going right at X=180, prepare to move UP
            (195, 150),    # Turn 2: Move UP to Y=150, prepare to move RIGHT
            (415, 150),    # Turn 3: Move RIGHT to X=415, prepare to move DOWN
            (415, 545),    # Turn 4: Move DOWN to Y=550, prepare to move RIGHT
            (690, 545),    # Turn 5: Move RIGHT to X=710, prepare to move UP
            (690, 280),    # Turn 6: Move UP to Y=275, prepare to move RIGHT
            (1000, 280),   # Exit right edge (X=1000, Y=275)
        ]

        # UI
        self.hud = HUD()
        self.map = Map(self.screen)
        # Load configuration
        self.tower_types = self.load_json(
            "towers.json"
        )["towers"]

        self.waves = self.load_json(
            "waves.json"
        )["waves"]

        self.tower_select = TowerSelectUI(
            self.tower_types
        )

        if not self.waves:
            raise RuntimeError(
                "No waves were found in waves.json."
            )

        self.wave = self.create_wave(
            self.wave_number
        )

    def load_json(self, filename):
        """
        Load a JSON file from the project's data directory.
        """

        project_root = (
            Path(__file__).resolve().parent.parent
        )

        file_path = (
            project_root
            / "data"
            / filename
        )

        with file_path.open(
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)

    def create_wave(self, wave_number):
        wave_data = self.waves[
            wave_number
        ]

        return Wave(
            wave_data["duration"],
            wave_data["enemy_data"],
        )

    def get_selected_tower_data(self):
        if self.selected_tower_id is None:
            return None

        for tower_data in self.tower_types:
            if (
                tower_data["id"]
                == self.selected_tower_id
            ):
                return tower_data

        return None

    def can_place_tower(self, position):
        mouse_x, mouse_y = position

        # Prevent placement over the open menu.
        if (
            self.tower_menu_open
            and mouse_y >= 600
        ):
            return False

        # Prevent placement too close to the path.
        for point_x, point_y in self.path:
            distance = (
                (mouse_x - point_x) ** 2
                + (mouse_y - point_y) ** 2
            ) ** 0.5

            if distance < 40:
                return False

        return True

    def create_tower(
        self,
        tower_data,
        position,
    ):
        """
        Create the proper tower class from its JSON ID.
        """

        tower_classes = {
            "freeze": FreezeTower,
        }

        tower_class = tower_classes.get(
            tower_data["id"],
            Tower,
        )

        return tower_class(
            position,
            tower_data["range"],
            tower_data["damage"],
            tower_data["cooldown"],
        )

    def place_selected_tower(self, position):
        tower_data = (
            self.get_selected_tower_data()
        )

        if tower_data is None:
            return

        if not self.can_place_tower(position):
            return

        cost = tower_data["cost"]

        if self.money < cost:
            print("Not enough money.")
            return

        new_tower = self.create_tower(
            tower_data,
            position,
        )

        self.towers.append(new_tower)
        self.money -= cost

        print(
            f'{tower_data["id"]} tower placed at '
            f"{position}"
        )

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                self.tower_menu_open = (
                    not self.tower_menu_open
                )

                self.selected_tower_id = None
                self.tower_select.clear_selection()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked_tower = self.tower_panel.find_hovered_tower(
                event.pos[0], event.pos[1], self.towers
            )

            if clicked_tower is not None:
                if self.tower_panel.selected_tower is clicked_tower:
                    self.tower_panel.selected_tower = None
                else:
                    self.tower_panel.selected_tower = clicked_tower
            elif self.selected_tower_id is not None:
                self.place_selected_tower(event.pos)
            else:
                self.tower_panel.selected_tower = None

        # Only send events to the tower menu
        # while the menu is open.
        if self.tower_menu_open:
            selected_tower = (
                self.tower_select.handle_event(
                    event
                )
            )

            if selected_tower is not None:
                self.selected_tower_id = (
                    selected_tower
                )

    def handle_events(self):
        for event in pygame.event.get():
            self.handle_event(event)

    def update_wave(self, dt):
        if self.wave.check_finished():
            next_wave_number = (
                self.wave_number + 1
            )

            if next_wave_number < len(
                self.waves
            ):
                self.wave_number = (
                    next_wave_number
                )

                self.wave = self.create_wave(
                    self.wave_number
                )

                print(
                    f"Starting wave "
                    f"{self.wave_number + 1}"
                )

            elif not self.enemies:
                self.game_completed = True
                print("All waves completed.")
                return

        self.wave.update(dt)

        enemy_type = (
            self.wave.get_enemy_to_spawn()
        )

        if enemy_type is not None:
            new_enemy = create_enemy(
                enemy_type,
                self,
                self.path,
                                )

            self.enemies.append(
                new_enemy
            )

            self.wave.enemy_spawned()

            print(
                f"Spawned: {enemy_type}"
            )

    def update_enemies(self, dt):
        for enemy in self.enemies:
            enemy.update(dt)

            if enemy.reached_end():
                self.base_health -= (
                    enemy.get_health()
                )

    def update_towers(self, dt):
        for tower in self.towers:
            tower.update(
                dt,
                self.enemies,
            )

    def remove_finished_enemies(self, dt):
        remaining_enemies = []

        for enemy in self.enemies:
            if enemy.is_dead(dt):
                self.wave.enemy_dead()
                self.money += enemy.reward

            elif not enemy.reached_end():
                remaining_enemies.append(
                    enemy
                )

        self.enemies = remaining_enemies

    def update(self, dt):
        if self.game_over:
            return

        if self.game_completed:
            return

        self.update_wave(dt)
        self.update_enemies(dt)
        self.update_towers(dt)
        self.remove_finished_enemies(dt)

        if self.base_health <= 0:
            self.base_health = 0
            self.game_over = True

    def draw_range_preview(
        self,
        position,
        tower_range,
    ):
        radius = int(tower_range)
        diameter = radius * 2

        range_surface = pygame.Surface(
            (
                diameter,
                diameter,
            ),
            pygame.SRCALPHA,
        )

        pygame.draw.circle(
            range_surface,
            (
                70,
                120,
                220,
                60,
            ),
            (
                radius,
                radius,
            ),
            radius,
        )

        self.screen.blit(
            range_surface,
            (
                position[0] - radius,
                position[1] - radius,
            ),
        )

    def draw_world(self):
        self.map.draw()
        #pygame.sprite.sprite
        # self.screen.fill(
        #     (
        #         30,
        #         30,
        #         30,
        #     )
        # )

        # # Path
        # pygame.draw.lines(
        #     self.screen,
        #     (
        #         100,
        #         100,
        #         100,
        #     ),
        #     False,
        #     self.path,
        #     30,
        # )

        # # Base
        # pygame.draw.rect(
        #     self.screen,
        #     (
        #         70,
        #         120,
        #         220,
        #     ),
        #     (
        #         930,
        #         300,
        #         60,
        #         100,
        #     ),
        # )

    def draw_objects(self):
        for enemy in self.enemies:
            enemy.draw(self.screen)

        for tower in self.towers:
            tower.draw(self.screen)

        mouse_x, mouse_y = pygame.mouse.get_pos()

        hovered_tower = self.tower_panel.find_hovered_tower(
            mouse_x, mouse_y, self.towers
        )

        self.tower_panel.draw_tower_hover(
            self.screen, hovered_tower
        )
    
    def draw_ui(self):
        self.hud.draw(
            self.screen,
            self.base_health,
            self.money,
            self.game_over,
        )

        if self.tower_menu_open:
            self.tower_select.draw(
                self.screen,
                self.money,
            )

        tower_data = (
            self.get_selected_tower_data()
        )

        if tower_data is not None:
            mouse_position = (
                pygame.mouse.get_pos()
            )

            self.draw_range_preview(
                mouse_position,
                tower_data["range"],
            )

            pygame.draw.circle(
                self.screen,
                (
                    70,
                    120,
                    220,
                ),
                mouse_position,
                20,
            )

        self.tower_panel.draw_stats_panel(self.screen)

    def draw(self):
        self.draw_world()
        self.draw_objects()
        self.draw_ui()

        pygame.display.flip()
    def append_enemy(self, enemy):
        self.enemies.append(enemy)
    def run(self):
        while self.running:
            dt = (
                self.clock.tick(self.FPS)
                / 1000.0
            )

            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()