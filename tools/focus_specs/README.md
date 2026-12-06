# Focus specs (TUR.20)

One TOML file per batch of new focuses; `python tools/gen_focus.py tools/focus_specs/<file>.toml` writes them into the
tree and both localisation files (see the docstring in `tools/gen_focus.py` for the format). Re-running a spec replaces
its own marked blocks. Plan and layout areas: `tools/plans/2.0.3-TUR.20-plan.md`.
