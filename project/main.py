import pygame

from game.game import Game
from ui.menu import show_main_menu


def main():
    game = Game()

    if show_main_menu(game.screen):
        game.clock.tick()
        game.run()
    else:
        pygame.quit()


if __name__ == "__main__":
    main()