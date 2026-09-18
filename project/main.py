import pygame
from game.enemy import Enemy
from game.wave import Wave
from game.tower import Tower
pygame.init()

font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 100)

base_health = 100
game_over = False

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cyber Defense")

clock = pygame.time.Clock()

path = [
    (0, 350),
    (200, 350),
    (200, 150),
    (500, 150),
    (500, 500),
    (800, 500),
    (800, 350),
    (1000, 350)
]

enemies = []

wave = Wave(
    interval=1,
    duration=60,
    enemies=30
)

tower = Tower(
    (350,250),
    range=180,
    damage=20,
    cooldown=0.2
)
running = True

while running:
    dt = clock.tick(60) / 1000

    # Handle window events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Only update the game if it is not over
    if not game_over:

        wave.update(dt)
        tower.update(dt,enemies)
        # Spawn enemy
        if wave.should_spawn_enemy():
            enemies.append(
                Enemy(path, speed=120, health=100)
            )

            wave.enemy_spawned()

        # Update enemies
        for enemy in enemies:
            enemy.update(dt)

            if enemy.reached_end():
                base_health -= enemy.get_health()

        # Remove enemies that reached the base
        enemies = [
            enemy
            for enemy in enemies
            if not enemy.reached_end() and not enemy.is_dead()
        ]

        # Stop game if base dies
        if base_health <= 0:
            base_health = 0
            game_over = True

    # Draw background
    screen.fill((30, 30, 30))

    # Draw path
    pygame.draw.lines(
        screen,
        (100, 100, 100),
        False,
        path,
        30
    )

    # Draw base
    pygame.draw.rect(
        screen,
        (70, 120, 220),
        (930, 300, 60, 100)
    )

    # Draw enemies
    for enemy in enemies:
        enemy.draw(screen)

    # Draw base health
    health_text = font.render(
        f"Base Health: {base_health}",
        True,
        (255, 255, 255)
    )

    screen.blit(health_text, (20, 20))
    tower.draw(screen)
    # Draw game over text
    if game_over:
        lost_text = big_font.render(
            "YOU LOST",
            True,
            (255, 0, 0)
        )

        lost_rect = lost_text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )

        screen.blit(lost_text, lost_rect)

    pygame.display.flip()

pygame.quit()