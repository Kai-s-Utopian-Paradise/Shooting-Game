"""
Enemy system for the shooting game.
Handles enemy behavior, movement patterns, and collision detection.
"""

import pygame
import random
import math

# Enemy constants
ENEMY_WIDTH = 40
ENEMY_HEIGHT = 40
ENEMY_SPEED = 2
ENEMY_HEALTH = 1
ENEMY_POINTS = 10

# Enemy colors by type
ENEMY_COLORS = {
    'basic': (255, 0, 0),      # Red
    'fast': (255, 165, 0),     # Orange
    'tank': (128, 0, 128),     # Purple
    'zigzag': (0, 255, 255),   # Cyan
}

# Enemy type configurations
ENEMY_TYPES = {
    'basic': {
        'health': 1,
        'speed': 2,
        'points': 10,
        'color': ENEMY_COLORS['basic'],
        'movement': 'straight'
    },
    'fast': {
        'health': 1,
        'speed': 4,
        'points': 15,
        'color': ENEMY_COLORS['fast'],
        'movement': 'straight'
    },
    'tank': {
        'health': 3,
        'speed': 1,
        'points': 30,
        'color': ENEMY_COLORS['tank'],
        'movement': 'straight'
    },
    'zigzag': {
        'health': 2,
        'speed': 2,
        'points': 20,
        'color': ENEMY_COLORS['zigzag'],
        'movement': 'zigzag'
    }
}


class Enemy:
    """Represents an enemy in the game."""
    
    def __init__(self, x, y, enemy_type='basic', screen_width=800, sound_manager=None):
        """
        Initialize an enemy.
        
        Args:
            x (int): Starting x position
            y (int): Starting y position
            enemy_type (str): Type of enemy ('basic', 'fast', 'tank', 'zigzag')
            screen_width (int): Width of the screen for movement calculations
            sound_manager (SoundManager): Sound manager for audio effects
        """
        self.enemy_type = enemy_type
        self.config = ENEMY_TYPES[enemy_type]
        self.sound_manager = sound_manager
        
        # Position and size
        self.rect = pygame.Rect(x, y, ENEMY_WIDTH, ENEMY_HEIGHT)
        self.screen_width = screen_width
        
        # Stats
        self.max_health = self.config['health']
        self.health = self.max_health
        self.speed = self.config['speed']
        self.points = self.config['points']
        self.color = self.config['color']
        self.movement_type = self.config['movement']
        
        # Movement variables
        self.direction_x = 0  # For horizontal movement
        self.zigzag_time = 0  # For zigzag movement timing
        self.zigzag_amplitude = 50  # How far left/right to zigzag
        self.zigzag_frequency = 3  # How fast to zigzag
        
        # Visual effects
        self.hit_timer = 0  # For hit flash effect
        self.hit_duration = 10  # Frames to show hit effect
        
        # Initialize movement pattern
        self._init_movement()
    
    def _init_movement(self):
        """Initialize movement pattern based on enemy type."""
        if self.movement_type == 'zigzag':
            # Start zigzag movement at a random phase
            self.zigzag_time = random.uniform(0, 2 * math.pi)
    
    def update(self, dt):
        """
        Update enemy position and state.
        
        Args:
            dt (float): Delta time in seconds
        """
        # Update hit timer
        if self.hit_timer > 0:
            self.hit_timer -= 1
        
        # Update position based on movement type
        if self.movement_type == 'straight':
            self.rect.y += self.speed
        
        elif self.movement_type == 'zigzag':
            # Move down
            self.rect.y += self.speed
            
            # Zigzag horizontally
            self.zigzag_time += dt * self.zigzag_frequency
            target_x = self.rect.centerx + math.sin(self.zigzag_time) * self.zigzag_amplitude * dt
            
            # Keep within screen bounds
            target_x = max(ENEMY_WIDTH // 2, min(self.screen_width - ENEMY_WIDTH // 2, target_x))
            self.rect.centerx = int(target_x)
    
    def take_damage(self, damage=1):
        """
        Take damage and return if enemy is destroyed.
        
        Args:
            damage (int): Amount of damage to take
            
        Returns:
            bool: True if enemy is destroyed, False otherwise
        """
        self.health -= damage
        self.hit_timer = self.hit_duration  # Start hit flash effect
        
        # Play sound effects
        if self.sound_manager:
            if self.health <= 0:
                # Enemy destroyed
                self.sound_manager.play_random_sound('enemy_destroy')
            else:
                # Enemy hit but not destroyed
                self.sound_manager.play_random_sound('enemy_hit')
        
        return self.health <= 0
    
    def is_destroyed(self):
        """
        Check if enemy is destroyed.
        
        Returns:
            bool: True if enemy health is 0 or below
        """
        return self.health <= 0
    
    def is_off_screen(self, screen_height):
        """
        Check if enemy has moved off the bottom of the screen.
        
        Args:
            screen_height (int): Height of the screen
            
        Returns:
            bool: True if enemy is off screen
        """
        return self.rect.top > screen_height
    
    def get_collision_rect(self):
        """
        Get the rectangle used for collision detection.
        
        Returns:
            pygame.Rect: Collision rectangle
        """
        return self.rect
    
    def get_render_color(self):
        """
        Get the color to render the enemy (may be modified for hit effects).
        
        Returns:
            tuple: RGB color tuple
        """
        if self.hit_timer > 0:
            # Flash white when hit
            return (255, 255, 255)
        return self.color
    
    def draw(self, screen):
        """
        Draw the enemy on the screen.
        
        Args:
            screen: Pygame screen surface to draw on
        """
        # Draw main enemy body
        pygame.draw.rect(screen, self.get_render_color(), self.rect)
        
        # Draw enemy border
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)
        
        # Draw health bar for enemies with more than 1 health
        if self.max_health > 1:
            self._draw_health_bar(screen)
    
    def _draw_health_bar(self, screen):
        """
        Draw health bar above the enemy.
        
        Args:
            screen: Pygame screen surface to draw on
        """
        bar_width = ENEMY_WIDTH
        bar_height = 6
        bar_x = self.rect.x
        bar_y = self.rect.y - bar_height - 2
        
        # Background (red)
        background_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        pygame.draw.rect(screen, (255, 0, 0), background_rect)
        
        # Health fill (green)
        health_percentage = self.health / self.max_health
        fill_width = int(bar_width * health_percentage)
        if fill_width > 0:
            health_rect = pygame.Rect(bar_x, bar_y, fill_width, bar_height)
            pygame.draw.rect(screen, (0, 255, 0), health_rect)
        
        # Border
        pygame.draw.rect(screen, (255, 255, 255), background_rect, 1)
    
    def get_points(self):
        """
        Get points awarded for destroying this enemy.
        
        Returns:
            int: Points value
        """
        return self.points
    
    def get_type(self):
        """
        Get the enemy type.
        
        Returns:
            str: Enemy type
        """
        return self.enemy_type


def create_random_enemy(screen_width, y_position=-50, sound_manager=None):
    """
    Create a random enemy type at the specified position.
    
    Args:
        screen_width (int): Width of the screen
        y_position (int): Y position to spawn enemy (default: above screen)
        sound_manager (SoundManager): Sound manager for audio effects
        
    Returns:
        Enemy: New enemy instance
    """
    # Random enemy type (weighted towards basic enemies)
    enemy_types = ['basic', 'basic', 'basic', 'fast', 'fast', 'tank', 'zigzag']
    enemy_type = random.choice(enemy_types)
    
    # Random x position
    x_position = random.randint(ENEMY_WIDTH // 2, screen_width - ENEMY_WIDTH // 2)
    
    return Enemy(x_position, y_position, enemy_type, screen_width, sound_manager)