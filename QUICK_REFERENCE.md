# Quick Reference - Main File Structure

## File Location
`src/main/main.py` - **START HERE!**

## Running the Game
```bash
# Install pygame first
pip install -r requirements.txt

# Run the game
python src/main/main.py
```

## Code Structure Overview

### 1. Constants (Lines 20-50)
```python
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SPEED = 5
BULLET_SPEED = 7
BULLET_COOLDOWN = 250  # milliseconds
FPS = 60
```
💡 **Tip**: Modify these to change game behavior!

### 2. Player Class (Lines ~55-85)
```python
class Player:
    def __init__(x, y, width, height, speed)
    def move(keys)          # Handle arrow key movement
    def shoot(current_time) # Create bullets with cooldown
    def draw(screen)        # Render player
```

### 3. Bullet Class (Lines ~90-110)
```python
class Bullet:
    def __init__(x, y)
    def update()         # Move bullet
    def is_off_screen()  # Check if should be removed
    def draw(screen)     # Render bullet
```

### 4. Game Class (Lines ~115-200)
```python
class Game:
    def __init__()         # Initialize game
    def handle_events()    # Process keyboard/quit
    def update()           # Update game state
    def draw()             # Render everything
    def run()              # Main game loop ⭐
    def quit()             # Cleanup and exit
```

### 5. Main Entry Point (Lines ~205-220)
```python
def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()  # ⭐ Game starts here
```

## Game Loop Flow
```
main() 
  ↓
Game.__init__()  # Create player, bullets list, screen
  ↓
Game.run()  # Print controls, start loop
  ↓
┌─────────────────────────────┐
│  while running:             │
│    handle_events()          │ ← Process quit/ESC
│    update()                 │ ← Move player, bullets
│    draw()                   │ ← Render to screen
│    clock.tick(60)           │ ← Maintain 60 FPS
└─────────────────────────────┘
  ↓
Game.quit()  # Cleanup
```

## How to Extend

### Add Enemies
```python
class Enemy:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
    
    def update(self):
        self.rect.y += 2  # Move down
    
    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
```

Then in Game class:
```python
self.enemies = []
# In update(): for enemy in self.enemies: enemy.update()
# In draw(): for enemy in self.enemies: enemy.draw(screen)
```

### Add Collision Detection
```python
# In Game.update()
for bullet in self.bullets:
    for enemy in self.enemies:
        if bullet.rect.colliderect(enemy.rect):
            self.bullets.remove(bullet)
            self.enemies.remove(enemy)
            break
```

### Add Score
```python
# In Game.__init__
self.score = 0

# When enemy is hit
self.score += 10

# In Game.draw()
font = pygame.font.Font(None, 36)
score_text = font.render(f"Score: {self.score}", True, BLACK)
self.screen.blit(score_text, (10, 10))
```

## Common Modifications

| What to Change | Where | Example |
|---------------|-------|---------|
| Player speed | `PLAYER_SPEED` | `PLAYER_SPEED = 8` |
| Fire rate | `BULLET_COOLDOWN` | `BULLET_COOLDOWN = 100` |
| Screen size | `SCREEN_WIDTH/HEIGHT` | `SCREEN_WIDTH = 1024` |
| Colors | Color constants | `BLACK = (50, 50, 50)` |
| Player size | `PLAYER_WIDTH/HEIGHT` | `PLAYER_WIDTH = 75` |

## Debugging Tips

1. **Print statements**: Add `print()` in methods to see what's happening
2. **Draw rectangles**: Use `pygame.draw.rect(screen, GREEN, rect, 1)` to show hitboxes
3. **Slow down**: Change `FPS = 30` to see actions more clearly
4. **Check values**: Print `len(self.bullets)` to see how many bullets exist

## Documentation Files

- 📖 `GETTING_STARTED.md` - Full beginner tutorial
- 📖 `src/main/README.md` - Detailed documentation
- 📖 `README.md` - Quick start guide

## Need Help?

1. Read the code comments in `main.py`
2. Check `GETTING_STARTED.md` for detailed explanations
3. Experiment by changing constants
4. Add print statements to understand flow
