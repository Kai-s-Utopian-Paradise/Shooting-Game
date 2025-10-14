import pygame
import sys
import os

# Add the parent directory to the path so we can import from other modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from player.player import Player
from enemies.enemy_manager import EnemyManager
from audio.sound_manager import SoundManager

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
        
        # Initialize sound system
        self.sound_manager = SoundManager()
        
        # Initialize game objects
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)
        self.enemy_manager = EnemyManager(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)
        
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
            elif event.type == pygame.USEREVENT + 1:
                # Wave completion event
                self.enemy_manager.start_next_wave()
    
    def update(self, dt):
        """Update game state."""
        # Get current keys pressed
        keys = pygame.key.get_pressed()
        
        # Update player
        self.player.handle_input(keys)
        self.player.update(dt)
        
        # Update enemies
        self.enemy_manager.update(dt)
        
        # Check collisions between bullets and enemies
        self._check_bullet_enemy_collisions()
    
    def draw(self):
        """Draw everything on the screen."""
        # Clear screen with background color
        self.screen.fill(BLUE)
        
        # Draw game objects
        self.player.draw(self.screen)
        self.enemy_manager.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        # Update display
        pygame.display.flip()
    
    def draw_ui(self):
        """Draw the user interface."""
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 50))
        
        # Draw enemy stats
        stats = self.enemy_manager.get_stats()
        wave_text = self.font.render(f"Wave: {stats['wave']}", True, WHITE)
        enemies_text = pygame.font.Font(None, 24).render(f"Enemies: {stats['enemies_alive']}", True, WHITE)
        killed_text = pygame.font.Font(None, 24).render(f"Killed: {stats['enemies_killed']}", True, WHITE)
        
        self.screen.blit(wave_text, (10, 80))
        self.screen.blit(enemies_text, (10, 110))
        self.screen.blit(killed_text, (10, 130))
        
        # Draw controls (temporary, for testing)
        controls_text = [
            "Controls:",
            "WASD - Move",
            "Space - Shoot",
            "ESC - Quit"
        ]
        
        for i, text in enumerate(controls_text):
            rendered_text = pygame.font.Font(None, 24).render(text, True, WHITE)
            self.screen.blit(rendered_text, (SCREEN_WIDTH - 150, 10 + i * 25))
    
    def _check_bullet_enemy_collisions(self):
        """Check for collisions between player bullets and enemies."""
        bullets_to_remove = []
        
        for bullet in self.player.bullets[:]:  # Create a copy to iterate safely
            # Check collision with enemies
            hit_enemy = self.enemy_manager.check_collision_with_bullet(bullet.rect)
            
            if hit_enemy:
                # Damage the enemy and get points
                points = self.enemy_manager.damage_enemy(hit_enemy)
                self.score += points
                
                # Remove the bullet
                bullets_to_remove.append(bullet)
        
        # Remove bullets that hit enemies
        for bullet in bullets_to_remove:
            if bullet in self.player.bullets:
                self.player.bullets.remove(bullet)
    
    def run(self):
        """Main game loop."""
        while self.running:
            # Calculate delta time in seconds
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.draw()
        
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
