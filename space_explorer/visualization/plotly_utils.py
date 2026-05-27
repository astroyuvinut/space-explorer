from __future__ import annotations

from typing import Optional

import numpy as np

try:
	import plotly.graph_objects as go
except Exception as exc:  # pragma: no cover - optional dep
	go = None  # type: ignore


def plot_orbit_plotly(x_m: np.ndarray, y_m: np.ndarray, title: str = "Orbit"):
	"""Return a Plotly Figure for a 2D orbit path.

	Requires Plotly. If not available, raises an ImportError with guidance.
	"""
	if go is None:
		raise ImportError("Plotly is not installed. Install with `pip install plotly`. ")

	fig = go.Figure()
	fig.add_trace(go.Scatter(x=x_m, y=y_m, mode="lines", name="Orbit"))
	fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", name="Star", marker=dict(color="gold", size=10)))
	fig.update_layout(
		title=title,
		xaxis_title="x [m]",
		yaxis_title="y [m]",
		yaxis=dict(scaleanchor="x", scaleratio=1),
		showlegend=True,
	)
	return fig


