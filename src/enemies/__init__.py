"""
Enemies module for the shooting game.
Contains enemy classes and management systems.
"""

from .enemy import Enemy, create_random_enemy
from .enemy_manager import EnemyManager

__all__ = ['Enemy', 'EnemyManager', 'create_random_enemy']