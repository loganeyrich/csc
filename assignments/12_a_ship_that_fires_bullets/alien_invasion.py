'''
Logan Eyrich
Chapter 12
Difficulty: 9/10
'''

import os
import sys
import pygame
from ship import Ship

class AlienInvasion:

    def __init__(self):
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Alien Invasion")
        self.ship = Ship(self)

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill((230, 230, 230))
            self.ship.blitme()
            pygame.display.flip()

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()