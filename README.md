# Projectile Motion Game

A fun artillery-style projectile motion game built with Python and Pygame. Aim and fire your cannon to hit targets!

## Features

- **Physics Simulation**: Realistic projectile motion with gravity
- **Adjustable Controls**: Change angle and power to hit targets
- **Visual Trail**: Beautiful projectile trail effects
- **Target System**: Hit targets to score points
- **Wind Effects**: Optional wind simulation
- **Trajectory Preview**: See where your shot will go before firing
- **Score Tracking**: Track your shots, hits, and accuracy

## Installation

1. Make sure you have Python 3.7+ installed

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Run

```bash
python projectile_game.py
```

## Controls

- **UP/DOWN** or **W/S**: Adjust cannon angle (0-90 degrees)
- **LEFT/RIGHT** or **A/D**: Adjust power/speed (10-100)
- **SPACE**: Fire projectile
- **R**: Reset game (new target, reset score)
- **SHIFT+W**: Apply random wind
- **ESC**: Quit game

## Gameplay

1. Use arrow keys or WASD to adjust your cannon's angle and power
2. Watch the trajectory preview (gray dots) to see where your shot will go
3. Press SPACE to fire when ready
4. Hit the red and white target to score!
5. After each hit, a new target appears at a random location
6. Try to maximize your accuracy percentage

## Physics

The game uses realistic projectile motion physics:

- **Horizontal Motion**: Constant velocity (affected by wind)
- **Vertical Motion**: Accelerated by gravity
- **Gravity**: 0.5 pixels per frame²
- **Trajectory**: Parabolic path based on initial angle and velocity

## Code Structure

- `Projectile` class: Handles physics simulation and rendering
- `Cannon` class: Manages player input and cannon display
- `Target` class: Handles collision detection and target rendering
- `Game` class: Main game loop and state management

Enjoy the game!



