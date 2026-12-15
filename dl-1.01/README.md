# DL 1.01 — Signal Flow: Why Depth Is Hard

Companion material for DL 1.01 of **Deep Learning — The Complete Course** on
The Architect's AI Workshop. Course repository:
https://github.com/ranadhir19/deep-learning-complete-course

## What is in this folder

- `gradient_journey.py` — the Coding Session's code: a builder that makes
  depth a variable, a gradient-norm recorder (a stethoscope, not surgery),
  and the depth sweep. Requires `torch` and `numpy`. All data is generated
  in code with seed 101; no external dataset is downloaded.
- `exercise.md` — the Tutorial exercise: three traces, three verdicts.
- `traces/` — the three recorded runs the exercise is about. Each CSV holds
  one row per training step: the loss, then the gradient norm of every
  layer, input layer first, output layer last.
  - `trace_a.csv` — 17 layers, 120 steps
  - `trace_b.csv` — 25 layers, 120 steps
  - `trace_c.csv` — 37 layers, 120 steps
- `reference_solution.md` — the sealed configurations behind each trace,
  the intended evidence sentences, and the remedy mapping. Open it only
  after your own attempt; the exercise grades the reading, not the guess.

## The order to work in

1. Run `gradient_journey.py` and reproduce its depth sweep (Learning
   Session and Coding Session).
2. Work the exercise in `exercise.md`: for each trace, write the evidence
   sentence before the verdict.
3. Open `reference_solution.md` and mark your own work with its scheme.
