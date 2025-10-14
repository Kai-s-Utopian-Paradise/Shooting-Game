import pygame
import sys
import os

# Add the parent directory to the path so we can import from other modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from player.player import Player

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)  # Sky blue background

# Set up the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Shooting Game")

# Clock for controlling the frame rate
clock = pygame.time.Clock()


class Game:
    """Main game class that manages the game state and loop."""
    
    def __init__(self):
        self.screen = screen
        self.clock = clock
        self.running = True
        
        # Initialize game objects
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Game state
        self.score = 0
        self.font = pygame.font.Font(None, 36)
    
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
        # Get current key states for continuous input
        keys = pygame.key.get_pressed()
        
        # Update player
        self.player.handle_input(keys)
        self.player.update()
    
    def draw(self):
        """Draw everything on the screen."""
        # Clear screen with background color
        self.screen.fill(BLUE)
        
        # Draw game objects
        self.player.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        # Update display
        pygame.display.flip()
    
    def draw_ui(self):
        """Draw the user interface."""
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Draw controls (temporary, for testing)
        controls_text = [
            "Controls:",
            "Arrow Keys - Move",
            "Space - Shoot",
            "ESC - Quit"
        ]
        
        for i, text in enumerate(controls_text):
            rendered_text = pygame.font.Font(None, 24).render(text, True, WHITE)
            self.screen.blit(rendered_text, (SCREEN_WIDTH - 150, 10 + i * 25))
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        self.quit()
    
    def quit(self):
        """Clean up and quit the game."""
        pygame.quit()
        sys.exit()


def main():
    """Main function to start the game."""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error running game: {e}")
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
