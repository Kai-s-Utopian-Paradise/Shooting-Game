import os
import sys

import pygame

# Add the src directory to the path so we can import the game packages
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from player.player import Player  # noqa: E402
from enemies.enemy_manager import EnemyManager  # noqa: E402
from audio.sound_manager import SoundManager  # noqa: E402
try:
    from main.highscore import load_high_score, save_high_score, DEFAULT_PATH  # noqa: E402
except ImportError:  # running this file directly: src/main is first on sys.path
    from highscore import load_high_score, save_high_score, DEFAULT_PATH  # noqa: E402

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
WAVE_EVENT = pygame.USEREVENT + 1

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)  # Sky blue background
HEART_RED = (220, 40, 60)
GOLD = (255, 215, 0)

STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_GAME_OVER = "game_over"


class Game:
    """Main game class that manages the game state and loop."""

    def __init__(self, screen=None, high_score_path=DEFAULT_PATH):
        pygame.init()
        if screen is None:
            screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
            pygame.display.set_caption("Shooting Game")
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True
        self.high_score_path = high_score_path

        # Initialize sound system
        self.sound_manager = SoundManager()

        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.big_font = pygame.font.Font(None, 72)

        self.high_score = load_high_score(self.high_score_path)
        self.reset()

    def reset(self):
        """Start a fresh run."""
        self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)
        self.enemy_manager = EnemyManager(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)
        self.enemy_manager.reset()
        self.score = 0
        self.state = STATE_PLAYING
        self.new_high_score = False

    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_p and self.state != STATE_GAME_OVER:
                    self.state = STATE_PAUSED if self.state == STATE_PLAYING else STATE_PLAYING
                elif event.key == pygame.K_r and self.state == STATE_GAME_OVER:
                    self.reset()
            elif event.type == WAVE_EVENT:
                # Wave completion event (one-shot)
                pygame.time.set_timer(WAVE_EVENT, 0)
                if self.state != STATE_GAME_OVER:
                    self.enemy_manager.start_next_wave()

    def update(self, dt):
        """Update game state."""
        if self.state != STATE_PLAYING:
            return

        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)
        self.player.update(dt)
        self.enemy_manager.update(dt)

        self._check_bullet_enemy_collisions()
        self._check_player_damage()

        if not self.player.is_alive():
            self._game_over()

    def _check_player_damage(self):
        """Enemies that ram the player or slip past the bottom cost a heart."""
        if self.enemy_manager.check_collision_with_player(self.player.rect):
            self.player.take_hit()
        if self.enemy_manager.pop_escaped_count() > 0:
            self.player.take_hit()

    def _game_over(self):
        self.state = STATE_GAME_OVER
        previous_best = self.high_score
        self.high_score = save_high_score(self.score, self.high_score_path)
        self.new_high_score = self.score > previous_best
        pygame.time.set_timer(WAVE_EVENT, 0)

    def draw(self):
        """Draw everything on the screen."""
        self.screen.fill(BLUE)
        self.player.draw(self.screen)
        self.enemy_manager.draw(self.screen)
        self.draw_ui()
        if self.state == STATE_PAUSED:
            self._draw_center_message("Paused", "Press P to resume")
        elif self.state == STATE_GAME_OVER:
            subtitle = "New high score!" if self.new_high_score else f"High score: {self.high_score}"
            self._draw_center_message("Game Over", f"Score: {self.score}   {subtitle}   Press R to restart")
        pygame.display.flip()

    def draw_ui(self):
        """Draw the user interface."""
        self.screen.blit(self.font.render(f"Score: {self.score}", True, WHITE), (10, 50))
        self.screen.blit(self.small_font.render(f"Best: {max(self.high_score, self.score)}", True, GOLD), (10, 78))

        stats = self.enemy_manager.get_stats()
        self.screen.blit(self.font.render(f"Wave: {stats['wave']}", True, WHITE), (10, 100))
        self.screen.blit(self.small_font.render(f"Enemies: {stats['enemies_alive']}", True, WHITE), (10, 130))
        self.screen.blit(self.small_font.render(f"Killed: {stats['enemies_killed']}", True, WHITE), (10, 150))

        # Hearts
        for i in range(self.player.max_health):
            color = HEART_RED if i < self.player.health else (90, 90, 90)
            pygame.draw.circle(self.screen, color, (20 + i * 26, 182), 9)

        controls_text = ["Controls:", "WASD/Arrows - Move", "Space - Shoot", "P - Pause", "ESC - Quit"]
        for i, text in enumerate(controls_text):
            rendered = self.small_font.render(text, True, WHITE)
            self.screen.blit(rendered, (SCREEN_WIDTH - 190, 10 + i * 25))

    def _draw_center_message(self, title, subtitle):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        title_surface = self.big_font.render(title, True, WHITE)
        sub_surface = self.small_font.render(subtitle, True, GOLD)
        self.screen.blit(title_surface, title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20)))
        self.screen.blit(sub_surface, sub_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)))

    def _check_bullet_enemy_collisions(self):
        """Check for collisions between player bullets and enemies."""
        for bullet in self.player.bullets[:]:
            hit_enemy = self.enemy_manager.check_collision_with_bullet(bullet.rect)
            if hit_enemy:
                self.score += self.enemy_manager.damage_enemy(hit_enemy)
                if bullet in self.player.bullets:
                    self.player.bullets.remove(bullet)

    def run(self):
        """Main game loop."""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            self.handle_events()
            self.update(dt)
            self.draw()
        self.quit()

    def quit(self):
        """Clean up and quit the game."""
        pygame.quit()


def main():
    """Main function to start the game."""
    try:
        Game().run()
    except Exception as e:  # pragma: no cover - last-resort guard for players
        print(f"Error running game: {e}")
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
