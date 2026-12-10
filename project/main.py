import pygame

from game.game import Game
from ui.menu import show_main_menu


def main():
    game = Game()
    # Run the main menu and start the game if the player chooses to start
    if show_main_menu(game.screen):
        game.clock.tick()
        game.run()  # Start the game loop
    else:
        pygame.quit()  # Quit pygame if the player chooses to exit from the main menu
        return


if __name__ == "__main__":
    main()
