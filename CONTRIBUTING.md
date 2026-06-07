# Contributing to Fire Spotter

Thanks for helping build an open tool that protects people and property. 🔥

Fire Spotter is in its **early scaffold** stage, so there's plenty of foundational work where your help matters.

## Ways to contribute

- **Data sources** — know a good public API for weather, drought, fuel/vegetation, or terrain data? Open an issue describing it.
- **Modeling** — help define and implement the wildfire risk score (`firespotter/risk.py`).
- **Validation** — if you're a responder or researcher, help test predictions against real conditions in your region.
- **Docs** — improve `docs/ARCHITECTURE.md` or the README.
- **Bugs & ideas** — open an issue.

## Getting started

```bash
git clone https://github.com/BrettGordon21/firespotter.git
cd firespotter
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python examples/quickstart.py
```

## Pull requests

1. Fork the repo and create a branch (`git checkout -b feature/my-change`).
2. Make your change. Keep functions small and documented.
3. Open a PR describing **what** changed and **why**.

## Code of conduct

Be kind, be constructive, and remember the goal: a free tool that helps firefighters and at-risk communities. Decisions favor the safety and trust of the people who depend on this software.

## License

By contributing, you agree your contributions are licensed under the project's [MIT License](LICENSE).
