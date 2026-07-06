"""
Wine Additive Calculator - Desktop GUI
----------------------------------------
A simple Tkinter desktop app to calculate how much liquid additive
(e.g. CMC stabilizer) to add to a given volume of wine.

Run with:  python wine_calculator_gui.py

No external dependencies - uses only Python's built-in tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox


def calc_from_volume_dose(wine_liters: float, dose_ml_per_1000L: float) -> float:
    """Dose rate given directly in mL per 1000 L of wine."""
    return wine_liters * dose_ml_per_1000L / 1000


def calc_from_mass_dose(wine_liters: float, dose_g_per_1000L: float, density_g_per_ml: float = 1.0) -> float:
    """Dose rate given in grams per 1000 L of wine; converted via density."""
    grams_needed = wine_liters * dose_g_per_1000L / 1000
    return grams_needed / (density_g_per_ml * 1000)


class WineCalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Wine Additive Calculator")
        self.geometry("420x420")
        self.resizable(False, False)

        self.mode = tk.StringVar(value="volume")

        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 12, "pady": 6}

        title = ttk.Label(self, text="Wine Additive Calculator", font=("Segoe UI", 16, "bold"))
        title.pack(pady=(16, 4))

        subtitle = ttk.Label(self, text="Calculate liquid additive volume by dose rate", font=("Segoe UI", 9))
        subtitle.pack(pady=(0, 16))

        form = ttk.Frame(self)
        form.pack(fill="x", **pad)

        ttk.Label(form, text="Wine volume (L):").grid(row=0, column=0, sticky="w", pady=4)
        self.wine_volume_entry = ttk.Entry(form)
        self.wine_volume_entry.grid(row=0, column=1, sticky="ew", pady=4)

        ttk.Label(form, text="Dose rate given as:").grid(row=1, column=0, sticky="w", pady=4)
        mode_frame = ttk.Frame(form)
        mode_frame.grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(mode_frame, text="mL / 1000L", variable=self.mode, value="volume",
                         command=self._toggle_density).pack(side="left")
        ttk.Radiobutton(mode_frame, text="g / 1000L", variable=self.mode, value="mass",
                         command=self._toggle_density).pack(side="left")

        ttk.Label(form, text="Dose rate value:").grid(row=2, column=0, sticky="w", pady=4)
        self.dose_entry = ttk.Entry(form)
        self.dose_entry.grid(row=2, column=1, sticky="ew", pady=4)

        self.density_label = ttk.Label(form, text="Density (g/mL):")
        self.density_label.grid(row=3, column=0, sticky="w", pady=4)
        self.density_entry = ttk.Entry(form)
        self.density_entry.insert(0, "1.0")
        self.density_entry.grid(row=3, column=1, sticky="ew", pady=4)
        self._toggle_density()

        form.columnconfigure(1, weight=1)

        calc_btn = ttk.Button(self, text="Calculate", command=self._calculate)
        calc_btn.pack(pady=16)

        self.result_var = tk.StringVar(value="")
        result_label = ttk.Label(self, textvariable=self.result_var, font=("Segoe UI", 12, "bold"),
                                  foreground="#7a2d3b", wraplength=360, justify="center")
        result_label.pack(pady=8)

        footer = ttk.Label(self, text="Formula: Liters = Wine(L) x Dose / 1000  [/ Density if g-based]",
                            font=("Segoe UI", 8), foreground="#888888")
        footer.pack(side="bottom", pady=10)

    def _toggle_density(self):
        state = "normal" if self.mode.get() == "mass" else "disabled"
        self.density_entry.configure(state=state)
        self.density_label.configure(state=state)

    def _calculate(self):
        try:
            wine_liters = float(self.wine_volume_entry.get())
            dose = float(self.dose_entry.get())

            if self.mode.get() == "volume":
                result = calc_from_volume_dose(wine_liters, dose)
            else:
                density = float(self.density_entry.get() or 1.0)
                result = calc_from_mass_dose(wine_liters, dose, density)

            self.result_var.set(
                f"Add {result:.3f} L  ({result * 1000:.1f} mL)\nof additive to {wine_liters:.0f} L of wine."
            )
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter valid numbers in all fields.")


if __name__ == "__main__":
    app = WineCalculatorApp()
    app.mainloop()