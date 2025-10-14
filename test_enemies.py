#!/usr/bin/env python3
"""
Test script for the enemy system.
Tests enemy creation, movement, and collision detection.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from enemies.enemy import Enemy, create_random_enemy
from enemies.enemy_manager import EnemyManager
import pygame

def test_enemy_system():
    """Test the enemy system functionality."""
    print("=== Enemy System Test ===\n")
    
    # Initialize pygame (required for Rect operations)
    pygame.init()
    
    # Test individual enemy creation
    print("1. Testing Enemy Creation:")
    enemy = Enemy(100, 50, 'basic', 800)
    print(f"Created {enemy.get_type()} enemy at ({enemy.rect.x}, {enemy.rect.y})")
    print(f"Health: {enemy.health}/{enemy.max_health}")
    print(f"Points: {enemy.get_points()}")
    print()
    
    # Test enemy damage
    print("2. Testing Enemy Damage:")
    print(f"Before damage: Health = {enemy.health}")
    destroyed = enemy.take_damage(1)
    print(f"After 1 damage: Health = {enemy.health}, Destroyed = {destroyed}")
    print()
    
    # Test different enemy types
    print("3. Testing Different Enemy Types:")
    enemy_types = ['basic', 'fast', 'tank', 'zigzag']
    for enemy_type in enemy_types:
        test_enemy = Enemy(0, 0, enemy_type, 800)
        print(f"{enemy_type.capitalize()}: Health={test_enemy.max_health}, Speed={test_enemy.speed}, Points={test_enemy.points}")
    print()
    
    # Test random enemy creation
    print("4. Testing Random Enemy Creation:")
    for i in range(5):
        random_enemy = create_random_enemy(800)
        print(f"Random enemy {i+1}: {random_enemy.get_type()} at ({random_enemy.rect.x}, {random_enemy.rect.y})")
    print()
    
    # Test enemy manager
    print("5. Testing Enemy Manager:")
    manager = EnemyManager(800, 600)
    
    # Add some enemies manually for testing
    manager.enemies.append(Enemy(100, 100, 'basic', 800))
    manager.enemies.append(Enemy(200, 150, 'tank', 800))
    
    print(f"Enemies in manager: {len(manager.enemies)}")
    
    # Test collision detection
    print("\n6. Testing Collision Detection:")
    bullet_rect = pygame.Rect(100, 100, 5, 10)  # Bullet at enemy position
    hit_enemy = manager.check_collision_with_bullet(bullet_rect)
    
    if hit_enemy:
        print(f"Collision detected with {hit_enemy.get_type()} enemy!")
        points = manager.damage_enemy(hit_enemy)
        print(f"Points awarded: {points}")
    else:
        print("No collision detected")
    
    # Test manager stats
    print("\n7. Testing Manager Stats:")
    stats = manager.get_stats()
    for key, value in stats.items():
        print(f"{key}: {value}")
    
    print("\nEnemy system test completed successfully!")

if __name__ == "__main__":
    test_enemy_system()