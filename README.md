# Number Visualization

A small Tkinter application that turns a real number into a picture. It started
as a school assignment on visualizing real numbers.

![Figure drawn for the ratio 1/e](docs/ratio-1-e.svg)

## The idea

Take a real number *c*. Place a point near the center of the canvas, rotate it
around the center by 1/*c* of a full turn, draw it, and repeat. Every time the
rotation adds up to a full turn, the point moves one step farther from the
center.

The figure that comes out shows what kind of number went in:

- A rational ratio *p*/*q* in lowest terms comes back to the same directions
  after *q* points, so the figure has exactly *q* straight arms. The ratio 11/23
  gives 23 of them.
- An irrational ratio never repeats, but its good rational approximations show
  up as arms that slowly bend. 1/π is close to 7/22, so its figure has 22 arms,
  slightly curved because 7/22 is not exact. 1/e (the figure above) is close to
  7/19: 19 arms, bending faster because that approximation is worse.

<p align="center">
  <img src="docs/ratio-11-23.svg" width="48%" alt="Figure for the ratio 11/23: 23 straight arms">
  <img src="docs/ratio-1-pi.svg" width="48%" alt="Figure for the ratio 1/pi: 22 slightly curved arms">
</p>

*Left: 11/23. Right: 1/π. All figures on this page use the default settings.*

A constant angular step combined with a slowly growing radius is also how
leaves and seeds are arranged in many plants (phyllotaxis).

The original assignment documents (in Czech) are kept in `docs/originals/`.

## Run

Python 3.10 or newer is required. With `uv`:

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
  two points. The buttons below it fill in reciprocals of well-known constants.
- `Iterations`: maximum number of points. Drawing stops earlier once the points
  leave the canvas.
- `Delay`: animation delay in milliseconds.
- `Point size` and `Center size`: sizes of the drawn circles.
- `Scale`: distance added after each completed turn, as a multiple of the point
  size.
- `Color` and `Infill`: outline/fill styling for the generated points.
- `Draw` (or Enter) starts drawing, `Clear` stops it and empties the canvas.
- `Save image`: exports the current canvas as SVG, or as PostScript if the file
  name ends with `.ps`.
- Escape closes the app.

Ratio expressions support basic arithmetic, parentheses, functions such as
`sqrt`, `sin`, `cos`, `log` and `exp`, and the constants `pi`, `e`, `phi`
(golden ratio), `gamma` or `γ` (Euler–Mascheroni constant) and `G` (Catalan's
constant).

## Development

Run the basic test suite:

```bash
uv run python -m unittest discover -s tests
```

The mathematical core is in `src/number_visualization/core.py`; the Tkinter user
interface is in `src/number_visualization/app.py`.

## License

This project is distributed under the MIT License. See `LICENSE` for details.
