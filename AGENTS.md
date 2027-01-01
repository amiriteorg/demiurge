# Working on Demiurge

[PLAN.md](PLAN.md) is the plan. Work on one rung at a time, the lowest that hasn't passed.

## Rules

- Every number says **measured** (in the real world) or **simulated**. If it's a guess, say that.
- Commit the prediction before the measurement. Never edit a prediction afterwards; make a new one.
- When a robot handles things, seal two forecasts per try: before it moves, and after the first touch.
- Practise away from the case you'll be judged on. An engine's worst faults show up elsewhere.
- A prediction is a range. Report how often reality fell inside it, with position, rotation and outcome apart.
- Never test under the same conditions you practised in, and score the simplest baseline beside the simulator.
- Before trusting a simulated or fitted value, halve the time step. If the answer moves, the solver is being measured.
- Change a threshold only with the owner's word, and never after seeing the result it judges.
- Order nothing. Write the parts list and what it costs; the owner buys.
- Scans, films and recordings of the owner's home stay on the owner's machines: no repository, no server. Claude may look at full scans,
  pictures included (owner, 31 December 2026). No other AI service and no scan company may.
- This repository is public. Nothing goes in about the owner, their home, their servers or accounts.
- No code from `archive/`. Its repositories are read-only; reopening one needs the owner's word. One exception, by the owner's word: scanning.
  [`scan/`](scan/) builds on Bonk Scan.
- What people see and touch follows the [design language](docs/design-language.md). It never moves a pass mark.

## With the other projects

Hostile and Giteon have their own agents and rules. Ask them, and don't change their repositories from here. Plan only on
what they say exists today.

## Commands

```sh
cd engine && cargo test && cargo clippy --all-targets          # our physics engine
cd rungs/0-ruler && uv run --python 3.13 --with mujoco==4.2.0 python check.py 3   # rung 0, about two minutes
cd scan && uv run --python 3.12 --with-requirements requirements.txt python test_scan.py   # scanning, about a minute
cd scan && ./app/test.sh                                       # the scan app's logic and file, on a Mac
python3 research/plot_loads.py                                 # charts of the reports, standard library only
```
