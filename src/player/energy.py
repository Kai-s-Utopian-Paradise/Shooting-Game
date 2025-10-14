"""
Energy system for the shooting game.
Manages player energy consumption and regeneration.
"""

import pygame

# Energy system constants
MAX_ENERGY = 100
ENERGY_REGEN_RATE = 20  # Energy per second
SHOT_ENERGY_COST = 15   # Energy cost per bullet
LOW_ENERGY_THRESHOLD = 20  # When to show low energy warning

# Energy bar display constants
ENERGY_BAR_WIDTH = 200
ENERGY_BAR_HEIGHT = 20
ENERGY_BAR_X = 20
ENERGY_BAR_Y = 20

# Colors
ENERGY_COLOR_FULL = (0, 255, 0)      # Green
ENERGY_COLOR_MEDIUM = (255, 255, 0)   # Yellow
ENERGY_COLOR_LOW = (255, 0, 0)        # Red
ENERGY_BAR_BORDER = (255, 255, 255)   # White
ENERGY_BAR_BACKGROUND = (50, 50, 50)  # Dark gray


class Energy:
    """Manages player energy system including consumption, regeneration, and display."""
    
    def __init__(self, sound_manager=None):
        """Initialize the energy system with full energy."""
        self.current_energy = MAX_ENERGY
        self.max_energy = MAX_ENERGY
        self.regen_rate = ENERGY_REGEN_RATE
        self.shot_cost = SHOT_ENERGY_COST
        self.sound_manager = sound_manager
        
        # For smooth regeneration timing
        self.last_regen_time = pygame.time.get_ticks()
        
        # Sound effect tracking
        self.was_low_energy = False
        self.was_full_energy = False
    
    def update(self, dt):
        """
        Update energy regeneration over time.
        
        Args:
            dt (float): Delta time in seconds since last update
        """
        # Store previous energy state for sound effects
        was_at_max = self.current_energy >= self.max_energy
        
        if self.current_energy < self.max_energy:
            # Regenerate energy over time
            energy_to_add = self.regen_rate * dt
            self.current_energy = min(self.max_energy, self.current_energy + energy_to_add)
            
            # Play energy refill sound when reaching full energy
            if not was_at_max and self.current_energy >= self.max_energy:
                if self.sound_manager and not self.was_full_energy:
                    self.sound_manager.play_sound('energy_refill')
                    self.was_full_energy = True
        
        # Check for low energy warning sound
        current_is_low = self.is_low_energy()
        if current_is_low and not self.was_low_energy:
            if self.sound_manager:
                self.sound_manager.play_sound('energy_low')
        
        # Update sound state tracking
        self.was_low_energy = current_is_low
        if self.current_energy < self.max_energy:
            self.was_full_energy = False
    
    def can_shoot(self):
        """
        Check if player has enough energy to shoot.
        
        Returns:
            bool: True if player can shoot, False otherwise
        """
        return self.current_energy >= self.shot_cost
    
    def consume_shot_energy(self):
        """
        Consume energy for shooting a bullet.
        Only call this after checking can_shoot().
        
        Returns:
            bool: True if energy was consumed, False if not enough energy
        """
        if self.can_shoot():
            self.current_energy -= self.shot_cost
            return True
        return False
    
    def get_energy_percentage(self):
        """
        Get current energy as a percentage of max energy.
        
        Returns:
            float: Energy percentage (0.0 to 1.0)
        """
        return self.current_energy / self.max_energy
    
    def is_low_energy(self):
        """
        Check if energy is below the low energy threshold.
        
        Returns:
            bool: True if energy is low, False otherwise
        """
        return self.current_energy <= LOW_ENERGY_THRESHOLD
    
    def get_energy_color(self):
        """
        Get the appropriate color for the energy bar based on current energy level.
        
        Returns:
            tuple: RGB color tuple
        """
        energy_percentage = self.get_energy_percentage()
        
        if energy_percentage > 0.6:
            return ENERGY_COLOR_FULL
        elif energy_percentage > 0.3:
            return ENERGY_COLOR_MEDIUM
        else:
            return ENERGY_COLOR_LOW
    
    def draw(self, screen):
        """
        Draw the energy bar on the screen.
        
        Args:
            screen: Pygame screen surface to draw on
        """
        # Background rectangle
        background_rect = pygame.Rect(ENERGY_BAR_X, ENERGY_BAR_Y, ENERGY_BAR_WIDTH, ENERGY_BAR_HEIGHT)
        pygame.draw.rect(screen, ENERGY_BAR_BACKGROUND, background_rect)
        
        # Energy fill rectangle
        energy_percentage = self.get_energy_percentage()
        fill_width = int(ENERGY_BAR_WIDTH * energy_percentage)
        if fill_width > 0:
            energy_rect = pygame.Rect(ENERGY_BAR_X, ENERGY_BAR_Y, fill_width, ENERGY_BAR_HEIGHT)
            pygame.draw.rect(screen, self.get_energy_color(), energy_rect)
        
        # Border rectangle
        pygame.draw.rect(screen, ENERGY_BAR_BORDER, background_rect, 2)
        
        # Energy text
        font = pygame.font.Font(None, 24)
        energy_text = f"Energy: {int(self.current_energy)}/{self.max_energy}"
        text_surface = font.render(energy_text, True, (255, 255, 255))
        text_x = ENERGY_BAR_X + ENERGY_BAR_WIDTH + 10
        text_y = ENERGY_BAR_Y
        screen.blit(text_surface, (text_x, text_y))
        
        # Low energy warning
        if self.is_low_energy():
            warning_text = "LOW ENERGY!"
            warning_surface = font.render(warning_text, True, ENERGY_COLOR_LOW)
            warning_x = ENERGY_BAR_X
            warning_y = ENERGY_BAR_Y + ENERGY_BAR_HEIGHT + 5
            screen.blit(warning_surface, (warning_x, warning_y))
    
    def add_energy(self, amount):
        """
        Add energy (for power-ups or other mechanics).
        
        Args:
            amount (float): Amount of energy to add
        """
        self.current_energy = min(self.max_energy, self.current_energy + amount)
    
    def set_energy(self, amount):
        """
        Set energy to a specific amount.
        
        Args:
            amount (float): Energy amount to set (will be clamped to 0-max_energy)
        """
        self.current_energy = max(0, min(self.max_energy, amount))