import json
from pathlib import Path

import pygame

# Local Imports
from game.map import Map
from game.enemies.boss_30 import Boss30
from game.enemy_factory import create_enemy
from game.sprites import load_sprite
from game.tower import Tower
from game.towers.freeze_tower import freeze_tower as FreezeTower
from game.wave import Wave
from ui.end_screen import EndScreen
from ui.hud import HUD
from ui.tower_select import TowerSelectUI
from ui.tower_panel import TowerPanel


class Game:
    """
    Game class that manages the game state, including the player, enemies, towers, and waves.
    Also handles the game loop, events, and rendering.
    """

    WIDTH = 1000
    HEIGHT = 700
    FPS = 60

    def __init__(self):
        pygame.init()  # initialize pygame

        self.screen = pygame.display.set_mode(
            (
                self.WIDTH,
                self.HEIGHT,
            )
        )  # set screen width and height

        pygame.display.set_caption("Syn-Attacks: Tower Defense")

        self.clock = (
            pygame.time.Clock()
        )  # create a clock object to manage the frame rate
        self.running = True

        # Enemy path
        self.path = [
            (0, 350),  # Entrance (X=0, Y=355)
            (195, 350),  # Turn 1: Stop going right at X=180, prepare to move UP
            (195, 150),  # Turn 2: Move UP to Y=150, prepare to move RIGHT
            (415, 150),  # Turn 3: Move RIGHT to X=415, prepare to move DOWN
            (415, 545),  # Turn 4: Move DOWN to Y=550, prepare to move RIGHT
            (690, 545),  # Turn 5: Move RIGHT to X=710, prepare to move UP
            (690, 280),  # Turn 6: Move UP to Y=275, prepare to move RIGHT
            (1000, 280),  # Exit right edge (X=1000, Y=275)
        ]

        # this part was made with the help of chatgpt and then edited to align to fix small path bugs, it was a bit confusing to get the path right, but it works now

        # UI
        self.hud = HUD()
        self.map = Map(self.screen)
        self.end_screen = EndScreen(self.screen.get_size())
        # Load config json files
        self.tower_types = self.load_json("towers.json")["towers"]

        self.waves = self.load_json("waves.json")["waves"]

        self.tower_select = TowerSelectUI(
            self.tower_types
        )  # create a TowerSelectUI instance with the tower types loaded from the JSON file

        if not self.waves:
            raise RuntimeError(
                "No waves were found in waves.json."
            )  # check just to ensure if waves are loaded properly, if not raise an error

        self.reset()

    def reset(self):
        # Game state
        self.base_health = 100
        self.money = 100
        self.game_over = False
        self.game_completed = False

        # Wave state
        self.wave_number = 0
        self.wave = self.create_wave(self.wave_number)

        # Tower-selection state
        self.tower_menu_open = False
        self.selected_tower_id = None
        self.tower_select.clear_selection()

        # Active game objects
        self.enemies = []
        self.towers = []
        self.tower_panel = TowerPanel(self.towers, None)

    def load_json(self, filename):
        """
        Helper function to load a JSON file from the project's data directory.
        """

        project_root = Path(__file__).resolve().parent.parent

        file_path = project_root / "data" / filename

        with file_path.open(
            "r",  # read mode
            encoding="utf-8",
        ) as file:
            return json.load(
                file
            )  # load the JSON data from the file and return it as a Python dictionary

    def create_wave(self, wave_number):
        wave_data = self.waves[wave_number]

        return Wave(
            wave_data["duration"],
            wave_data["enemy_data"],
        )  # create a new Wave instance using the duration and enemy data from the wave_data dictionary

    def get_selected_tower_data(self):
        if self.selected_tower_id is None:
            return None  # return none if no tower is selected

        for tower_data in self.tower_types:
            if tower_data["id"] == self.selected_tower_id:
                return tower_data  # return the tower data for the selected tower ID

        return None

    def can_place_tower(self, position):
        mouse_x, mouse_y = position

        # Prevent placement over the open menu.
        if self.tower_menu_open and mouse_y >= 600:
            return False

        # Prevent placement too close to the path.
        for point_x, point_y in self.path:
            distance = (
                (mouse_x - point_x)
                ** 2  # calculate the distance between the mouse position and each point in the path using the Pythagorean theorem
                + (mouse_y - point_y) ** 2  # same story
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
        }  # if the tower has a special tower subclass, add it here, otherwise it will default to the base Tower class

        tower_class = tower_classes.get(
            tower_data["id"],
            Tower,
        )  # get the tower class from the tower_classes dictionary, defaulting to the base Tower class if the ID is not found

        tower = tower_class(
            position,
            tower_data["range"],
            tower_data["damage"],
            tower_data["cooldown"],
        )  # create a new instance of the tower class using the position, range, damage, and cooldown from the tower_data dictionary
        tower.sprite_name = tower_data["sprite"]
        return tower

    def place_selected_tower(self, position):
        """
        Place the selected tower at the given position if possible.
        Args:
            position (tuple): The (x, y) position to place the tower.
        """
        tower_data = self.get_selected_tower_data()  # grab tower data for the id

        if tower_data is None:
            return

        if not self.can_place_tower(position):
            return

        cost = tower_data[
            "cost"
        ]  # grab cost for the tower so that we can check if they have enough money and subtract the neccesary amount

        if self.money < cost:
            print("Not enough money.")
            return

        new_tower = self.create_tower(
            tower_data,
            position,
        )

        self.towers.append(new_tower)  # add tower to the game loops local towers list
        self.money -= cost

        print(f'{tower_data["id"]} tower placed at ' f"{position}")

    def handle_event(self, event):
        """
        Handle a single Pygame event. Programmed events include quitting the game, opening/closing the tower menu, selecting a tower, and placing a tower.
        Args:
            event (pygame.event.Event): The event to handle.
        """
        if event.type == pygame.QUIT:
            self.running = False
            return

        if self.game_over or self.game_completed:
            action = self.end_screen.handle_event(event)
            if action == "replay":
                self.reset()
            elif action == "quit":
                self.running = False
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                self.tower_menu_open = not self.tower_menu_open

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
            selected_tower = self.tower_select.handle_event(event)

            if selected_tower is not None:
                self.selected_tower_id = selected_tower

    def handle_events(self):
        """
        Handle all Pygame events for the current frame."""
        for event in pygame.event.get():
            self.handle_event(event)  # handle each event using the handle_event method

    def update_wave(self, dt):
        """Updates the current wave, checks if its finished, and spawns enemies if neccessary."""
        # The final wave stays active until the boss fight resolves.
        if self.wave_number + 1 < len(self.waves) and self.wave.check_finished(
            not self.enemies
        ):
            self.wave_number += 1
            self.wave = self.create_wave(self.wave_number)
            print(f"Starting wave {self.wave_number + 1}")

        self.wave.update(dt)  # Update the current wave's timers and spawning logic

        enemy_type = (
            self.wave.get_enemy_to_spawn()
        )  # Get the type of enemy to spawn from the current wave, if any, and spawn it if necessary

        if enemy_type is not None:
            new_enemy = create_enemy(
                enemy_type,
                self.path,
                game=self,
            )

            self.enemies.append(new_enemy)

            self.wave.enemy_spawned()

            print(f"Spawned: {enemy_type}")

    def update_enemies(self, dt):
        """Move surviving enemies. The boss can add reinforcements during its update."""
        for enemy in self.enemies[:]:
            if not enemy.is_dead():
                enemy.update(dt)

    def update_towers(self, dt):
        """Updates all towers in the game, allowing them to attack enemies within their range."""
        for tower in self.towers:
            tower.update(
                dt,
                self.enemies,
            )

    def remove_finished_enemies(self):
        """Removes dead or finished enemies from the game, rewarding the player with money for each defeated enemy."""
        remaining_enemies = []
        boss_defeated = False

        for enemy in self.enemies:
            if enemy.is_dead():
                self.money += enemy.reward
                if isinstance(enemy, Boss30):
                    boss_defeated = True
            elif enemy.reached_end():
                if isinstance(enemy, Boss30):
                    self.base_health = 0
                else:
                    self.base_health -= enemy.get_health()
            else:
                remaining_enemies.append(enemy)

        self.enemies = remaining_enemies
        return boss_defeated

    def update(self, dt):
        """Updates the game state for the current frame, including waves, enemies, towers, and checking for game over conditions."""
        if self.game_over:
            return

        if self.game_completed:
            return
        # Update the current wave, enemies, and towers, and remove any finished enemies. Check if the base health has reached zero to determine if the game is over.
        self.update_wave(dt)
        self.update_towers(dt)
        self.update_enemies(dt)
        boss_defeated = self.remove_finished_enemies()

        if self.base_health <= 0:
            self.base_health = 0
            self.game_over = True
        elif boss_defeated:
            self.game_completed = True

    def draw_range_preview(
        self,
        position,
        tower_range,
    ):
        """Draws a semi-transparent circle around the mouse position to preview the range of the selected tower."""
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
        """Draws game map"""
        self.map.draw()

    def draw_objects(self):
        """Draws all game objects, including enemies and towers. Excluding UI elements and map, which are drawn separately."""
        for enemy in self.enemies:
            enemy.draw(self.screen)

        for tower in self.towers:
            tower.draw(self.screen)

        mouse_x, mouse_y = pygame.mouse.get_pos()  # get the current mouse position

        hovered_tower = self.tower_panel.find_hovered_tower(
            mouse_x, mouse_y, self.towers
        )  # find the tower that the mouse is currently hovering over, if any

        self.tower_panel.draw_tower_hover(
            self.screen, hovered_tower
        )  # draw a highlight around the tower that the mouse is hovering over, if any

    def draw_ui(self):
        """Draws the game's user interface, including the HUD, tower selection menu, and tower stats panel."""
        self.hud.draw(
            self.screen,
            self.base_health,
            self.money,
            self.wave_number + 1,
            len(self.waves),
        )

        if self.tower_menu_open:
            self.tower_select.draw(
                self.screen,
                self.money,
            )  # draw the tower selection menu with the current money

        tower_data = self.get_selected_tower_data()

        if tower_data is not None:
            mouse_position = pygame.mouse.get_pos()

            self.draw_range_preview(
                mouse_position,
                tower_data["range"],
            )  # draw a preview of the selected tower's range at the current mouse position

            sprite = load_sprite(tower_data["sprite"], 40)
            self.screen.blit(sprite, sprite.get_rect(center=mouse_position))

        self.tower_panel.draw_stats_panel(self.screen)

    def draw(self):
        """Calls all the draw methods to render the game world, objects, and UI elements to the screen. Better for organization and readability."""
        self.draw_world()
        self.draw_objects()
        self.draw_ui()
        if self.game_over or self.game_completed:
            self.end_screen.draw(self.screen, won=self.game_completed)

        pygame.display.flip()  # . flip updates the full display surface to the screen

    def run(self):
        """Main game loop. Calls the handle_events, update, and draw methods in a loop until the game is quit."""
        while self.running:
            dt = (
                self.clock.tick(
                    self.FPS
                )  # limit the frame rate to the specified FPS and get the time since the last frame in milliseconds
                / 1000.0  # convert milliseconds to seconds for delta time
            )
            # everything is technically under all three of these methods, but this is just for organization and readability
            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()  # Quit pygame when the game loop ends
