# Space Explorer

A modular Python toolkit for astrophysics simulation, orbit dynamics, and exoplanet habitability analysis.

## Features

- **Physics calculations** — gravity, orbital periods, luminosity, and equilibrium temperature for planets and stars
- **Orbit simulation** — time-stepped Keplerian orbit dynamics with configurable initial conditions
- **Habitability scoring** — ML-based habitability assessment for celestial bodies
- **Persistent storage** — SQLite-backed storage for simulation runs and results
- **Visualization** — orbital trajectory plots via Matplotlib and Plotly

## Project Structure

```
Project-S/
├── space_explorer/
│   ├── models/          # Planet and Star data models
│   ├── physics/         # Physics calculators
│   ├── sim/             # Orbit simulator
│   ├── storage/         # SQLite run storage
│   ├── visualization/   # Plotting utilities
│   ├── ml/              # Habitability scoring
│   └── cli.py           # CLI entry point
├── demo_full.py         # Full feature demo
└── pyproject.toml       # Project config & dependencies
```

## Installation

```bash
# Clone the repo and navigate into it
cd Project-S

# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -e .
```

## Usage

### CLI

**Compute planetary/stellar properties:**
```bash
python -m space_explorer.cli compute --help
```

**Run an orbit simulation:**
```bash
python -m space_explorer.cli simulate --help
```

### Demo

```bash
python demo_full.py
```

## Dependencies

| Category      | Packages                        |
|---------------|---------------------------------|
| Scientific    | numpy, scipy, astropy           |
| Visualization | matplotlib, plotly              |
| ML (optional) | torch, tensorflow               |
| Dev           | pytest, ruff, mypy              |

## Development

```bash
# Run tests
pytest

# Lint
ruff check .

# Type check
mypy space_explorer/
```
