from __future__ import annotations

import json
import math
from dataclasses import dataclass
from typing import Dict, List, Tuple

import numpy as np

from ..physics.calculators import (
	orbital_period_seconds,
)


def _solve_keplers_equation(mean_anomaly: float, eccentricity: float, max_iter: int = 50, tol: float = 1e-10) -> float:
	"""Solve E - e sin E = M for eccentric anomaly E via Newton's method."""
	E = mean_anomaly if eccentricity < 0.8 else math.pi
	for _ in range(max_iter):
		f = E - eccentricity * math.sin(E) - mean_anomaly
		fp = 1.0 - eccentricity * math.cos(E)
		step = f / fp
		E -= step
		if abs(step) < tol:
			break
	return E


@dataclass
class OrbitInitialConditions:
	semi_major_axis_m: float
	eccentricity: float
	central_mass_kg: float


class OrbitSimulator:
	"""Keplerian 2D orbit simulator (barycentric, central body at origin)."""

	def __init__(self, conditions: OrbitInitialConditions) -> None:
		if not (0.0 <= conditions.eccentricity < 1.0):
			raise ValueError("Eccentricity must be in [0, 1)")
		self.conditions = conditions
		self.period_s = orbital_period_seconds(conditions.semi_major_axis_m, conditions.central_mass_kg)

	def simulate(self, total_time_s: float, dt_s: float) -> Dict[str, np.ndarray]:
		if total_time_s <= 0 or dt_s <= 0:
			raise ValueError("total_time_s and dt_s must be positive")
		n_steps = int(math.ceil(total_time_s / dt_s)) + 1
		times = np.linspace(0.0, total_time_s, n_steps)
		mean_motion = 2.0 * math.pi / self.period_s

		E_list: List[float] = []
		x_list: List[float] = []
		y_list: List[float] = []
		e = self.conditions.eccentricity
		a = self.conditions.semi_major_axis_m
		for t in times:
			M = mean_motion * t
			E = _solve_keplers_equation(M, e)
			E_list.append(E)
			# Position in orbital plane (periapsis at +x)
			x = a * (math.cos(E) - e)
			y = a * math.sqrt(1 - e * e) * math.sin(E)
			x_list.append(x)
			y_list.append(y)

		return {
			"t_s": times,
			"x_m": np.array(x_list),
			"y_m": np.array(y_list),
			"E_rad": np.array(E_list),
		}

	def to_jsonable(self, results: Dict[str, np.ndarray]) -> Dict[str, List[float]]:
		return {k: [float(v) for v in results[k]] for k in results}



