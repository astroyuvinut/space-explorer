from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class HabitabilityFeatures:
	planet_mass_kg: float
	planet_radius_m: float
	semi_major_axis_m: float
	stellar_luminosity_w: float
	equilibrium_temperature_k: float


def simple_habitability_score(features: HabitabilityFeatures) -> float:
	"""Return a simple heuristic habitability score in [0, 1].

	This is a placeholder for a real ML model. The current heuristic favors
	Earth-like sizes and temperatures in a wide habitable zone band.
	"""
	# Normalize vs Earth-like references
	ref_mass = 5.972e24
	ref_radius = 6.371e6
	ref_teq = 255.0

	mass_term = max(0.0, 1.0 - abs(features.planet_mass_kg / ref_mass - 1.0))
	radius_term = max(0.0, 1.0 - abs(features.planet_radius_m / ref_radius - 1.0))
	teq_term = max(0.0, 1.0 - abs(features.equilibrium_temperature_k / ref_teq - 1.0))

	score = 0.4 * mass_term + 0.4 * radius_term + 0.2 * teq_term
	return max(0.0, min(1.0, score))



