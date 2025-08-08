# Python Snake Game 🐍

A classic Snake game implementation built with Python and Pygame. Navigate the snake to eat fruits, grow longer, and try to achieve the highest score without hitting the walls or yourself!

## Features

- **Classic Snake Gameplay**: Control a snake that grows longer as it eats fruit
- **Smooth Graphics**: Beautiful grass-textured background with a checkered pattern
- **Sound Effects**: Satisfying crunch sound when eating fruit
- **Score Display**: Real-time score tracking with apple icon
- **Game Over Handling**: Automatic reset when the snake hits walls or itself
- **Responsive Controls**: Arrow key navigation with direction restrictions

## Prerequisites

- Python 3.6 or higher
- Pygame library

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd pythonSnakeGame
   ```

2. **Install Pygame**:
   ```bash
   pip install pygame
   ```

3. **Run the game**:
   ```bash
   python game.py
   ```

## How to Play

### Controls
- **Arrow Keys**: Control the snake's direction
  - ↑ **Up Arrow**: Move up
  - ↓ **Down Arrow**: Move down
  - ← **Left Arrow**: Move left
  - → **Right Arrow**: Move right

### Rules
- Navigate the snake to eat the red apples
- Each apple eaten increases your score and makes the snake longer
- Avoid hitting the walls or the snake's own body
- The game automatically resets when you crash

## Game Components

### Files Structure
```
pythonSnakeGame/
├── game.py          # Main game loop and event handling
├── main.py          # Game logic and rendering
├── snake.py         # Snake class implementation
├── fruit.py         # Fruit class implementation
├── Graphics/
│   └── apple.png    # Apple sprite image
├── Sound/
│   └── crunch.mp3   # Sound effect for eating fruit
└── README.md        # This file
```

### Classes

#### `SNAKE`
- Manages snake movement, growth, and collision detection
- Handles snake body rendering and direction changes
- Includes sound effects for eating fruit

#### `FRUIT`
- Manages fruit positioning and rendering
- Handles random fruit placement after consumption
- Uses apple sprite for visual representation

#### `MAIN`
- Coordinates game logic between snake and fruit
- Handles collision detection and game state
- Manages score display and grass background rendering

## Game Configuration

The game uses the following default settings:
- **Grid Size**: 20x20 cells
- **Cell Size**: 40 pixels
- **Frame Rate**: 60 FPS
- **Update Speed**: Every 150 milliseconds
- **Starting Snake Length**: 3 blocks

## Customization

You can modify the game by editing the following variables in `game.py`:

```python
cell_size = 40        # Size of each grid cell
cell_number = 20      # Number of cells in each dimension
```

Change the update speed by modifying the timer in `game.py`:
```python
pg.time.set_timer(SCREEN_UPDATE, 150)  # Milliseconds between updates
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Built with [Pygame](https://www.pygame.org/)
- Classic Snake game concept
- Apple graphics and sound effects included

---

**Enjoy playing! 🎮**
