"""Wildfire risk scoring.

This module defines the *intended* public API for Fire Spotter's risk model.
The scoring logic here is a documented placeholder — it is NOT a validated
fire-risk model yet. See the roadmap in README.md and help us build it.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class RiskLevel(str, Enum):
    """Human-readable risk bands."""

    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    EXTREME = "extreme"


@dataclass
class Conditions:
    """Environmental conditions for a single location.

    Attributes are the signals that drive fire behavior. Units are documented
    so contributors and data-source adapters agree on a common contract.
    """

    temperature_c: float            # air temperature, Celsius
    relative_humidity: float        # 0–100 (%)
    wind_speed_kmh: float           # sustained wind, km/h
    days_since_rain: float          # dryness proxy
    fuel_load: float = 0.5          # 0–1, vegetation/fuel availability
    slope_deg: float = 0.0          # terrain slope, degrees


@dataclass
class RiskResult:
    """Output of a risk assessment."""

    score: float        # 0–100
    level: RiskLevel
    inputs: Conditions


def score_risk(conditions: Conditions) -> RiskResult:
    """Estimate wildfire risk for a location.

    ⚠️ PLACEHOLDER MODEL — not validated against real fire behavior.

    This is a transparent, intentionally simple heuristic so the API and data
    flow can be exercised end to end. Replacing this with a researched,
    validated model is the project's #1 roadmap item (see README.md).

    Args:
        conditions: the environmental :class:`Conditions` at a location.

    Returns:
        A :class:`RiskResult` with a 0–100 score and a :class:`RiskLevel`.
    """
    c = conditions

    # Each term pushes risk up; weights are illustrative only.
    dryness = max(0.0, (100.0 - c.relative_humidity)) / 100.0      # low humidity -> drier
    heat = max(0.0, (c.temperature_c - 10.0)) / 35.0               # hotter -> riskier
    wind = min(c.wind_speed_kmh, 80.0) / 80.0                      # stronger wind -> spreads
    drought = min(c.days_since_rain, 30.0) / 30.0                  # longer dry spell
    slope = min(c.slope_deg, 45.0) / 45.0                          # steeper -> faster spread

    raw = (
        0.28 * dryness
        + 0.20 * heat
        + 0.22 * wind
        + 0.18 * drought
        + 0.12 * slope
    )
    # Fuel availability scales the whole picture.
    raw *= 0.5 + 0.5 * max(0.0, min(c.fuel_load, 1.0))

    score = round(max(0.0, min(raw, 1.0)) * 100, 1)

    if score >= 75:
        level = RiskLevel.EXTREME
    elif score >= 50:
        level = RiskLevel.HIGH
    elif score >= 25:
        level = RiskLevel.MODERATE
    else:
        level = RiskLevel.LOW

    return RiskResult(score=score, level=level, inputs=c)
