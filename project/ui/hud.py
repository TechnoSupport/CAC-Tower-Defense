import pygame


class HUD:
    def __init__(self):
        # Fonts used by the HUD
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def draw(self, screen, base_health, money, wave_number, total_waves):
        """Draws hud to the screen"""
        # Base health text
        health_text = self.font.render(
            f"Base Health: {base_health}", True, (255, 255, 255)
        )

        # Money text
        money_text = self.font.render(f"Money: ${money}", True, (255, 255, 255))

        screen.blit(health_text, (20, 20))
        screen.blit(money_text, (20, 55))

        wave_text = self.font.render(f"Wave {wave_number}/{total_waves}", True, (255, 255, 255))
        controls = self.small_font.render("E  Tower menu", True, (255, 255, 255))
        screen.blit(wave_text, wave_text.get_rect(midtop=(screen.get_width() // 2, 20)))
        screen.blit(controls, (20, 92))
