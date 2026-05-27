import sys
sys.path.insert(0, '.')

from space_explorer.models.celestial import Planet, Star
from space_explorer.physics.calculators import summarize_planet_conditions
from space_explorer.sim.simulation import OrbitInitialConditions, OrbitSimulator
from space_explorer.ml.habitability import HabitabilityFeatures, simple_habitability_score
from space_explorer.storage.sqlite_store import RunStore
from pathlib import Path

print("=" * 55)
print("       SPACE EXPLORER - FULL PROJECT DEMO")
print("=" * 55)

# 1. Celestial Models
sun   = Star(mass_kg=1.989e30, radius_m=6.957e8, effective_temperature_k=5778.0)
earth = Planet(mass_kg=5.972e24, radius_m=6.371e6, semi_major_axis_m=1.496e11, albedo=0.3)
mars  = Planet(mass_kg=6.39e23,  radius_m=3.389e6, semi_major_axis_m=2.279e11, albedo=0.25)

print()
print("[1] CELESTIAL MODELS")
print(f"  Sun  luminosity : {sun.luminosity_watts():.4g} W")
print(f"  Earth gravity   : {earth.surface_gravity():.4g} m/s2")
print(f"  Earth Teq       : {earth.equilibrium_temperature(sun):.2f} K")
print(f"  Mars  gravity   : {mars.surface_gravity():.4g} m/s2")
print(f"  Mars  Teq       : {mars.equilibrium_temperature(sun):.2f} K")

# 2. Physics Summary
print()
print("[2] PHYSICS SUMMARY (Earth-Sun)")
res = summarize_planet_conditions({
    "planet_mass_kg": 5.972e24, "planet_radius_m": 6.371e6,
    "star_mass_kg": 1.989e30,   "star_radius_m": 6.957e8,
    "star_temperature_k": 5778.0, "semi_major_axis_m": 1.496e11, "albedo": 0.3,
})
for k, v in res.items():
    print(f"  {k}: {v:.4g}")

# 3. Orbit Simulation
print()
print("[3] ORBIT SIMULATION (Earth, 1 year)")
ic  = OrbitInitialConditions(semi_major_axis_m=1.496e11, eccentricity=0.0167, central_mass_kg=1.989e30)
sim = OrbitSimulator(ic)
results = sim.simulate(total_time_s=3.154e7, dt_s=86400.0)
AU = 1.496e11
print(f"  Steps simulated : {len(results['t_s'])}")
print(f"  Orbital period  : {sim.period_s / 86400:.1f} days")
print(f"  X range (AU)    : {results['x_m'].min()/AU:.3f} to {results['x_m'].max()/AU:.3f}")
print(f"  Y range (AU)    : {results['y_m'].min()/AU:.3f} to {results['y_m'].max()/AU:.3f}")
print("  First 3 positions (AU):")
for i in range(3):
    t = results["t_s"][i] / 86400
    x = results["x_m"][i] / AU
    y = results["y_m"][i] / AU
    print(f"    day {t:.0f}  x={x:.4f}  y={y:.4f}")

# 4. Habitability Scores
print()
print("[4] HABITABILITY SCORES")
for name, planet, teq in [("Earth", earth, 254.8), ("Mars", mars, 210.1)]:
    feat = HabitabilityFeatures(
        planet_mass_kg=planet.mass_kg,
        planet_radius_m=planet.radius_m,
        semi_major_axis_m=planet.semi_major_axis_m,
        stellar_luminosity_w=sun.luminosity_watts(),
        equilibrium_temperature_k=teq,
    )
    score = simple_habitability_score(feat)
    bar = "#" * int(score * 20) + "-" * (20 - int(score * 20))
    print(f"  {name:<6}: [{bar}] {score:.2f}")

# 5. SQLite Storage
print()
print("[5] SQLITE STORAGE")
store  = RunStore(Path("demo_run.db"))
run_id = store.save_run("orbit", {"body": "Earth", "eccentricity": 0.0167}, sim.to_jsonable(results))
loaded = store.load_run(run_id)
print(f"  Saved run id  : {run_id}")
print(f"  Loaded name   : {loaded['name']}")
print(f"  Config stored : {loaded['config']}")
print(f"  Result keys   : {list(loaded['results'].keys())}")
print(f"  Created at    : {loaded['created_at']}")

print()
print("=" * 55)
print("  All 5 modules ran successfully.")
print("=" * 55)
