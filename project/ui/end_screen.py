import pygame


class EndScreen:
    def __init__(self, size):
        # Initialize the end screen with the given size.
        self.center = (size[0] // 2, size[1] // 2)
        self.panel = pygame.Rect(0, 0, 520, 280)
        self.panel.center = self.center
        self.shade = pygame.Surface(size, pygame.SRCALPHA)
        self.shade.fill((7, 13, 23, 190))
        # Fonts
        title_font = pygame.font.Font(None, 84)
        text_font = pygame.font.Font(None, 32)
        self.win_title = title_font.render("You Won!", True, (100, 235, 255))
        self.loss_title = title_font.render("You Lost!", True, (255, 144, 130))
        self.note = text_font.render(
            "More levels will be coming soon.", True, (218, 229, 242)
        )

        self.buttons = {}
        for action, offset in (("replay", -102), ("quit", 102)):
            rect = pygame.Rect(0, 0, 180, 54)
            rect.center = (self.center[0] + offset, self.center[1] + 74)
            label = text_font.render(action.capitalize(), True, (245, 250, 255))
            self.buttons[action] = (rect, label)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                return "replay"
            if event.key == pygame.K_ESCAPE:
                return "quit"

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            for action, (
                rect,
                _,
            ) in (
                self.buttons.items()
            ):  # Check if the mouse click is within any button's rectangle
                if rect.collidepoint(event.pos):
                    return action

        return None

    def draw(self, screen, won):
        """Draws the end screen on the given screen surface. The 'won' parameter determines whether to display the win or loss message."""
        screen.blit(self.shade, (0, 0))
        pygame.draw.rect(screen, (10, 18, 30), self.panel, border_radius=16)
        pygame.draw.rect(screen, (65, 190, 215), self.panel, width=2, border_radius=16)

        x, y = self.center
        title = self.win_title if won else self.loss_title
        screen.blit(title, title.get_rect(center=(x, y - 64)))
        screen.blit(self.note, self.note.get_rect(center=(x, y - 8)))

        mouse_pos = pygame.mouse.get_pos()
        for rect, label in self.buttons.values():
            fill = (25, 83, 108) if rect.collidepoint(mouse_pos) else (19, 40, 58)
            pygame.draw.rect(screen, fill, rect, border_radius=10)
            pygame.draw.rect(screen, (65, 190, 215), rect, width=2, border_radius=10)
            screen.blit(label, label.get_rect(center=rect.center))
