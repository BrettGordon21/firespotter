"""Exercise the (placeholder) Fire Spotter API end to end.

Run:  python examples/quickstart.py
"""

import os
import sys

# Make the repo root importable when run directly (python examples/quickstart.py).
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from firespotter import Conditions, score_risk

# Try a hot, dry, windy day vs. a calm, humid one.
scenarios = {
    "Hot / dry / windy": Conditions(
        temperature_c=38, relative_humidity=12, wind_speed_kmh=45,
        days_since_rain=21, fuel_load=0.8, slope_deg=20,
    ),
    "Mild / humid / calm": Conditions(
        temperature_c=22, relative_humidity=70, wind_speed_kmh=8,
        days_since_rain=2, fuel_load=0.3, slope_deg=3,
    ),
}

print("Fire Spotter — placeholder risk demo (NOT a validated model)\n")
for name, cond in scenarios.items():
    result = score_risk(cond)
    print(f"  {name:22s} -> score {result.score:5.1f}  ({result.level.value})")

print("\nThis is a scaffold. Help build the real model: see README.md roadmap.")
