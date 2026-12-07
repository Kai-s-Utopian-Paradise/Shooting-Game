# Shooting-Game

A 2D arcade shooter built with Python and Pygame. Dodge and blast waves of enemies, manage your shot energy, and chase your high score.

## Features

- **Waves and difficulty scaling**: 10 enemies per wave, four enemy types (Basic, Fast, Tank, Zigzag), faster spawns as you go
- **Energy system**: every shot costs energy, which regenerates over time, so you can't just hold the trigger
- **Hearts**: you start with 3. An enemy that rams you, or slips past the bottom of the screen, costs one. You blink and are safe for a moment after each hit
- **Game over and restart**: press R to jump straight back in
- **High score**: your best score is saved between sessions (`~/.shooting_game_highscore.json`)
- **Procedural sound effects**: shots, hits, explosions, low energy, wave complete and game over. If no audio device is found the game runs silently
- **Pause** at any time

## Setup

Requires Python 3.8 or newer.

```bash
git clone https://github.com/Kai-s-Utopian-Paradise/Shooting-Game.git
cd Shooting-Game
pip install -r requirements.txt
```

## Play

```bash
python main.py
```

(`python src/main/main.py` works too.)

## Controls

| Key | Action |
| --- | --- |
| WASD or arrow keys | Move |
| Space | Shoot |
| P | Pause / resume |
| R | Restart after game over |
| Esc | Quit |

## Tests

The tests run headless, so they work in CI or over SSH:

```bash
pip install pytest
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -m pytest -q
```

GitHub Actions runs them on every push and pull request.

## Project structure

```
Shooting-Game/
├── main.py                 # Launcher
├── requirements.txt
├── src/
│   ├── main/
│   │   ├── main.py         # Game loop, states, UI
│   │   └── highscore.py    # High score save/load
│   ├── player/             # Player movement, shooting, energy, hearts
│   ├── enemies/            # Enemy types, waves, spawning
│   ├── audio/              # Procedural sound effects
│   └── levels/             # Level ideas (future)
├── test_audio.py
├── test_enemies.py
├── test_energy.py
└── test_game.py            # Hearts, game over, restart, high score
```

## Ideas for next time

- Power-ups (energy refills, multi-shot)
- Boss enemies with special patterns
- Particle effects for explosions
- Different levels and backgrounds

## License

Open source and available for educational purposes.
