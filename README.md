# Shooting-Game
A fun iPad shooting game project

## Quick Start

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/EmperorKaiDaGodKing/Shooting-Game.git
   cd Shooting-Game
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Game

Run the main game file:
```bash
python src/main/main.py
```

### Controls

- **Arrow Keys**: Move the player in all four directions
- **Spacebar**: Shoot bullets
- **ESC**: Quit the game

## Project Structure

```
Shooting-Game/
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── src/                   # Source code directory
    ├── main/             # Main game entry point
    │   ├── main.py       # Start here! Run this file to play
    │   └── README.md     # Detailed documentation for main.py
    ├── player/           # Player-related code
    │   ├── player.py     # Alternative player implementation
    │   └── README.md
    ├── enemies/          # Enemy system (to be implemented)
    └── levels/           # Level system (to be implemented)
```

## What to Start With

### For Playing the Game:
Simply run `python src/main/main.py` after installing pygame.

### For Development:
The main game file is **`src/main/main.py`** - this is where you should start!

This file contains:
- **Complete game structure** with classes for Player, Bullet, and Game
- **Well-organized code** with constants, classes, and main game loop
- **Easy to understand and extend** with clear documentation
- **Modular design** that makes it simple to add new features

See `src/main/README.md` for detailed documentation on the code structure and how to extend the game.

## Features

Current features:
- ✅ Player movement (4 directions)
- ✅ Shooting mechanics with bullet cooldown
- ✅ Smooth 60 FPS gameplay
- ✅ Clean object-oriented design

## Next Steps for Development

1. **Add Enemies** - Create enemy ships in `src/enemies/`
2. **Add Collision Detection** - Detect when bullets hit enemies
3. **Add Scoring System** - Track and display player score
4. **Add Levels** - Create multiple levels with increasing difficulty
5. **Add Sound Effects** - Background music and sound effects
6. **Add Graphics** - Replace rectangles with sprites

## Requirements

- Python 3.x
- pygame (installed via requirements.txt)

## Contributing

Feel free to fork this project and add your own features!
