"""Core math utilities for the number visualization app."""

from __future__ import annotations

import ast
import math
import operator
from collections.abc import Iterable, Iterator

EULER_GAMMA = 0.5772156649015329
CATALAN = 0.915965594177219
GOLDEN_RATIO = (1 + math.sqrt(5)) / 2


class ExpressionError(ValueError):
    """Raised when a ratio expression cannot be evaluated safely."""


def _power(base: float, exponent: float) -> float:
    # A float base keeps inputs such as 9**9**9 from building enormous integers.
    result = float(base) ** exponent
    if isinstance(result, complex):
        raise ExpressionError("Expression must evaluate to a real number.")
    return result


_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _power,
}

_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

_CONSTANTS = {
    "pi": math.pi,
    "tau": math.tau,
    "e": math.e,
    "phi": GOLDEN_RATIO,
    "gamma": EULER_GAMMA,
    "γ": EULER_GAMMA,
    "euler_gamma": EULER_GAMMA,
    "G": CATALAN,
    "catalan": CATALAN,
}

_FUNCTIONS = {
    "abs": abs,
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
    "log": math.log,
    "log10": math.log10,
    "exp": math.exp,
}


def parse_expression(expression: str) -> float:
    """Evaluate a small, safe mathematical expression."""

    text = expression.strip()
    if not text:
        raise ExpressionError("Expression is empty.")

    try:
        tree = ast.parse(text, mode="eval")
        value = _evaluate_node(tree.body)
        finite = isinstance(value, int | float) and math.isfinite(value)
    except OverflowError as exc:
        raise ExpressionError("Expression result is too large.") from exc
    except (ExpressionError, ZeroDivisionError, TypeError, ValueError) as exc:
        raise ExpressionError(str(exc)) from exc
    except SyntaxError as exc:
        raise ExpressionError("Expression has invalid syntax.") from exc

    if not finite:
        raise ExpressionError("Expression must evaluate to a finite number.")
    if value == 0:
        raise ExpressionError("Ratio must not be zero.")
    return float(value)


def _evaluate_node(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    if isinstance(node, ast.Name):
        try:
            return _CONSTANTS[node.id]
        except KeyError as exc:
            raise ExpressionError(f"Unknown name: {node.id}") from exc

    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        return _BINARY_OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _UNARY_OPERATORS[type(node.op)](_evaluate_node(node.operand))

    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.keywords:
            raise ExpressionError("Function keyword arguments are not supported.")
        try:
            function = _FUNCTIONS[node.func.id]
        except KeyError as exc:
            raise ExpressionError(f"Unknown function: {node.func.id}") from exc
        return function(*(_evaluate_node(argument) for argument in node.args))

    raise ExpressionError("Unsupported expression.")


def rotate_point(
    x: float,
    y: float,
    center_x: float,
    center_y: float,
    angle: float,
) -> tuple[float, float]:
    """Rotate a point around a center by angle radians."""

    dx = x - center_x
    dy = y - center_y
    return (
        center_x + dx * math.cos(angle) - dy * math.sin(angle),
        center_y + dx * math.sin(angle) + dy * math.cos(angle),
    )


def oval_bounds(x: float, y: float, size: float) -> tuple[float, float, float, float]:
    """Return Tkinter oval bounds for a point centered at x/y."""

    radius = size / 2
    return (x - radius, y - radius, x + radius, y + radius)


def generate_points(
    center_x: float,
    center_y: float,
    initial_radius: float,
    turn_ratio: float,
    radius_step: float,
    count: int,
    max_radius: float | None = None,
) -> Iterator[tuple[float, float]]:
    """Generate point centers for the ratio-based spiral.

    ``turn_ratio`` is the fraction of a full turn applied between two points.
    After each completed turn, the current point is moved away from the center
    by ``radius_step``. At most ``count`` points are generated; with
    ``max_radius`` set, generation also stops at the first point beyond it.
    """

    if count <= 0:
        return

    x = center_x
    y = center_y + initial_radius
    angle = math.tau * turn_ratio
    completed_turns = 0

    for index in range(1, count + 1):
        x, y = rotate_point(x, y, center_x, center_y, angle)
        dx = x - center_x
        dy = y - center_y
        distance = math.hypot(dx, dy)
        if max_radius is not None and distance > max_radius:
            return
        yield x, y

        # Counting turns from the point index (with a small tolerance) avoids
        # the drift of repeatedly adding a float such as 1/10.
        turns = math.floor(index * abs(turn_ratio) + 1e-9)
        if turns > completed_turns:
            if distance:
                x += (dx / distance) * radius_step
                y += (dy / distance) * radius_step
            completed_turns = turns


def svg_document(
    width: float,
    height: float,
    circles: Iterable[tuple[float, float, float, str, str]],
) -> str:
    """Return an SVG image of circles given as (x, y, size, outline, fill)."""

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}" height="{height:g}" '
        f'viewBox="0 0 {width:g} {height:g}">',
        '<rect width="100%" height="100%" fill="white"/>',
    ]
    for x, y, size, outline, fill in circles:
        lines.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{size / 2:g}" '
            f'stroke="{outline}" fill="{fill}"/>'
        )
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
