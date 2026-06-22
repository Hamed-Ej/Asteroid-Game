# Astriod

A small Asteroids-style game built with Python and Pygame.

## Features

- Player-controlled ship with rotation and thrust.
- Shooting mechanic with cooldown.
- Random asteroids spawn from screen edges.
- Asteroids split into smaller pieces when hit.
- Simple collision detection between player, shots, and asteroids.
- Runtime logging of game state and events to `game_state.jsonl` and `game_events.jsonl`.

## Requirements

- Python 3.13+
- Pygame 2.6.1
- `uv` package manager

## Installation with uv

From the project root, sync the project environment:

```bash
uv sync
```

This will create and populate a local `.venv` automatically if one does not already exist. The `.venv` directory is included in `.gitignore`, so it remains private to your machine and is not shared to GitHub.

## Run the Game

Use `uv run` to run the game inside the managed environment:

```bash
uv run python main.py
```

If you prefer a shell inside the environment:

```bash
uv shell
python main.py
```

## Controls

- `A` - rotate left
- `D` - rotate right
- `W` - thrust forward
- `S` - thrust backward
- `SPACE` - shoot

## Project Structure

- `main.py` - game entry point and main loop
- `player.py` - player ship behavior, movement, and shooting
- `asteroid.py` - asteroid movement and splitting logic
- `asteroidfield.py` - asteroid spawning system
- `shot.py` - shot movement and drawing
- `circleshape.py` - base sprite class with collision support
- `constants.py` - game constants and tuning values
- `logger.py` - state and event logging utilities
- `game_state.jsonl` - generated game state log
- `game_events.jsonl` - generated event log

## Notes

- The game currently uses simple shape drawing and collision detection.
- Log files are written each time the game runs and can be used for debugging or playback analysis.

## License

This project is provided without a specific license. Feel free to adapt it for learning and experimentation.
