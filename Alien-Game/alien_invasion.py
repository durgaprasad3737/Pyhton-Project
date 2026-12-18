"""In Alien Invasion, the player controls a rocket ship that appears at the bottom centre of the screen. The player can move the ship left and right using the arrow keys and shoot bullets using the spacebar.

When the game begins, a fleet of aliens fills the sky and moves across and down the screen. The player must shoot and destroy the aliens. Once all the aliens have been destroyed, a new fleet appears and moves faster than the previous fleet.

If an alien hits the player's ship or reaches the bottom of the screen, the player loses a ship. If the player loses three ships, the game ends."""


import sys
import pygame
from settings import Settings
from ship import Ship

class AlienInvasion:
    """Overall class to manage game assets and behaviour."""

    def __init__(self):
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)

    def run_game(self):
        """Start the main loop of the game."""
        while True:
            # Watch for keyboard and mouse events.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # Redraw the screen during each pass.
            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()

            # Make the latest drawing visible.
            pygame.display.flip()


ai_game = AlienInvasion()
ai_game.run_game()


