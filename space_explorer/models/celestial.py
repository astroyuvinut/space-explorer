from __future__ import annotations

from dataclasses import dataclass

from ..physics import calculators


@dataclass
class Star:
	"""Simple star model."""
	mass_kg: float
	radius_m: float
	effective_temperature_k: float

	def luminosity_watts(self) -> float:
		return calculators.star_luminosity_watts(self.radius_m, self.effective_temperature_k)


@dataclass
class Planet:
	"""Simple planet model."""
	mass_kg: float
	radius_m: float
	semi_major_axis_m: float
	eccentricity: float = 0.0
	albedo: float = 0.3
	redistribution_factor: float = 1.0

	def surface_gravity(self) -> float:
		return calculators.surface_gravity(self.mass_kg, self.radius_m)

	def equilibrium_temperature(self, host_star: Star) -> float:
		return calculators.exoplanet_equilibrium_temperature(
			stellar_temperature_k=host_star.effective_temperature_k,
			stellar_radius_m=host_star.radius_m,
			semi_major_axis_m=self.semi_major_axis_m,
			albedo=self.albedo,
			redistribution_factor=self.redistribution_factor,
		)



