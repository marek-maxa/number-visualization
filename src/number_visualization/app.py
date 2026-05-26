from __future__ import annotations

import tkinter as tk
from collections.abc import Iterator
from tkinter import filedialog, messagebox, ttk

from .core import generate_points, oval_bounds, parse_expression


class NumberVisualizationApp:
    """Small Tkinter application for ratio-based number visualization."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Number Visualization")
        self.root.geometry("1120x760")
        self.root.minsize(900, 720)

        self.animation_id: str | None = None
        self.points: Iterator[tuple[float, float]] | None = None

        self.scale_var = tk.DoubleVar(value=1.0)
        self.infill_var = tk.BooleanVar(value=False)
        self.iterations_var = tk.StringVar(value="1500")
        self.ratio_var = tk.StringVar(value="11/23")
        self.delay_var = tk.StringVar(value="1")
        self.point_size_var = tk.StringVar(value="7")
        self.center_size_var = tk.StringVar(value="15")
        self.color_var = tk.StringVar(value="black")

        self._configure_style()
        self._build_layout()
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.bind("<Escape>", lambda _event: self.close(confirm=False))

    def _configure_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f4f4f4")
        style.configure("TLabel", background="#f4f4f4")
        style.configure("Controls.TFrame", background="#f4f4f4")
        style.configure("Canvas.TFrame", background="#dedede")

    def _build_layout(self) -> None:
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        controls = ttk.Frame(self.root, style="Controls.TFrame", padding=14)
        controls.grid(row=0, column=0, sticky="ns")

        canvas_frame = ttk.Frame(self.root, style="Canvas.TFrame", padding=2)
        canvas_frame.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=12)
        canvas_frame.columnconfigure(0, weight=1)
        canvas_frame.rowconfigure(0, weight=1)

        self.canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")

        self._add_controls(controls)

    def _add_controls(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Ratio").grid(row=0, column=0, sticky="w")
        ttk.Entry(parent, textvariable=self.ratio_var, width=22).grid(
            row=1, column=0, sticky="ew", pady=(2, 10)
        )

        presets = (
            ("Golden ratio", "(1+sqrt(5))/2"),
            ("1 / pi", "1/pi"),
            ("1 / sqrt(2)", "1/sqrt(2)"),
            ("1 / e", "1/e"),
            ("1 / gamma", "1/gamma"),
            ("1 / Catalan", "1/G"),
        )
        for index, (label, expression) in enumerate(presets, start=2):
            ttk.Button(
                parent,
                text=label,
                command=lambda value=expression: self._set_ratio(value),
            ).grid(row=index, column=0, sticky="ew", pady=2)

        row = len(presets) + 3
        ttk.Separator(parent).grid(row=row, column=0, sticky="ew", pady=12)
        row += 1

        for label, variable in (
            ("Iterations", self.iterations_var),
            ("Delay (ms)", self.delay_var),
            ("Point size", self.point_size_var),
            ("Center size", self.center_size_var),
        ):
            ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w")
            row += 1
            ttk.Entry(parent, textvariable=variable, width=22).grid(
                row=row, column=0, sticky="ew", pady=(2, 8)
            )
            row += 1

        self.scale_label = ttk.Label(parent, text="Scale: 1.00")
        self.scale_label.grid(row=row, column=0, sticky="w")
        row += 1
        ttk.Scale(
            parent,
            from_=0,
            to=2,
            variable=self.scale_var,
            command=self._update_scale_label,
        ).grid(row=row, column=0, sticky="ew", pady=(2, 10))
        row += 1

        ttk.Label(parent, text="Color").grid(row=row, column=0, sticky="w")
        row += 1
        colors = ("black", "red", "blue", "green", "gold", "purple")
        ttk.Combobox(
            parent,
            values=colors,
            textvariable=self.color_var,
            state="readonly",
            width=19,
        ).grid(row=row, column=0, sticky="ew", pady=(2, 10))
        row += 1

        ttk.Checkbutton(parent, text="Infill", variable=self.infill_var).grid(
            row=row, column=0, sticky="w", pady=(0, 12)
        )
        row += 1

        ttk.Button(parent, text="Draw", command=self.draw).grid(
            row=row, column=0, sticky="ew", pady=2
        )
        row += 1
        ttk.Button(parent, text="Clear", command=self.clear).grid(
            row=row, column=0, sticky="ew", pady=2
        )
        row += 1
        ttk.Button(parent, text="Save image", command=self.save_image).grid(
            row=row, column=0, sticky="ew", pady=2
        )
        row += 1
        ttk.Button(parent, text="Exit", command=self.close).grid(
            row=row, column=0, sticky="ew", pady=(16, 2)
        )

    def _set_ratio(self, value: str) -> None:
        self.ratio_var.set(value)

    def _update_scale_label(self, _value: str) -> None:
        self.scale_label.configure(text=f"Scale: {self.scale_var.get():.2f}")

    def draw(self) -> None:
        try:
            iterations = self._positive_int(self.iterations_var.get(), "Iterations")
            point_size = self._positive_int(self.point_size_var.get(), "Point size")
            center_size = self._positive_int(self.center_size_var.get(), "Center size")
            delay_ms = self._non_negative_int(self.delay_var.get(), "Delay")
            ratio = parse_expression(self.ratio_var.get())
        except ValueError as exc:
            messagebox.showwarning("Input error", str(exc))
            return

        self._stop_animation()
        self.canvas.delete("all")

        width = max(self.canvas.winfo_width(), 1)
        height = max(self.canvas.winfo_height(), 1)
        center_x = width / 2
        center_y = height / 2
        color = self.color_var.get()
        fill = color if self.infill_var.get() else "white"

        self.canvas.create_oval(
            *oval_bounds(center_x, center_y, center_size),
            outline="black",
            fill="black",
        )

        self.points = generate_points(
            center_x=center_x,
            center_y=center_y,
            initial_radius=center_size + point_size,
            turn_ratio=ratio,
            radius_step=self.scale_var.get() * point_size,
            count=iterations,
        )
        self._draw_next_point(point_size, delay_ms, color, fill)

    def _draw_next_point(
        self,
        point_size: int,
        delay_ms: int,
        color: str,
        fill: str,
    ) -> None:
        if self.points is None:
            return

        try:
            x, y = next(self.points)
        except StopIteration:
            self.points = None
            self.animation_id = None
            return

        self.canvas.create_oval(*oval_bounds(x, y, point_size), outline=color, fill=fill)
        self.animation_id = self.root.after(
            delay_ms,
            self._draw_next_point,
            point_size,
            delay_ms,
            color,
            fill,
        )

    def clear(self) -> None:
        self._stop_animation()
        self.canvas.delete("all")

    def save_image(self) -> None:
        if not self.canvas.find_all():
            messagebox.showinfo("Save image", "There is no drawing to save yet.")
            return

        path = filedialog.asksaveasfilename(
            title="Save drawing",
            defaultextension=".ps",
            filetypes=(("PostScript files", "*.ps"), ("All files", "*.*")),
        )
        if not path:
            return

        self.canvas.postscript(file=path, colormode="color")

    def close(self, confirm: bool = True) -> None:
        if confirm and not messagebox.askyesno("Confirmation", "Close the program?"):
            return
        self._stop_animation()
        self.root.destroy()

    def _stop_animation(self) -> None:
        if self.animation_id is not None:
            self.root.after_cancel(self.animation_id)
            self.animation_id = None
        self.points = None

    @staticmethod
    def _positive_int(value: str, name: str) -> int:
        try:
            number = int(value.strip())
        except ValueError as exc:
            raise ValueError(f"{name} must be a whole number.") from exc
        if number <= 0:
            raise ValueError(f"{name} must be greater than zero.")
        return number

    @staticmethod
    def _non_negative_int(value: str, name: str) -> int:
        try:
            number = int(value.strip())
        except ValueError as exc:
            raise ValueError(f"{name} must be a whole number.") from exc
        if number < 0:
            raise ValueError(f"{name} must not be negative.")
        return number


def main() -> None:
    root = tk.Tk()
    NumberVisualizationApp(root)
    root.mainloop()
