import pygame


def show_main_menu(screen):
    width, height = screen.get_size()
    center_x = width // 2
    center_y = height // 2

    title_font = pygame.font.Font(None, 104)
    button_font = pygame.font.Font(None, 42)
    clock = pygame.time.Clock()

    title = title_font.render("Cyber Defense", True, (100, 235, 255))
    title_rect = title.get_rect(center=(center_x, center_y - 130))

    start_button = pygame.Rect(0, 0, 240, 60)
    start_button.center = (center_x, center_y + 10)

    exit_button = pygame.Rect(0, 0, 240, 60)
    exit_button.center = (center_x, center_y + 90)

    buttons = [
        (start_button, button_font.render("Start", True, (245, 250, 255))),
        (exit_button, button_font.render("Exit", True, (245, 250, 255))),
    ]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_RETURN:
                    return True

            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if start_button.collidepoint(event.pos):
                    return True
                if exit_button.collidepoint(event.pos):
                    return False

        screen.fill((10, 18, 30))
        screen.blit(title, title_rect)

        mouse_pos = pygame.mouse.get_pos()
        for rect, label in buttons:
            fill = (25, 83, 108) if rect.collidepoint(mouse_pos) else (19, 40, 58)
            pygame.draw.rect(screen, fill, rect, border_radius=10)
            pygame.draw.rect(
                screen, (65, 190, 215), rect, width=2, border_radius=10
            )
            screen.blit(label, label.get_rect(center=rect.center))

        pygame.display.flip()
        clock.tick(60)