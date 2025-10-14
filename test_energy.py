#!/usr/bin/env python3
"""
Test script to demonstrate the energy system functionality.
Run this to see how the energy system works without running the full game.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from player.energy import Energy

def test_energy_system():
    """Test the energy system functionality."""
    print("=== Energy System Test ===\n")
    
    energy = Energy()
    
    print(f"Initial energy: {energy.current_energy}/{energy.max_energy}")
    print(f"Energy percentage: {energy.get_energy_percentage():.1%}")
    print(f"Can shoot: {energy.can_shoot()}")
    print(f"Is low energy: {energy.is_low_energy()}")
    print()
    
    # Test shooting
    print("Testing shooting (5 shots):")
    for i in range(5):
        if energy.can_shoot():
            success = energy.consume_shot_energy()
            print(f"Shot {i+1}: Success={success}, Energy={energy.current_energy:.1f}")
        else:
            print(f"Shot {i+1}: Failed - not enough energy")
    print()
    
    # Test regeneration
    print("Testing energy regeneration:")
    for i in range(3):
        energy.update(1.0)  # 1 second of regeneration
        print(f"After {i+1}s: Energy={energy.current_energy:.1f}")
    print()
    
    # Test low energy
    print("Testing low energy warning:")
    energy.set_energy(15)  # Set to low energy
    print(f"Energy set to: {energy.current_energy}")
    print(f"Is low energy: {energy.is_low_energy()}")
    print(f"Energy color: {energy.get_energy_color()}")
    print()
    
    # Test rapid shooting until empty
    print("Testing rapid shooting until empty:")
    energy.set_energy(50)  # Start with half energy
    shot_count = 0
    while energy.can_shoot():
        energy.consume_shot_energy()
        shot_count += 1
        print(f"Shot {shot_count}: Energy={energy.current_energy:.1f}")
    
    print(f"\nTotal shots fired: {shot_count}")
    print(f"Final energy: {energy.current_energy:.1f}")
    print(f"Can shoot: {energy.can_shoot()}")

if __name__ == "__main__":
    test_energy_system()