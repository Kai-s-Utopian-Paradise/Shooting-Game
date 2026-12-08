"""
Audio system for the shooting game.
Handles sound effects and music management.
"""

import pygame
import os
import random

# Sound volume constants
MASTER_VOLUME = 0.7
SFX_VOLUME = 0.8
MUSIC_VOLUME = 0.5

# Sound effect categories
SOUND_CATEGORIES = {
    'shoot': ['shoot1', 'shoot2', 'shoot3'],
    'enemy_hit': ['hit1', 'hit2'],
    'enemy_destroy': ['destroy1', 'destroy2', 'destroy3'],
    'energy_low': ['energy_low'],
    'energy_refill': ['energy_refill'],
    'wave_complete': ['wave_complete'],
    'game_over': ['game_over']
}


class SoundManager:
    """Manages all audio for the game including sound effects and music."""
    
    def __init__(self):
        """Initialize the sound manager."""
        # Initialize pygame mixer if not already done
        self.audio_enabled = True
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=1024)
        except pygame.error as e:
            print(f"Warning: Audio initialization failed: {e}")
            print("Running in silent mode - no sound effects will play.")
            self.audio_enabled = False
        
        # Sound storage
        self.sounds = {}
        self.music_playing = False
        
        # Volume settings
        self.master_volume = MASTER_VOLUME
        self.sfx_volume = SFX_VOLUME
        self.music_volume = MUSIC_VOLUME
        
        # Sound cooldowns to prevent spam
        self.sound_cooldowns = {}
        self.cooldown_times = {
            'shoot': 50,  # milliseconds
            'enemy_hit': 100,
            'energy_low': 2000,  # 2 seconds between low energy warnings
        }
        
        # Generate procedural sounds since we don't have audio files
        if self.audio_enabled:
            try:
                self._generate_procedural_sounds()
            except (pygame.error, ValueError, ImportError) as e:
                print(f"Warning: Could not generate sound effects: {e}")
                print("Running in silent mode - no sound effects will play.")
                self.sounds = {}
                self.audio_enabled = False
    
    def _generate_procedural_sounds(self):
        """Generate procedural sound effects using pygame."""
        # Generate shooting sounds
        for i in range(3):
            sound = self._create_shoot_sound(i)
            self.sounds[f'shoot{i+1}'] = sound
        
        # Generate hit sounds
        for i in range(2):
            sound = self._create_hit_sound(i)
            self.sounds[f'hit{i+1}'] = sound
        
        # Generate destroy sounds
        for i in range(3):
            sound = self._create_destroy_sound(i)
            self.sounds[f'destroy{i+1}'] = sound
        
        # Generate energy sounds
        self.sounds['energy_low'] = self._create_energy_low_sound()
        self.sounds['energy_refill'] = self._create_energy_refill_sound()
        
        # Generate wave complete sound
        self.sounds['wave_complete'] = self._create_wave_complete_sound()
        
        # Generate game over sound
        self.sounds['game_over'] = self._create_game_over_sound()
    
    @staticmethod
    def _make_sound(sound_data):
        """Turn a list of [left, right] 16-bit samples into a pygame Sound."""
        import numpy as np

        samples = np.asarray(sound_data, dtype=np.int16)
        mixer_info = pygame.mixer.get_init()
        channels = mixer_info[2] if mixer_info else 2
        if channels == 1:
            samples = samples[:, 0].copy()
        elif channels > 2:
            samples = np.repeat(samples[:, :1], channels, axis=1)
        return pygame.sndarray.make_sound(np.ascontiguousarray(samples))

    def _create_shoot_sound(self, variant):
        """Create a procedural shooting sound."""
        duration = 100  # milliseconds
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        # Create sound data
        sound_data = []
        for i in range(frames):
            # Create a sharp, brief shooting sound
            t = i / sample_rate
            if t < 0.02:  # First 20ms - sharp attack
                freq = 800 + variant * 200  # Different frequencies for variants
                amplitude = 0.3 * (1 - t / 0.02)  # Fade out quickly
            else:
                # White noise tail
                amplitude = 0.1 * (1 - (t - 0.02) / 0.08) if t < 0.1 else 0
                freq = 400
            
            if amplitude > 0:
                wave = amplitude * (random.random() - 0.5) * 2  # White noise
                if t < 0.02:
                    wave += amplitude * 0.5 * (1 if int(freq * t * 2) % 2 else -1)  # Square wave
            else:
                wave = 0
            
            # Convert to 16-bit integer
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])  # Stereo
        
        # Create pygame sound
        return self._make_sound(sound_data)
    
    def _create_hit_sound(self, variant):
        """Create a procedural hit sound."""
        duration = 150
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Sharp impact sound
            freq = 300 + variant * 100
            amplitude = 0.2 * max(0, 1 - t / 0.15)
            
            # Mix of sine wave and noise
            wave = amplitude * 0.7 * (1 if int(freq * t * 2) % 2 else -1)  # Square wave
            wave += amplitude * 0.3 * (random.random() - 0.5) * 2  # Noise
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def _create_destroy_sound(self, variant):
        """Create a procedural destruction sound."""
        duration = 300
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Explosion-like sound
            amplitude = 0.25 * max(0, 1 - t / 0.3)
            
            # Mix of low frequency rumble and high frequency crackle
            low_wave = amplitude * 0.6 * (1 if int(150 * t * 2) % 2 else -1)
            high_wave = amplitude * 0.4 * (random.random() - 0.5) * 2
            
            wave = low_wave + high_wave
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def _create_energy_low_sound(self):
        """Create a procedural low energy warning sound."""
        duration = 500
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Pulsing warning tone
            freq = 400
            pulse_freq = 8  # 8 Hz pulse
            amplitude = 0.15 * abs(pygame.math.Vector2(1, 0).rotate(pulse_freq * t * 360).x)
            
            wave = amplitude * (1 if int(freq * t * 2) % 2 else -1)
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def _create_energy_refill_sound(self):
        """Create a procedural energy refill sound."""
        duration = 200
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Rising pitch sound
            freq = 400 + (t / 0.2) * 400  # Rise from 400 to 800 Hz
            amplitude = 0.2 * (1 - t / 0.2)
            
            wave = amplitude * (1 if int(freq * t * 2) % 2 else -1)
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def _create_wave_complete_sound(self):
        """Create a procedural wave completion sound."""
        duration = 800
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Triumphant chord-like sound
            amplitude = 0.2 * max(0, 1 - t / 0.8)
            
            # Multiple frequencies for chord effect
            freqs = [523, 659, 784]  # C, E, G major chord
            wave = 0
            for freq in freqs:
                wave += amplitude * 0.33 * (1 if int(freq * t * 2) % 2 else -1)
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def _create_game_over_sound(self):
        """Create a procedural game over sound."""
        duration = 1000
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        sound_data = []
        for i in range(frames):
            t = i / sample_rate
            # Descending, sad sound
            freq = 400 - (t / 1.0) * 200  # Descend from 400 to 200 Hz
            amplitude = 0.15 * max(0, 1 - t / 1.0)
            
            wave = amplitude * (1 if int(freq * t * 2) % 2 else -1)
            
            sample = int(wave * 32767)
            sample = max(-32768, min(32767, sample))
            sound_data.append([sample, sample])
        
        return self._make_sound(sound_data)
    
    def play_sound(self, sound_name, category=None):
        """
        Play a sound effect.
        
        Args:
            sound_name (str): Name of the sound to play
            category (str): Category for cooldown management
        """
        if not self.audio_enabled:
            return
            
        if not self._can_play_sound(category or sound_name):
            return
        
        if sound_name in self.sounds:
            try:
                # Set volume
                sound = self.sounds[sound_name]
                sound.set_volume(self.master_volume * self.sfx_volume)
                
                # Play sound
                sound.play()
                
                # Set cooldown
                self._set_sound_cooldown(category or sound_name)
            except pygame.error:
                # Silent fail if audio device becomes unavailable
                pass
    
    def play_random_sound(self, category):
        """
        Play a random sound from a category.
        
        Args:
            category (str): Sound category to choose from
        """
        if category in SOUND_CATEGORIES:
            sound_name = random.choice(SOUND_CATEGORIES[category])
            self.play_sound(sound_name, category)
    
    def _can_play_sound(self, sound_key):
        """Check if a sound can be played (not on cooldown)."""
        if sound_key not in self.cooldown_times:
            return True
        
        current_time = pygame.time.get_ticks()
        if sound_key in self.sound_cooldowns:
            return current_time >= self.sound_cooldowns[sound_key]
        return True
    
    def _set_sound_cooldown(self, sound_key):
        """Set cooldown for a sound."""
        if sound_key in self.cooldown_times:
            current_time = pygame.time.get_ticks()
            self.sound_cooldowns[sound_key] = current_time + self.cooldown_times[sound_key]
    
    def set_master_volume(self, volume):
        """Set master volume (0.0 to 1.0)."""
        self.master_volume = max(0.0, min(1.0, volume))
    
    def set_sfx_volume(self, volume):
        """Set sound effects volume (0.0 to 1.0)."""
        self.sfx_volume = max(0.0, min(1.0, volume))
    
    def set_music_volume(self, volume):
        """Set music volume (0.0 to 1.0)."""
        self.music_volume = max(0.0, min(1.0, volume))
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.set_volume(self.master_volume * self.music_volume)
    
    def stop_all_sounds(self):
        """Stop all currently playing sounds."""
        pygame.mixer.stop()
    
    def get_sound_info(self):
        """Get information about loaded sounds."""
        return {
            'total_sounds': len(self.sounds),
            'categories': list(SOUND_CATEGORIES.keys()),
            'master_volume': self.master_volume,
            'sfx_volume': self.sfx_volume,
            'music_volume': self.music_volume
        }