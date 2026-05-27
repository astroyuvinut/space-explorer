from __future__ import annotations

from typing import Optional

import matplotlib.pyplot as plt
import numpy as np


def plot_orbit(x_m: np.ndarray, y_m: np.ndarray, show: bool = True, outfile: Optional[str] = None, title: str = "Orbit") -> None:
	"""Plot a 2D orbit path."""
	fig, ax = plt.subplots(figsize=(6, 6))
	ax.plot(x_m, y_m, linewidth=1.5)
	ax.scatter([0.0], [0.0], c="gold", s=80, label="Star")
	ax.set_aspect("equal", adjustable="box")
	ax.set_xlabel("x [m]")
	ax.set_ylabel("y [m]")
	ax.set_title(title)
	ax.grid(True, linestyle=":", alpha=0.6)
	ax.legend()
	if outfile:
		plt.savefig(outfile, dpi=150, bbox_inches="tight")
	if show:
		plt.show()
	plt.close(fig)


