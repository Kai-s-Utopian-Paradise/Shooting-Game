import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Shooting Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Player setup
player = pygame.Rect(375, 500, 50, 50)  # x, y, width, height
player_speed = 5

# Bullet setup
bullets = []
bullet_speed = -7
BULLET_WIDTH = 5
BULLET_HEIGHT = 10

# Clock
clock = pygame.time.Clock()

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < SCREEN_WIDTH:
        player.x += player_speed
    if keys[pygame.K_SPACE]:  # Shoot bullet
        bullets.append(pygame.Rect(player.centerx - BULLET_WIDTH // 2, player.top, BULLET_WIDTH, BULLET_HEIGHT))

    # Update bullets
    for bullet in bullets[:]:
        bullet.y += bullet_speed
        if bullet.bottom < 0:  # Remove bullets that leave the screen
            bullets.remove(bullet)

    # Drawing everything
    screen.fill(WHITE)  # Clear screen
    pygame.draw.rect(screen, BLACK, player)  # Draw player
    for bullet in bullets:
        pygame.draw.rect(screen, RED, bullet)  # Draw bullets

    pygame.display.flip()  # Update display
    clock.tick(60)  # Maintain 60 FPS