import pygame
from .energy import Energy

# Constants
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 50
PLAYER_SPEED = 5
BULLET_WIDTH = 5
BULLET_HEIGHT = 10
BULLET_SPEED = -7
MAX_HEALTH = 3
INVULNERABLE_TIME = 1.5  # Seconds of invulnerability after taking a hit

# Colors
BLACK = (0, 0, 0)
RED = (255, 0, 0)


class Bullet:
    """Represents a bullet fired by the player."""
    
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, BULLET_WIDTH, BULLET_HEIGHT)
        self.speed = BULLET_SPEED
    
    def update(self):
        """Update bullet position."""
        self.rect.y += self.speed
    
    def is_off_screen(self, screen_height):
        """Check if bullet has left the screen."""
        return self.rect.bottom < 0
    
    def draw(self, screen):
        """Draw the bullet on the screen."""
        pygame.draw.rect(screen, RED, self.rect)


class Player:
    """Represents the player character."""
    
    def __init__(self, screen_width, screen_height, sound_manager=None):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.sound_manager = sound_manager
        
        # Position player at bottom center of screen
        start_x = (screen_width - PLAYER_WIDTH) // 2
        start_y = screen_height - PLAYER_HEIGHT - 50
        self.rect = pygame.Rect(start_x, start_y, PLAYER_WIDTH, PLAYER_HEIGHT)
        
        self.speed = PLAYER_SPEED
        self.bullets = []
        
        # Initialize energy system
        self.energy = Energy(sound_manager)
        self.can_shoot = True
        self.shoot_cooldown = 0
        self.shoot_cooldown_time = 10  # Frames between shots

        # Health system
        self.max_health = MAX_HEALTH
        self.health = MAX_HEALTH
        self.invulnerable_timer = 0.0

    def is_alive(self):
        """Return True while the player still has health left."""
        return self.health > 0

    def is_invulnerable(self):
        """Return True during the short grace period after a hit."""
        return self.invulnerable_timer > 0

    def take_hit(self, damage=1):
        """
        Take damage unless currently invulnerable.

        Returns:
            bool: True if the hit landed
        """
        if self.is_invulnerable() or not self.is_alive():
            return False
        self.health = max(0, self.health - damage)
        self.invulnerable_timer = INVULNERABLE_TIME
        if self.sound_manager:
            if self.is_alive():
                self.sound_manager.play_random_sound('hit')
            else:
                self.sound_manager.play_sound('game_over')
        return True
    
    def handle_input(self, keys):
        """Handle player input for movement and shooting."""
        # Movement
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.left > 0:
            self.rect.x -= self.speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.right < self.screen_width:
            self.rect.x += self.speed
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.rect.top > 0:
            self.rect.y -= self.speed
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.rect.bottom < self.screen_height:
            self.rect.y += self.speed
        
        # Shooting
        if keys[pygame.K_SPACE] and self.can_shoot:
            self.shoot()
    
    def shoot(self):
        """Create a new bullet at the player's position if energy allows."""
        # Check if player has enough energy to shoot
        if not self.energy.can_shoot():
            return  # Can't shoot without enough energy
            
        # Consume energy for shooting
        if self.energy.consume_shot_energy():
            bullet_x = self.rect.centerx - BULLET_WIDTH // 2
            bullet_y = self.rect.top
            self.bullets.append(Bullet(bullet_x, bullet_y))
            self.can_shoot = False
            self.shoot_cooldown = self.shoot_cooldown_time
            
            # Play shooting sound
            if self.sound_manager:
                self.sound_manager.play_random_sound('shoot')
    
    def update(self, dt):
        """Update player state."""
        # Update shoot cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        else:
            self.can_shoot = True
        
        # Update invulnerability timer
        if self.invulnerable_timer > 0:
            self.invulnerable_timer = max(0.0, self.invulnerable_timer - dt)

        # Update energy system
        self.energy.update(dt)
        
        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen(self.screen_height):
                self.bullets.remove(bullet)
    
    def draw(self, screen):
        """Draw the player and bullets on the screen."""
        # Draw player (blinks while invulnerable)
        blink_hidden = self.is_invulnerable() and int(self.invulnerable_timer * 10) % 2 == 0
        if not blink_hidden:
            pygame.draw.rect(screen, BLACK, self.rect)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(screen)
        
        # Draw energy bar
        self.energy.draw(screen)