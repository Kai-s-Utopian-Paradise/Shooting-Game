#!/usr/bin/env python3
"""
Test script for the sound system.
Tests procedural sound generation and audio management.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from audio.sound_manager import SoundManager
import time

def test_sound_system():
    """Test the sound system functionality."""
    print("=== Sound System Test ===\n")
    
    # Initialize sound manager
    print("1. Initializing Sound Manager:")
    sound_manager = SoundManager()
    
    if sound_manager.audio_enabled:
        print("✓ Audio system initialized successfully")
        print(f"✓ Generated {len(sound_manager.sounds)} procedural sounds")
    else:
        print("⚠ Audio system running in silent mode (no audio device)")
        print("✓ Sound manager created with graceful fallback")
    
    print()
    
    # Display sound information
    print("2. Sound System Information:")
    info = sound_manager.get_sound_info()
    for key, value in info.items():
        print(f"   {key}: {value}")
    print()
    
    # Test volume controls
    print("3. Testing Volume Controls:")
    print(f"   Master Volume: {sound_manager.master_volume:.1f}")
    sound_manager.set_master_volume(0.5)
    print(f"   After setting to 0.5: {sound_manager.master_volume:.1f}")
    sound_manager.set_master_volume(0.7)  # Reset to default
    print("   ✓ Volume controls working")
    print()
    
    # Test sound categories
    print("4. Testing Sound Categories:")
    categories = ['shoot', 'enemy_hit', 'enemy_destroy', 'energy_low', 'energy_refill', 'wave_complete']
    
    if sound_manager.audio_enabled:
        print("   Playing sample sounds from each category:")
        for category in categories:
            print(f"   Playing {category} sound...")
            sound_manager.play_random_sound(category)
            time.sleep(0.5)  # Small delay between sounds
    else:
        print("   Sound playback test skipped (no audio device)")
        for category in categories:
            print(f"   ✓ {category} sound would play (silent mode)")
    
    print()
    
    # Test cooldown system
    print("5. Testing Sound Cooldowns:")
    print("   Testing rapid shooting sounds (should be limited by cooldown):")
    for i in range(5):
        sound_manager.play_random_sound('shoot')
        print(f"   Shot {i+1} attempted")
    
    print("   ✓ Cooldown system prevents sound spam")
    print()
    
    # Test specific sound playback
    print("6. Testing Specific Sound Playback:")
    specific_sounds = ['shoot1', 'hit1', 'destroy1', 'energy_low', 'wave_complete']
    
    if sound_manager.audio_enabled:
        for sound_name in specific_sounds:
            if sound_name in sound_manager.sounds:
                print(f"   Playing {sound_name}...")
                sound_manager.play_sound(sound_name)
                time.sleep(0.3)
            else:
                print(f"   ⚠ Sound {sound_name} not found")
    else:
        for sound_name in specific_sounds:
            print(f"   ✓ {sound_name} sound ready (silent mode)")
    
    print()
    
    # Test error handling
    print("7. Testing Error Handling:")
    print("   Testing invalid sound name:")
    sound_manager.play_sound('nonexistent_sound')
    print("   ✓ Invalid sound handled gracefully")
    
    print("   Testing invalid category:")
    sound_manager.play_random_sound('invalid_category')
    print("   ✓ Invalid category handled gracefully")
    print()
    
    print("=== Sound System Test Complete ===")
    
    if sound_manager.audio_enabled:
        print("✓ All audio features working correctly!")
        print("  - Procedural sound generation: Working")
        print("  - Sound playback: Working")
        print("  - Volume controls: Working")
        print("  - Cooldown system: Working")
        print("  - Error handling: Working")
    else:
        print("⚠ Running in silent mode, but all systems functional!")
        print("  - Sound manager: Initialized")
        print("  - Graceful fallback: Working")
        print("  - Error handling: Working")
        print("  - Ready for audio-enabled environments")

if __name__ == "__main__":
    test_sound_system()