"""Fire Spotter — open-source wildfire prediction & early detection.

Free for firefighters and everyone at risk.
Project status: early scaffold. See README.md.
"""

__version__ = "0.0.1"

from .risk import Conditions, RiskResult, score_risk  # noqa: F401
