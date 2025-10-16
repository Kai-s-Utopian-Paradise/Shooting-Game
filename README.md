# Shooting-Game
A fun shooting game project built with Python and Pygame.

## Description

This is a simple 2D shooting game where players control a spaceship and shoot bullets upward. The game features smooth player movement, bullet mechanics with cooldown, and real-time score tracking.

## Features

- **Player Controls**: Move left/right with arrow keys
- **Shooting Mechanic**: Fire bullets with the spacebar (with cooldown to prevent spam)
- **Score Tracking**: Real-time display of score and statistics
- **Clean Architecture**: Well-organized code with proper separation of concerns
- **Resource Management**: Proper initialization and cleanup of game resources

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/EmperorKaiDaGodKing/Shooting-Game.git
   cd Shooting-Game
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the game from the command line:

```bash
python main.py
```

Or make it executable (Linux/Mac):

```bash
chmod +x main.py
./main.py
```

## Controls

- **Arrow Left**: Move player left
- **Arrow Right**: Move player right
- **Spacebar**: Shoot bullet
- **ESC**: Exit game

## Project Structure

```
Shooting-Game/
├── main.py              # Main entry point and game logic
├── requirements.txt     # Python dependencies
├── src/                 # Source code directory
│   ├── player/         # Player-related code
│   ├── enemies/        # Enemy-related code (future)
│   └── levels/         # Level management (future)
└── README.md           # This file
```

## Game Stats Display

The game displays the following statistics in real-time:
- **Score**: Current game score
- **Bullets Fired**: Total number of bullets fired
- **Active Bullets**: Number of bullets currently on screen

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## License

This project is open source and available for educational purposes.
