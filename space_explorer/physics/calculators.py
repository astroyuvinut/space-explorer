from __future__ import annotations

import math
from typing import Dict

try:
	from astropy.constants import G, sigma_sb
	exported_gravitational_constant = float(G.value)
	exported_stefan_boltzmann_constant = float(sigma_sb.value)
except Exception:
	exported_gravitational_constant = 6.67430e-11
	exported_stefan_boltzmann_constant = 5.670374419e-8


def surface_gravity(mass_kg: float, radius_m: float) -> float:
	"""Compute surface gravity g in m/s^2 using g = G M / R^2.

	Parameters
	----------
	mass_kg: Mass in kilograms.
	radius_m: Radius in meters.

	Returns
	-------
	float
		Surface gravity in m/s^2.
	"""
	if radius_m <= 0:
		raise ValueError("radius_m must be positive")
	return exported_gravitational_constant * mass_kg / (radius_m ** 2)


def orbital_period_seconds(semi_major_axis_m: float, central_mass_kg: float) -> float:
	"""Compute orbital period (seconds) via Kepler's third law.

	T = 2*pi * sqrt(a^3 / (G*M)).
	"""
	if semi_major_axis_m <= 0:
		raise ValueError("semi_major_axis_m must be positive")
	if central_mass_kg <= 0:
		raise ValueError("central_mass_kg must be positive")
	return 2.0 * math.pi * math.sqrt((semi_major_axis_m ** 3) / (exported_gravitational_constant * central_mass_kg))


def star_luminosity_watts(radius_m: float, temperature_k: float) -> float:
	"""Compute stellar luminosity using L = 4*pi*R^2*sigma*T^4."""
	if radius_m <= 0:
		raise ValueError("radius_m must be positive")
	if temperature_k <= 0:
		raise ValueError("temperature_k must be positive")
	return 4.0 * math.pi * (radius_m ** 2) * exported_stefan_boltzmann_constant * (temperature_k ** 4)


def exoplanet_equilibrium_temperature(
	stellar_temperature_k: float,
	stellar_radius_m: float,
	semi_major_axis_m: float,
	albedo: float = 0.3,
	redistribution_factor: float = 1.0,
) -> float:
	"""Estimate zero-greenhouse equilibrium temperature of a planet (Kelvin).

	Formula: T_eq = T_star * sqrt(R_star / (2a)) * (1 - A)^(1/4) / f^(1/4)
	where f is the heat redistribution factor (1: full redistribution; 2: dayside only).
	"""
	if not (0.0 <= albedo < 1.0):
		raise ValueError("albedo must be in [0, 1)")
	if stellar_temperature_k <= 0 or stellar_radius_m <= 0 or semi_major_axis_m <= 0:
		raise ValueError("inputs must be positive")
	if redistribution_factor <= 0:
		raise ValueError("redistribution_factor must be positive")
	term = math.sqrt(stellar_radius_m / (2.0 * semi_major_axis_m))
	return stellar_temperature_k * term * ((1.0 - albedo) ** 0.25) / (redistribution_factor ** 0.25)


def summarize_planet_conditions(input_data: Dict[str, float]) -> Dict[str, float]:
	"""Compute a bundle of derived quantities for a planet-star system.

	Expected keys in `input_data`:
	- planet_mass_kg
	- planet_radius_m
	- star_mass_kg
	- star_radius_m
	- star_temperature_k
	- semi_major_axis_m
	- albedo (optional)
	- redistribution_factor (optional)
	"""
	required = [
		"planet_mass_kg",
		"planet_radius_m",
		"star_mass_kg",
		"star_radius_m",
		"star_temperature_k",
		"semi_major_axis_m",
	]
	for key in required:
		if key not in input_data:
			raise KeyError(f"Missing required key: {key}")

	gravity = surface_gravity(input_data["planet_mass_kg"], input_data["planet_radius_m"])
	period_s = orbital_period_seconds(input_data["semi_major_axis_m"], input_data["star_mass_kg"])
	luminosity_w = star_luminosity_watts(input_data["star_radius_m"], input_data["star_temperature_k"])
	teq_k = exoplanet_equilibrium_temperature(
		stellar_temperature_k=input_data["star_temperature_k"],
		stellar_radius_m=input_data["star_radius_m"],
		semi_major_axis_m=input_data["semi_major_axis_m"],
		albedo=float(input_data.get("albedo", 0.3)),
		redistribution_factor=float(input_data.get("redistribution_factor", 1.0)),
	)
	return {
		"surface_gravity_m_s2": gravity,
		"orbital_period_s": period_s,
		"stellar_luminosity_w": luminosity_w,
		"equilibrium_temperature_k": teq_k,
	}



