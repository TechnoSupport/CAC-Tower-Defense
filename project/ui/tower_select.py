import pygame

from game.sprites import load_sprite


class TowerSelectUI:
    """
    Displays a scalable list of tower buttons.
    uses info loaded from towers.json ( loaded in main . py )
    """

    def __init__(self, towers, x=20, y=620, button_width=150, button_height=60, gap=10):
        self.towers = towers

        self.x = x
        self.y = y

        self.button_width = button_width
        self.button_height = button_height
        self.gap = gap

        self.font = pygame.font.Font(None, 28)
        self.small_font = pygame.font.Font(None, 22)

        self.selected_tower = None

        # Stores the clickable rectangles
        self.buttons = []

        self.create_buttons()

    def create_buttons(self):
        """
        Creates a button rectangle for every tower.
        """

        self.buttons = []

        for index, tower in enumerate(self.towers):

            button_x = self.x + index * (self.button_width + self.gap)

            button_rect = pygame.Rect(
                button_x, self.y, self.button_width, self.button_height
            )

            self.buttons.append({"rect": button_rect, "tower": tower})

    def handle_event(self, event):
        """
        Checks for tower selection.

        Returns the selected tower dictionary
        if a tower was clicked.

        Otherwise returns None.
        """

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_pos = event.pos

                for button in self.buttons:

                    if button["rect"].collidepoint(mouse_pos):

                        self.selected_tower = button["tower"]

                        return self.selected_tower["id"]

        return None

    def draw(self, screen, money):
        """
        Draws all tower buttons.
        """

        for button in self.buttons:

            rect = button["rect"]
            tower = button["tower"]

            can_afford = money >= tower["cost"]

            # Different color if player cannot afford tower
            if can_afford:
                color = (70, 120, 220)
            else:
                color = (80, 80, 80)

            # Highlight selected tower
            if self.selected_tower == tower:
                pygame.draw.rect(screen, (255, 255, 255), rect.inflate(6, 6), 3)

            pygame.draw.rect(screen, color, rect)

            # Tower name
            name_text = self.font.render(tower["name"], True, (255, 255, 255))

            # Tower cost
            cost_text = self.small_font.render(
                f"${tower['cost']}", True, (255, 255, 255)
            )

            screen.blit(name_text, (rect.x + 10, rect.y + 8))

            screen.blit(cost_text, (rect.x + 10, rect.y + 35))
            sprite = load_sprite(tower["sprite"], 36)
            screen.blit(
                sprite, sprite.get_rect(midright=(rect.right - 10, rect.centery))
            )

    def get_selected_tower(self):
        """Returns the currently selected tower."""
        return self.selected_tower

    def clear_selection(self):
        """Clears the current tower selection."""
        self.selected_tower = None
