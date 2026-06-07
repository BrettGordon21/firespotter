"""Adapters that turn public data into :class:`firespotter.risk.Conditions`.

STUB: no real data source is wired up yet. The intent is that each function
here fetches from an open API (weather, drought, fuel, terrain) and returns a
normalized ``Conditions`` object, so the risk model stays source-agnostic.

Contributors: implementing one of these against a real public API is a great
first contribution. See CONTRIBUTING.md.
"""

from __future__ import annotations

from .risk import Conditions


def conditions_for_location(latitude: float, longitude: float) -> Conditions:
    """Fetch current conditions for a lat/lon.

    Not implemented yet. The plan is to combine an open weather API with
    fuel/vegetation and terrain layers and normalize into ``Conditions``.
    """
    raise NotImplementedError(
        "No data source connected yet. See the roadmap in README.md — "
        "wiring up a public weather API is a good first contribution."
    )
