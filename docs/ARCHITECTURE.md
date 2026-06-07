# Fire Spotter — architecture

> Status: design + scaffold. This describes the intended shape of the system.

## Goal

Turn the signals that drive fire behavior into a clear risk picture anyone can
act on — free and self-hostable.

## Pipeline

```
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│  Data sources    │ -> │  Conditions      │ -> │  Risk model      │ -> │  Outputs         │
│  (open APIs)     │    │  (normalized)    │    │  score_risk()    │    │  score/map/alert │
└──────────────────┘    └──────────────────┘    └──────────────────┘    └──────────────────┘
   data_sources.py          risk.Conditions          risk.score_risk          (planned)
```

## Modules

| Module | Responsibility | Status |
|--------|----------------|--------|
| `firespotter/risk.py` | `Conditions`, `RiskResult`, `score_risk()` | Placeholder heuristic |
| `firespotter/data_sources.py` | Fetch + normalize public data into `Conditions` | Stub (`NotImplementedError`) |
| Risk mapping | Render risk across an area (GeoJSON / web) | Planned |
| Alerts | Notify when thresholds are crossed | Planned |

## Design principles

1. **Transparent** — anyone can read why a risk level was produced.
2. **Source-agnostic** — the model takes normalized `Conditions`; data adapters are swappable.
3. **Self-hostable** — no required paid service.
4. **Validated before trusted** — the placeholder model must be replaced with one
   tested against real fire events before it informs real decisions.

## Inputs the model should consider

- Weather: temperature, relative humidity, wind speed/direction
- Dryness: days since rain, drought index
- Fuel: vegetation type and load / moisture
- Terrain: slope and aspect

## Open questions

- Which public data sources give the best coverage for free?
- What spatial/temporal resolution is realistic?
- How do we communicate uncertainty honestly to non-experts?
