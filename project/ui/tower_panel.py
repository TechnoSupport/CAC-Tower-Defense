import pygame

from game.sprites import load_sprite


class TowerPanel:
    def __init__(self, towers, draw):
        self.towers = towers
        self.draw = draw
        self.selected_tower = None

    def find_hovered_tower(self, mouse_x, mouse_y, towers):
        "Returns the hovered tower"
        hovered_tower = None

        for tower in towers:
            dx = mouse_x - tower.position_x
            dy = mouse_y - tower.position_y

            distance = (dx**2 + dy**2) ** 0.5

            if distance <= tower.radius:
                hovered_tower = tower
                break

        return hovered_tower

    def draw_tower_hover(self, screen, hovered_tower):
        """Draws the circle around the tower when hovered"""
        if hovered_tower is not None:
            pygame.draw.circle(
                screen,
                (0, 255, 0),
                (int(hovered_tower.position_x), int(hovered_tower.position_y)),
                hovered_tower.radius,
                2,
            )

    def draw_stats_panel(self, screen):
        """Draws the stats panel at the top right when hovered"""
        tower = self.selected_tower
        if tower is None:
            return

        stats_panel = pygame.draw.rect(screen, (80, 80, 80), (790, 10, 200, 100))
        sprite = load_sprite(tower.sprite_name, 40)
        screen.blit(
            sprite,
            sprite.get_rect(center=(stats_panel.right - 30, stats_panel.centery)),
        )

        font = pygame.font.Font(None, 24)
        for y, text in zip(
            (20, 45, 70),
            (
                f"Damage: {tower.damage}",
                f"Range: {tower.range}",
                f"Cooldown: {tower.cooldown}",
            ),
        ):
            screen.blit(font.render(text, True, (255, 255, 255)), (800, y))
