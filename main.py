#!/usr/bin/env python3
"""
Shooting Game - Main Entry Point

A simple shooting game built with Pygame where the player controls a ship
and shoots bullets at targets. This file serves as the main entry point
for the game application.

Author: Shooting-Game Team
"""

import pygame
import sys
from typing import List

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Player Constants
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 50
PLAYER_SPEED = 5
PLAYER_START_X = 375
PLAYER_START_Y = 500

# Bullet Constants
BULLET_WIDTH = 5
BULLET_HEIGHT = 10
BULLET_SPEED = -7
BULLET_COOLDOWN = 250  # milliseconds between shots


class Game:
    """Main game class that handles initialization, game loop, and cleanup."""

    def __init__(self):
        """Initialize the game environment and assets."""
        # Screen setup
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Shooting Game")

        # Clock for FPS control
        self.clock = pygame.time.Clock()

        # Game state
        self.running = True
        self.score = 0
        self.bullets_fired = 0

        # Player setup
        self.player = pygame.Rect(
            PLAYER_START_X,
            PLAYER_START_Y,
            PLAYER_WIDTH,
            PLAYER_HEIGHT
        )

        # Bullet management
        self.bullets: List[pygame.Rect] = []
        self.last_shot_time = 0

        # Font for displaying score
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def handle_events(self) -> None:
        """Handle all game events including quit and keyboard input."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def handle_player_input(self) -> None:
        """Handle player movement and shooting controls."""
        keys = pygame.key.get_pressed()

        # Player movement - left and right
        if keys[pygame.K_LEFT] and self.player.left > 0:
            self.player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and self.player.right < SCREEN_WIDTH:
            self.player.x += PLAYER_SPEED

        # Player shooting - with cooldown to prevent spam
        if keys[pygame.K_SPACE]:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_shot_time > BULLET_COOLDOWN:
                self.shoot_bullet()
                self.last_shot_time = current_time

    def shoot_bullet(self) -> None:
        """Create a new bullet at the player's current position."""
        bullet = pygame.Rect(
            self.player.centerx - BULLET_WIDTH // 2,
            self.player.top,
            BULLET_WIDTH,
            BULLET_HEIGHT
        )
        self.bullets.append(bullet)
        self.bullets_fired += 1

    def update_bullets(self) -> None:
        """Update bullet positions and remove bullets that leave the screen."""
        for bullet in self.bullets[:]:
            bullet.y += BULLET_SPEED

            # Remove bullets that go off screen
            if bullet.bottom < 0:
                self.bullets.remove(bullet)

    def update(self) -> None:
        """Update game state including player input and bullet positions."""
        self.handle_player_input()
        self.update_bullets()

    def render(self) -> None:
        """Render all game objects and UI elements to the screen."""
        # Clear screen with white background
        self.screen.fill(WHITE)

        # Draw player (black square)
        pygame.draw.rect(self.screen, BLACK, self.player)

        # Draw all bullets (red rectangles)
        for bullet in self.bullets:
            pygame.draw.rect(self.screen, RED, bullet)

        # Draw score and game stats
        self.draw_ui()

        # Update display
        pygame.display.flip()

    def draw_ui(self) -> None:
        """Draw score and game statistics on the screen."""
        # Score display
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))

        # Bullets fired counter
        bullets_text = self.small_font.render(
            f"Bullets: {self.bullets_fired}",
            True,
            BLACK
        )
        self.screen.blit(bullets_text, (10, 50))

        # Active bullets on screen
        active_bullets_text = self.small_font.render(
            f"Active: {len(self.bullets)}",
            True,
            BLACK
        )
        self.screen.blit(active_bullets_text, (10, 75))

        # Controls help text
        help_text = self.small_font.render(
            "Controls: Arrow Keys to move, SPACE to shoot, ESC to quit",
            True,
            BLUE
        )
        self.screen.blit(help_text, (10, SCREEN_HEIGHT - 30))

    def run(self) -> None:
        """Main game loop that handles events, updates, and rendering."""
        while self.running:
            # Handle events
            self.handle_events()

            # Update game state
            self.update()

            # Render everything
            self.render()

            # Maintain consistent frame rate
            self.clock.tick(FPS)

        # Cleanup when game loop ends
        self.cleanup()

    def cleanup(self) -> None:
        """Clean up resources and quit the game properly."""
        pygame.quit()
        sys.exit()


def main():
    """Entry point for the Shooting Game application."""
    try:
        # Create and run the game
        game = Game()
        game.run()
    except Exception as e:
        # Handle any unexpected errors gracefully
        print(f"An error occurred: {e}", file=sys.stderr)
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
