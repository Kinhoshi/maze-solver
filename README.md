# Maze Solver

A simple Tkinter-based maze generator and solver. The application creates a random maze, draws it on a window, and then solves it using depth-first search while animating the solution path.

## Files

- `main.py` — launches the GUI, prompts for maze dimensions, cell size, and optional seed, then creates and solves the maze.
- `maze.py` — defines `Maze` and `Cell` classes for maze construction, wall removal, and solving.
- `graphics.py` — defines drawing utilities (`Window`, `Point`, `Line`) for rendering the maze and solution path.

## Features

- Random maze generation with a depth-first search backtracking algorithm.
- Animated maze drawing and solve process.
- User input for cell size, number of rows, number of columns, and optional seed.
- Start cell is the top-left cell and end cell is the bottom-right cell.
- The solver draws the path with a highlighted line during traversal and undo steps.

## Requirements

- Python 3
- `tkinter` (standard library GUI toolkit)

## Run

From the `maze-solver` directory:

```bash
python3 main.py
```

Follow the dialog prompts to enter maze dimensions and optional seed.

## Notes

- The runtime depends on maze size and animation delays.
- Large mazes may take noticeable time to generate and solve.

