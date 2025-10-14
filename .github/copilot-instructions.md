# Copilot Instructions for Shooting Game

## Project Overview

This is a fun iPad shooting game project built with Python and Pygame. The game features player-controlled movement, shooting mechanics, and will eventually include enemies and level progression.

## Technology Stack

- **Language**: Python 3
- **Framework**: Pygame
- **Platform**: Designed for iPad but runs on any platform with Python and Pygame

## Project Structure

```
src/
├── main/       # Main game entry point
├── player/     # Player movement and shooting mechanics
├── enemies/    # Enemy logic and behavior
└── levels/     # Level management and progression
```

## Coding Standards

### Python Style

- Follow PEP 8 style guidelines
- Use meaningful variable names that describe their purpose
- Add comments for complex game logic
- Keep functions focused on a single responsibility
- Use constants for configuration values (screen dimensions, speeds, colors, etc.)

### Game Development Practices

- All screen dimensions and game constants should be defined at the top of files
- Use Pygame's `Rect` objects for collision detection and positioning
- Maintain a consistent frame rate (60 FPS)
- Clean up game objects (bullets, enemies) when they leave the screen
- Use event handling for discrete actions and key state checking for continuous movement

### Code Organization

- Keep related functionality in appropriate directories (player code in `src/player/`, etc.)
- Each module should have a README.md explaining its purpose
- Main game loop should be in `src/main/main.py`
- Separate concerns: rendering, game logic, and input handling

## Development Guidelines

### When Adding Features

1. Consider performance implications (this is a real-time game)
2. Test on different screen resolutions if changing display code
3. Ensure new features don't break existing gameplay mechanics
4. Update relevant README files when adding new modules or features

### Common Tasks

- **Adding enemies**: Place code in `src/enemies/` directory
- **Adding levels**: Place code in `src/levels/` directory
- **Modifying player**: Update files in `src/player/` directory
- **Changing game settings**: Look for constants at the top of relevant files

### Things to Avoid

- Don't modify the core game loop timing (60 FPS) without good reason
- Avoid global state where possible; prefer passing parameters
- Don't create circular dependencies between modules
- Avoid hardcoding values that might need to change (use constants instead)

## Testing

- Test gameplay mechanics manually by running the game
- Verify player movement in all directions and at screen boundaries
- Check that bullets spawn correctly and are cleaned up properly
- Ensure the game runs smoothly at 60 FPS

## Dependencies

The project uses Pygame. When suggesting new dependencies:
- Keep dependencies minimal
- Prefer standard library solutions when possible
- Ensure any new dependencies are compatible with iPad deployment goals
