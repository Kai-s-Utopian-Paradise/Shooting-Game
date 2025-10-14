# Main Game File

This directory contains the main entry point for the Shooting Game.

## Overview

The `main.py` file is the primary file you should run to start the game. It contains a well-organized, object-oriented structure with:

- **Constants**: Game configuration (screen size, colors, speeds, etc.)
- **Player Class**: Handles player movement and shooting
- **Bullet Class**: Manages bullet behavior
- **Game Class**: Main game loop and state management

## Features

- Clean, modular code structure
- Object-oriented design
- Easy to understand and extend
- Proper separation of concerns (game logic, rendering, input handling)
- Bullet cooldown system to prevent spam
- Smooth player movement in all four directions

## How to Run

1. **Install dependencies:**
   ```bash
   pip install pygame
   ```

2. **Run the game:**
   ```bash
   python src/main/main.py
   ```
   
   Or from the src/main directory:
   ```bash
   cd src/main
   python main.py
   ```

## Controls

- **Arrow Keys**: Move the player (up, down, left, right)
- **Spacebar**: Shoot bullets
- **ESC**: Quit the game

## Code Structure

### Constants Section
Defines all game configuration values in one place for easy tweaking:
- Screen dimensions
- Colors
- Player settings (size, speed, starting position)
- Bullet settings (size, speed, cooldown)
- Frame rate

### Player Class
```python
Player(x, y, width, height, speed)
```
- `move(keys)`: Handle keyboard input for movement
- `shoot(current_time)`: Create bullets with cooldown
- `draw(screen)`: Render the player

### Bullet Class
```python
Bullet(x, y)
```
- `update()`: Update bullet position
- `is_off_screen()`: Check if bullet should be removed
- `draw(screen)`: Render the bullet

### Game Class
```python
Game()
```
- `handle_events()`: Process pygame events (quit, keyboard)
- `update()`: Update game state
- `draw()`: Render all game objects
- `run()`: Main game loop
- `quit()`: Clean up and exit

## Extending the Game

This structure makes it easy to add new features:

1. **Add Enemies**: Create an `Enemy` class similar to the `Player` class
2. **Add Levels**: Create a `Level` class to manage different game stages
3. **Add Power-ups**: Create a `PowerUp` class with collision detection
4. **Add Scoring**: Add a `score` attribute to the `Game` class
5. **Add Sound Effects**: Use pygame's mixer module

## Next Steps

Here are some suggestions for what to build next:

1. **Enemy System** (`src/enemies/`):
   - Create enemy ships that spawn and move
   - Add collision detection with bullets
   - Different enemy types with varying behavior

2. **Level System** (`src/levels/`):
   - Multiple levels with increasing difficulty
   - Wave-based enemy spawning
   - Level progression and transitions

3. **Game State Management**:
   - Main menu
   - Game over screen
   - Pause functionality
   - Score tracking and high scores

4. **Visual Enhancements**:
   - Replace rectangles with sprites/images
   - Add animations
   - Add particle effects for explosions

5. **Audio**:
   - Background music
   - Sound effects for shooting, explosions, etc.

## Differences from player.py

The `main.py` file provides a more structured approach compared to `src/player/player.py`:
- Uses classes for better organization
- More modular and easier to extend
- Includes bullet cooldown system
- Four-directional movement
- Better separation of concerns
- More documentation
