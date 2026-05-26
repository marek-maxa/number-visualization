# Number Visualization

A small Tkinter application that draws geometric patterns from numeric ratios.
The project started as a school assignment for visualizing real numbers and now
has a lightweight Python project structure suitable for sharing on GitHub.

![Number Visualization preview](docs/preview.svg)

## What it does

The app places a point near the center of the canvas, rotates it by a selected
fraction of a full turn, draws it, and repeats the process. After the accumulated
rotation completes a full turn, the point moves farther away from the center.
Different ratios produce different spiral-like patterns, making rational and
irrational values visually distinguishable in a simple, exploratory way.

## Background

The idea is inspired by phyllotaxis-like patterns: a repeated angular step
combined with a gradual increase in radius can create clear visual differences
between simple rational ratios and approximations of irrational values. This app
keeps the model intentionally simple and focuses on interactive exploration.

The original assignment documents are kept in `docs/originals/`.

## Run

With `uv`:

```bash
uv run number-visualization
```

With standard Python:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python -m number_visualization
```

Tkinter is part of the Python standard library, but some Linux distributions
package it separately. If the app fails to import `tkinter`, install the Tkinter
package for your Python version through your system package manager.

## Controls

- `Ratio`: mathematical expression used as the fraction of a full turn between
  two points.
- `Iterations`: number of points to draw.
- `Delay`: animation delay in milliseconds.
- `Point size` and `Center size`: sizes of the drawn circles.
- `Scale`: distance added after each completed turn.
- `Color` and `Infill`: outline/fill styling for the generated points.
- `Save image`: exports the current canvas as a PostScript (`.ps`) file.

Ratio expressions support basic arithmetic, parentheses, selected functions
such as `sqrt`, `sin`, `cos`, `log`, and constants such as `pi`, `e`, `gamma`,
and `G` for Catalan's constant.

## Development

Run the basic test suite:

```bash
uv run python -m unittest discover -s tests
```

The mathematical core is in `src/number_visualization/core.py`; the Tkinter user
interface is in `src/number_visualization/app.py`.

## License

This project is distributed under the MIT License. See `LICENSE` for details.
