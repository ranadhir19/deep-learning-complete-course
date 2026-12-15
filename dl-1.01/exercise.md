# DL 1.01 Exercise — Three Traces, Three Verdicts

Using the Coding Session's instrumentation code (`gradient_journey.py` in
this folder) as the starter material, you are given the recorded
gradient-norm tables and loss logs of three runs you have not seen, in the
`traces/` folder:

- `trace_a.csv` — 17 layers, 120 steps
- `trace_b.csv` — 25 layers, 120 steps
- `trace_c.csv` — 37 layers, 120 steps

Each CSV holds one row per step: the loss, then the gradient norm of every
layer, input layer first and output layer last. One of the three runs is
healthy. The other two are not, and they fail in different ways.

Read each trace in the Tutorial's order: the shape of the gradient across
depth first, its movement across steps second, the loss last.

## What to submit, for each trace

1. **The verdict** — the pathology, or "healthy".
2. **The evidence sentence** — the trace feature that forced the verdict
   (its shape across depth, its movement across steps, or its exact
   values), and the alternative reading that the same evidence rules out.
   Write the evidence sentence before the verdict; the order is the
   discipline.
3. **The remedy mapping** — the Module 1 topic the remedy belongs to
   (DL 1.02, DL 1.03 or DL 1.04), with one sentence of justification. For a
   healthy trace, say what you would monitor instead, and why.

## How it is marked

- Verdict correctness: 30 percent.
- Quality of the evidence sentence: 30 percent.
- Honesty — budgets, seeds and any ambiguity in the trace reported rather
  than smoothed over: 20 percent.
- Communication: 20 percent.

**Pass mark: 70 overall**, with two floors: the evidence dimension must
score at least half its marks (a correct verdict with no usable evidence
sentence fails), and the honesty dimension must score at least half its
marks (a submission that hides an ambiguous trace, a seed or a budget
fails on honesty regardless of its other marks). A verdict with no
evidence sentence scores zero on the evidence dimension regardless of
correctness.

## If a leg fails — redo routing

- **Correctness:** redo the DL 1.01 Whiteboard (the three chains computed
  by hand), then resubmit the three verdicts.
- **Evidence:** redo the DL 1.01 Tutorial's worked trace, then resubmit
  the evidence sentences only.
- **Honesty:** redo the DL 1.01 Learning Session's honesty segment, then
  resubmit with a signed seed, budget and ambiguity statement.
- **Communication:** redo the DL 1.01 Tutorial's closing segment, then
  resubmit the verdicts rewritten for a practitioner who was not in the
  room.

The reference solution is in `reference_solution.md` in this folder —
open it after your attempt.
