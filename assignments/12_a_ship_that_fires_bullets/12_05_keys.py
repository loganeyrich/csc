'''
Logan Eyrich
Chapter 12
Difficulty: /10
'''

import sys
import pygame

def run_game():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("12-5. Keys")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                print(event.key)

        pygame.display.flip()

if __name__ == '__main__':
    run_game()