'''
Logan Eyrich
Chapter 12 
Difficulty: 2/10
'''

import sys
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Blue Sky")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    # Fill the screen with blue (Red, Green, Blue)
    screen.fill((135, 206, 235))
    pygame.display.flip()