'''
Logan Eyrich
Chapter 12
Difficulty: /10
'''

import pygame
pygame.init()

screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Rocket")
clock = pygame.time.Clock()

rocket = pygame.Rect(575, 360, 50, 80)

running = True
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	keys = pygame.key.get_pressed()
	if keys[pygame.K_LEFT]:
		rocket.x -= 5
	if keys[pygame.K_RIGHT]:
		rocket.x += 5
	if keys[pygame.K_UP]:
		rocket.y -= 5
	if keys[pygame.K_DOWN]:
		rocket.y += 5

	rocket.clamp_ip(screen.get_rect())

	screen.fill((15, 20, 45))
	pygame.draw.polygon(screen, (220, 225, 235), [
		(rocket.centerx, rocket.top),
		(rocket.right, rocket.bottom - 12),
		(rocket.centerx, rocket.bottom),
		(rocket.left, rocket.bottom - 12),
	])
	pygame.draw.polygon(screen, (90, 180, 230), [
		(rocket.centerx, rocket.top + 16),
		(rocket.centerx + 9, rocket.top + 34),
		(rocket.centerx - 9, rocket.top + 34),
	])
	pygame.display.flip()
	clock.tick(60)

pygame.quit()
