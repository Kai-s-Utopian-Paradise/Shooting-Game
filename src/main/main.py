"""
Main game file for the Shooting Game.

This is the entry point for the game. Run this file to start the game.

Requirements:
    - Python 3.x
    - pygame (install with: pip install pygame)

To run:
    python main.py
"""

import pygame
import sys

# Initialize Pygame
pygame.init()

# ============================================================================
# CONSTANTS
# ============================================================================

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Player settings
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 50
PLAYER_SPEED = 5
PLAYER_START_X = (SCREEN_WIDTH - PLAYER_WIDTH) // 2
PLAYER_START_Y = SCREEN_HEIGHT - 100

# Bullet settings
BULLET_WIDTH = 5
BULLET_HEIGHT = 10
BULLET_SPEED = 7
BULLET_COOLDOWN = 250  # milliseconds between shots

# FPS
FPS = 60

# ============================================================================
# CLASSES
# ============================================================================

class Player:
    """Player class representing the player's spaceship."""
    
    def __init__(self, x, y, width, height, speed):
        """Initialize the player."""
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed
        self.last_shot = 0
    
    def move(self, keys):
        """Handle player movement based on keyboard input."""
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < SCREEN_HEIGHT:
            self.rect.y += self.speed
    
    def shoot(self, current_time):
        """Create a bullet if cooldown has passed."""
        if current_time - self.last_shot > BULLET_COOLDOWN:
            self.last_shot = current_time
            return Bullet(self.rect.centerx - BULLET_WIDTH // 2, self.rect.top)
        return None
    
    def draw(self, screen):
        """Draw the player on the screen."""
        pygame.draw.rect(screen, BLACK, self.rect)


class Bullet:
    """Bullet class representing a projectile."""
    
    def __init__(self, x, y):
        """Initialize the bullet."""
        self.rect = pygame.Rect(x, y, BULLET_WIDTH, BULLET_HEIGHT)
        self.speed = -BULLET_SPEED
    
    def update(self):
        """Update bullet position."""
        self.rect.y += self.speed
    
    def is_off_screen(self):
        """Check if bullet has left the screen."""
        return self.rect.bottom < 0
    
    def draw(self, screen):
        """Draw the bullet on the screen."""
        pygame.draw.rect(screen, RED, self.rect)


class Game:
    """Main game class that manages the game loop and state."""
    
    def __init__(self):
        """Initialize the game."""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Shooting Game")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Game objects
        self.player = Player(PLAYER_START_X, PLAYER_START_Y, 
                            PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_SPEED)
        self.bullets = []
    
    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
    
    def update(self):
        """Update game state."""
        # Get keyboard input
        keys = pygame.key.get_pressed()
        
        # Update player
        self.player.move(keys)
        
        # Handle shooting
        if keys[pygame.K_SPACE]:
            bullet = self.player.shoot(pygame.time.get_ticks())
            if bullet:
                self.bullets.append(bullet)
        
        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
    
    def draw(self):
        """Draw all game objects."""
        # Clear screen
        self.screen.fill(WHITE)
        
        # Draw player
        self.player.draw(self.screen)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(self.screen)
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        print("Starting Shooting Game...")
        print("Controls:")
        print("  Arrow Keys - Move")
        print("  Spacebar - Shoot")
        print("  ESC - Quit")
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        self.quit()
    
    def quit(self):
        """Clean up and quit the game."""
        print("Thanks for playing!")
        pygame.quit()
        sys.exit()


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Main function to start the game."""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error: {e}")
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
