import pygame


class HUD:
    def __init__(self):
        # Fonts used by the HUD
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 100)

    def draw(self, screen, base_health, money, game_over):
        # Base health text
        health_text = self.font.render(
            f"Base Health: {base_health}", True, (255, 255, 255)
        )

        # Money text
        money_text = self.font.render(f"Money: ${money}", True, (255, 255, 255))

        screen.blit(health_text, (20, 20))
        screen.blit(money_text, (20, 55))

        # Game over message
        if game_over:
            lost_text = self.big_font.render("YOU LOST", True, (255, 0, 0))

            lost_rect = lost_text.get_rect(
                center=(screen.get_width() // 2, screen.get_height() // 2)
            )

            screen.blit(lost_text, lost_rect)
