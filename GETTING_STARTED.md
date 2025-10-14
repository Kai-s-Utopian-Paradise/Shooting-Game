# Getting Started with the Shooting Game

This guide will help you get started with building and playing the shooting game.

## Prerequisites

- Python 3.x installed on your system
- pip (Python package installer)

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install pygame, which is the only dependency needed.

### 2. Run the Game

From the root directory of the project:

```bash
python src/main/main.py
```

You should see the game window open with a white background and a black square (the player).

### 3. Play the Game

- Use **Arrow Keys** to move your player
- Press **Spacebar** to shoot red bullets upward
- Press **ESC** or close the window to quit

## Understanding the Code

### Main Entry Point: `src/main/main.py`

This is the heart of the game. It contains:

1. **Constants Section** (Lines ~20-50)
   - Game configuration like screen size, colors, speeds
   - Easy to modify to change game behavior

2. **Player Class** (Lines ~55-85)
   - Handles player movement
   - Manages shooting with cooldown
   - Draws the player on screen

3. **Bullet Class** (Lines ~90-110)
   - Handles bullet movement
   - Checks if bullets are off-screen
   - Draws bullets on screen

4. **Game Class** (Lines ~115-200)
   - Main game loop
   - Event handling (keyboard, quit)
   - Updates all game objects
   - Renders everything to screen

5. **Main Function** (Lines ~205-220)
   - Entry point that starts the game
   - Error handling

## What You Should Start With

Based on your question "what i need to start with", here are the key things:

### 1. Understanding the Game Loop
The game follows a standard game loop pattern:
```
Initialize → Loop (Handle Events → Update → Draw) → Quit
```

Look at the `Game.run()` method to see this in action.

### 2. Key Concepts to Learn

- **Pygame Basics**: Understanding surfaces, rectangles, and display
- **Game Loop**: The while loop that keeps the game running
- **Delta Time**: Using `clock.tick(60)` to maintain consistent frame rate
- **Event Handling**: Processing keyboard input and quit events

### 3. Recommended Learning Path

1. **Start by reading `main.py`** from top to bottom
   - Understand the constants
   - Look at how Player class is structured
   - See how Bullet class works
   - Study the Game class and its methods

2. **Experiment with the constants**
   - Change `PLAYER_SPEED` to make player faster/slower
   - Change `BULLET_SPEED` to adjust bullet speed
   - Change `BULLET_COOLDOWN` to shoot faster/slower
   - Change colors to customize appearance

3. **Try modifying the Player class**
   - Add diagonal movement
   - Change player size
   - Add multiple bullet patterns

4. **Add new features**
   - Create an Enemy class (similar to Player)
   - Add collision detection
   - Implement a score counter
   - Add a game over screen

## Code Structure Benefits

The code in `main.py` is organized using Object-Oriented Programming (OOP):

- **Modularity**: Each class handles its own responsibility
- **Reusability**: Can easily create multiple players or bullets
- **Maintainability**: Easy to find and fix bugs
- **Extensibility**: Simple to add new features

Compare this to `src/player/player.py` which is more procedural - both work, but the OOP approach in `main.py` is more scalable.

## Next Development Steps

Once you understand `main.py`, here are natural next steps:

1. **Create Enemy System** (`src/enemies/`)
   - Make enemy ships that move
   - Add enemy shooting
   - Implement collision detection

2. **Add Level System** (`src/levels/`)
   - Create multiple levels
   - Wave-based enemy spawning
   - Difficulty progression

3. **Enhance Game Feel**
   - Add sound effects
   - Add visual effects (explosions, etc.)
   - Replace rectangles with sprites
   - Add animations

4. **Game State Management**
   - Main menu
   - Pause screen
   - Game over screen
   - High score tracking

## Troubleshooting

### "No module named 'pygame'"
Run: `pip install pygame`

### Game window doesn't open
- Make sure you're using Python 3.x
- Try running from the command line to see error messages

### Game is too slow/fast
Adjust the `FPS` constant in `main.py`

## Resources

- [Pygame Documentation](https://www.pygame.org/docs/)
- [Pygame Tutorial](https://www.pygame.org/wiki/tutorials)
- See `src/main/README.md` for more detailed code documentation

## Questions?

Feel free to explore the code and experiment! The best way to learn is by trying things and seeing what happens.
