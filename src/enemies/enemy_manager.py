"""
Enemy manager for the shooting game.
Handles enemy spawning, updates, and cleanup.
"""

import pygame
import random
from .enemy import Enemy, create_random_enemy

# Enemy spawning constants
INITIAL_SPAWN_RATE = 2.0  # Seconds between spawns
MIN_SPAWN_RATE = 0.5      # Minimum time between spawns
SPAWN_RATE_DECREASE = 0.05  # How much to decrease spawn rate over time
DIFFICULTY_INCREASE_TIME = 10  # Seconds between difficulty increases

# Wave system constants
WAVE_ENEMY_COUNT = 10     # Enemies per wave
WAVE_BONUS_POINTS = 100   # Bonus points for completing a wave


class EnemyManager:
    """Manages all enemies in the game including spawning and difficulty scaling."""
    
    def __init__(self, screen_width, screen_height, sound_manager=None):
        """
        Initialize the enemy manager.
        
        Args:
            screen_width (int): Width of the game screen
            screen_height (int): Height of the game screen
            sound_manager (SoundManager): Sound manager for audio effects
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.sound_manager = sound_manager
        
        # Enemy list
        self.enemies = []
        
        # Spawning system
        self.spawn_rate = INITIAL_SPAWN_RATE
        self.spawn_timer = 0.0
        self.min_spawn_rate = MIN_SPAWN_RATE
        
        # Difficulty scaling
        self.difficulty_timer = 0.0
        self.difficulty_level = 1
        
        # Wave system
        self.current_wave = 1
        self.enemies_spawned_this_wave = 0
        self.enemies_killed_this_wave = 0
        self.wave_complete = False
        
        # Statistics
        self.total_enemies_killed = 0
        self.total_points_awarded = 0
        self.escaped_enemies = 0
    
    def update(self, dt):
        """
        Update all enemies and spawning logic.
        
        Args:
            dt (float): Delta time in seconds
        """
        # Update difficulty over time
        self._update_difficulty(dt)
        
        # Update spawn timer
        self._update_spawning(dt)
        
        # Update all enemies
        self._update_enemies(dt)
        
        # Clean up off-screen enemies
        self._cleanup_enemies()
        
        # Check for wave completion
        self._check_wave_completion()
    
    def _update_difficulty(self, dt):
        """Update game difficulty over time."""
        self.difficulty_timer += dt
        
        if self.difficulty_timer >= DIFFICULTY_INCREASE_TIME:
            self.difficulty_timer = 0.0
            self.difficulty_level += 1
            
            # Increase spawn rate (decrease time between spawns)
            if self.spawn_rate > self.min_spawn_rate:
                self.spawn_rate = max(self.min_spawn_rate, 
                                    self.spawn_rate - SPAWN_RATE_DECREASE)
    
    def _update_spawning(self, dt):
        """Update enemy spawning logic."""
        self.spawn_timer += dt
        
        if self.spawn_timer >= self.spawn_rate:
            self.spawn_timer = 0.0
            
            # Only spawn if we haven't reached the wave limit
            if self.enemies_spawned_this_wave < WAVE_ENEMY_COUNT:
                self._spawn_enemy()
    
    def _spawn_enemy(self):
        """Spawn a new enemy."""
        # Create enemy based on difficulty level
        enemy_type = self._get_enemy_type_for_difficulty()
        
        # Random spawn position at top of screen
        x_pos = random.randint(20, self.screen_width - 60)
        y_pos = -50  # Start above the screen
        
        enemy = Enemy(x_pos, y_pos, enemy_type, self.screen_width, self.sound_manager)
        self.enemies.append(enemy)
        self.enemies_spawned_this_wave += 1
    
    def _get_enemy_type_for_difficulty(self):
        """
        Get appropriate enemy type based on current difficulty.
        
        Returns:
            str: Enemy type to spawn
        """
        if self.difficulty_level <= 2:
            # Early levels: mostly basic enemies
            return random.choice(['basic', 'basic', 'basic', 'fast'])
        elif self.difficulty_level <= 5:
            # Mid levels: introduce variety
            return random.choice(['basic', 'basic', 'fast', 'fast', 'zigzag'])
        else:
            # Later levels: include tough enemies
            return random.choice(['basic', 'fast', 'fast', 'tank', 'zigzag', 'zigzag'])
    
    def _update_enemies(self, dt):
        """Update all active enemies."""
        for enemy in self.enemies:
            enemy.update(dt)
    
    def _cleanup_enemies(self):
        """Remove enemies that are off-screen or destroyed."""
        enemies_to_remove = []
        
        for enemy in self.enemies:
            if enemy.is_destroyed():
                enemies_to_remove.append(enemy)
            elif enemy.is_off_screen(self.screen_height):
                self.escaped_enemies += 1
                enemies_to_remove.append(enemy)
        
        # Remove enemies
        for enemy in enemies_to_remove:
            self.enemies.remove(enemy)
    
    def _check_wave_completion(self):
        """Check if the current wave is complete."""
        if (self.enemies_spawned_this_wave >= WAVE_ENEMY_COUNT and 
            len(self.enemies) == 0 and not self.wave_complete):
            self._complete_wave()
    
    def _complete_wave(self):
        """Handle wave completion."""
        self.wave_complete = True
        self.total_points_awarded += WAVE_BONUS_POINTS
        
        # Play wave completion sound
        if self.sound_manager:
            self.sound_manager.play_sound('wave_complete')
        
        # Start next wave after a brief pause
        pygame.time.set_timer(pygame.USEREVENT + 1, 2000)  # 2 second delay
    
    def start_next_wave(self):
        """Start the next wave."""
        self.current_wave += 1
        self.enemies_spawned_this_wave = 0
        self.enemies_killed_this_wave = 0
        self.wave_complete = False
        
        # Slightly increase difficulty
        if self.spawn_rate > self.min_spawn_rate:
            self.spawn_rate = max(self.min_spawn_rate, self.spawn_rate - 0.1)
    
    def check_collision_with_bullet(self, bullet_rect):
        """
        Check if a bullet collides with any enemy.
        
        Args:
            bullet_rect (pygame.Rect): Bullet's collision rectangle
            
        Returns:
            Enemy or None: The enemy that was hit, or None if no collision
        """
        for enemy in self.enemies:
            if enemy.get_collision_rect().colliderect(bullet_rect):
                return enemy
        return None

    def check_collision_with_player(self, player_rect):
        """
        Check if any enemy is touching the player. A colliding enemy is
        destroyed on impact (no points awarded).

        Returns:
            Enemy or None: The enemy that rammed the player
        """
        for enemy in self.enemies:
            if not enemy.is_destroyed() and enemy.get_collision_rect().colliderect(player_rect):
                enemy.health = 0
                return enemy
        return None

    def pop_escaped_count(self):
        """Return how many enemies slipped past the player since last call."""
        count = self.escaped_enemies
        self.escaped_enemies = 0
        return count
    
    def damage_enemy(self, enemy, damage=1):
        """
        Damage an enemy and handle destruction.
        
        Args:
            enemy (Enemy): Enemy to damage
            damage (int): Amount of damage to deal
            
        Returns:
            int: Points awarded (0 if enemy not destroyed)
        """
        was_destroyed = enemy.take_damage(damage)
        
        if was_destroyed:
            self.total_enemies_killed += 1
            self.enemies_killed_this_wave += 1
            points = enemy.get_points()
            self.total_points_awarded += points
            return points
        
        return 0
    
    def get_enemies(self):
        """
        Get list of all active enemies.
        
        Returns:
            list: List of Enemy objects
        """
        return self.enemies.copy()
    
    def draw(self, screen):
        """
        Draw all enemies on the screen.
        
        Args:
            screen: Pygame screen surface to draw on
        """
        for enemy in self.enemies:
            enemy.draw(screen)
        
        # Draw wave completion message
        if self.wave_complete:
            self._draw_wave_complete_message(screen)
    
    def _draw_wave_complete_message(self, screen):
        """Draw wave completion message."""
        font = pygame.font.Font(None, 48)
        message = f"Wave {self.current_wave} Complete!"
        bonus_text = f"Bonus: {WAVE_BONUS_POINTS} points"
        
        # Create text surfaces
        message_surface = font.render(message, True, (255, 255, 0))
        bonus_surface = pygame.font.Font(None, 32).render(bonus_text, True, (255, 255, 255))
        
        # Center on screen
        message_rect = message_surface.get_rect(center=(self.screen_width // 2, 
                                                       self.screen_height // 2))
        bonus_rect = bonus_surface.get_rect(center=(self.screen_width // 2, 
                                                   self.screen_height // 2 + 50))
        
        # Draw background
        background_rect = pygame.Rect(message_rect.x - 20, message_rect.y - 20,
                                     message_rect.width + 40, message_rect.height + 90)
        pygame.draw.rect(screen, (0, 0, 0, 128), background_rect)
        pygame.draw.rect(screen, (255, 255, 255), background_rect, 2)
        
        # Draw text
        screen.blit(message_surface, message_rect)
        screen.blit(bonus_surface, bonus_rect)
    
    def get_stats(self):
        """
        Get current statistics.
        
        Returns:
            dict: Dictionary with current game statistics
        """
        return {
            'wave': self.current_wave,
            'difficulty': self.difficulty_level,
            'enemies_alive': len(self.enemies),
            'enemies_killed': self.total_enemies_killed,
            'spawn_rate': self.spawn_rate,
            'points_from_enemies': self.total_points_awarded
        }
    
    def reset(self):
        """Reset the enemy manager to initial state."""
        self.enemies.clear()
        self.spawn_rate = INITIAL_SPAWN_RATE
        self.spawn_timer = 0.0
        self.difficulty_timer = 0.0
        self.difficulty_level = 1
        self.current_wave = 1
        self.enemies_spawned_this_wave = 0
        self.enemies_killed_this_wave = 0
        self.wave_complete = False
        self.total_enemies_killed = 0
        self.total_points_awarded = 0
        self.escaped_enemies = 0
        pygame.time.set_timer(pygame.USEREVENT + 1, 0)