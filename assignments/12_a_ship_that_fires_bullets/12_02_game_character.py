'''
Logan Eyrich
Chapter 12
Difficulty: 9/10
'''

import pygame
from pathlib import Path

class Character:

  def __init__(self, game):
    self.screen = game.screen
    self.screen_rect = game.screen.get_rect()

    image_path = Path(__file__).resolve().with_name("sora.webp")
    self.image = pygame.image.load(str(image_path)).convert_alpha()

    self.rect = self.image.get_rect()
    self.rect.center = self.screen_rect.center

  def blitme(self):
    self.screen.blit(self.image, self.rect)