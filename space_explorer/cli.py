from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from .models.celestial import Planet, Star
from .physics.calculators import summarize_planet_conditions
from .sim.simulation import OrbitInitialConditions, OrbitSimulator
from .storage.sqlite_store import RunStore
from .visualization.plots import plot_orbit


def _cmd_compute(args: argparse.Namespace) -> None:
	input_data = {
		"planet_mass_kg": args.planet_mass_kg,
		"planet_radius_m": args.planet_radius_m,
		"star_mass_kg": args.star_mass_kg,
		"star_radius_m": args.star_radius_m,
		"star_temperature_k": args.star_temperature_k,
		"semi_major_axis_m": args.semi_major_axis_m,
		"albedo": args.albedo,
		"redistribution_factor": args.redistribution_factor,
	}
	res = summarize_planet_conditions(input_data)
	print(json.dumps(res, indent=2))


def _cmd_simulate(args: argparse.Namespace) -> None:
	conditions = OrbitInitialConditions(
		semi_major_axis_m=args.semi_major_axis_m,
		eccentricity=args.eccentricity,
		central_mass_kg=args.star_mass_kg,
	)
	sim = OrbitSimulator(conditions)
	results = sim.simulate(total_time_s=args.total_time_s, dt_s=args.dt_s)

	if args.save or args.plot or args.outfile:
		store = RunStore(Path(args.db))
		config = {
			"semi_major_axis_m": args.semi_major_axis_m,
			"eccentricity": args.eccentricity,
			"star_mass_kg": args.star_mass_kg,
			"total_time_s": args.total_time_s,
			"dt_s": args.dt_s,
		}
		jsonable = sim.to_jsonable(results)
		run_id = store.save_run("orbit", config, jsonable)
		print(f"Saved run id: {run_id}")

	if args.plot or args.outfile:
		plot_orbit(results["x_m"], results["y_m"], show=bool(args.plot), outfile=args.outfile)

	if not (args.save or args.plot or args.outfile):
		print(json.dumps({k: [float(x) for x in results[k][:10]] for k in results}, indent=2))


def build_parser() -> argparse.ArgumentParser:
	parser = argparse.ArgumentParser(prog="space-explorer", description="Space Exploration System CLI")
	sub = parser.add_subparsers(dest="command", required=True)

	p_compute = sub.add_parser("compute", help="Compute basic planetary/star conditions")
	p_compute.add_argument("--planet-mass-kg", type=float, required=True)
	p_compute.add_argument("--planet-radius-m", type=float, required=True)
	p_compute.add_argument("--star-mass-kg", type=float, required=True)
	p_compute.add_argument("--star-radius-m", type=float, required=True)
	p_compute.add_argument("--star-temperature-k", type=float, required=True)
	p_compute.add_argument("--semi-major-axis-m", type=float, required=True)
	p_compute.add_argument("--albedo", type=float, default=0.3)
	p_compute.add_argument("--redistribution-factor", type=float, default=1.0)
	p_compute.set_defaults(func=_cmd_compute)

	p_sim = sub.add_parser("simulate", help="Run a Keplerian orbit simulation")
	p_sim.add_argument("--semi-major-axis-m", type=float, required=True)
	p_sim.add_argument("--eccentricity", type=float, default=0.0)
	p_sim.add_argument("--star-mass-kg", type=float, required=True)
	p_sim.add_argument("--total-time-s", type=float, default=3.154e7)  # 1 year
	p_sim.add_argument("--dt-s", type=float, default=86400.0)  # 1 day
	p_sim.add_argument("--plot", action="store_true", help="Plot the orbit")
	p_sim.add_argument("--outfile", type=str, default="", help="Path to save plot image")
	p_sim.add_argument("--db", type=str, default="space_explorer.db", help="SQLite database path")
	p_sim.add_argument("--save", action="store_true", help="Store results in DB")
	p_sim.set_defaults(func=_cmd_simulate)

	return parser


def main() -> None:
	parser = build_parser()
	args = parser.parse_args()
	args.func(args)


if __name__ == "__main__":
	main()
