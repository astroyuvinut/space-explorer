"""Space Explorer: calculations, simulations, and visualization for celestial bodies.

This package provides:
- Physics calculators for gravity, orbital periods, stellar luminosity
- Data models for planets, stars, and exoplanets
- A simple Keplerian orbit simulator
- Visualization utilities for orbits and time series
- A lightweight SQLite-backed run store

CLI entrypoint: `space-explorer`
"""

from .physics import calculators as physics
from .models.celestial import Planet, Star

__all__ = [
	"physics",
	"Planet",
	"Star",
]



