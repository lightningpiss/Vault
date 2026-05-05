import pygame
import sys

pygame.init()

width = 800
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Move the Circle")

clock = pygame.time.Clock()

# Circle properties
x = width // 2
y = height // 2
radius = 30
speed = 5
color = (0, 200, 255)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move with arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x - radius > 0:
        x -= speed
    if keys[pygame.K_RIGHT] and x + radius < width:
        x += speed
    if keys[pygame.K_UP] and y - radius > 0:
        y -= speed
    if keys[pygame.K_DOWN] and y + radius < height:
        y += speed

    # Draw
    screen.fill((0, 120, 200))
    pygame.draw.circle(screen, color, (x, y), radius)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
