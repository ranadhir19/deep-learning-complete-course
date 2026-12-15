# DL 1.01 Exercise — Reference Solution

**Open after your attempt.** This file gives the sealed configuration
behind each trace, the intended evidence sentence, and the remedy
mapping. Mark your own work with the scheme in `exercise.md`: verdict
correctness 30 percent, evidence sentence 30 percent, honesty 20
percent, communication 20 percent; pass mark 70 with the evidence and
honesty floors.

## How the traces were made

All three runs use the `gradient_journey.py` code pattern in this
folder: the same generated data (seed 101, ten clusters, 1,600 training
points), the same width (64), the same activation (tanh), the same step
budget (120 full-batch steps, SGD). Only the depth, the weight scale
and the learning rate differ, as listed per trace. The tables were
recorded from actual executions of that code (PyTorch, 2026-12-14);
held-out accuracy is stated for each run because a trace you cannot
check against an outcome is a rumour.

## Trace A — the exploding dynamic

**Sealed configuration:** 16 hidden layers (17 recorded layers including
the output layer), weight scale 1.4, learning rate 1.0, seed 101,
120 steps. Held-out accuracy 0.192 — barely above the 0.10 chance level.

**Intended evidence sentence:** on step 1 the gradient norms sit in a
healthy band (0.15 to 1.14) and the loss is 2.269, and the loss even
dips briefly as the run begins to learn, so the network was born
trainable; by step 10 the loss has spiked to 14.83 with the largest
gradient norm at 9.0, and from step 20 onward the loss stays between
about 8.6 and 14.3 for the remaining hundred steps — the run became
unstable and never recovered, which rules out a structural vanishing
gradient, whose signature is present in full from the first step.

**Verdict:** an exploding dynamic, not a structural collapse.

**Remedy mapping:** the size of the updates relative to the landscape —
learning rate and gradient clipping, DL 1.03's territory, practised
under DL 1.04's debugging discipline.

## Trace B — the healthy control

**Sealed configuration:** 24 hidden layers (25 recorded layers),
weight scale 1.4, learning rate 0.05, seed 101, 120 steps. Held-out
accuracy 0.783.

**Intended evidence sentence:** at every step the gradient norms stay
within about one order of magnitude across all 25 layers (final step:
0.111 to 0.798, first layer 0.159 against last layer 0.271), and the
loss falls steadily from 2.361 to 0.478 — no collapse toward the input,
no growth across steps, so neither pathology is present, which rules
out calling the run sick on depth alone.

**Verdict:** healthy.

**What to monitor instead:** the first-to-last layer gradient ratio as
depth, budget or learning rate grows — this run's ratio stays near one,
and a drift in it is the earliest warning either pathology gives.

## Trace C — the vanishing gradient, structural

**Sealed configuration:** 36 hidden layers (37 recorded layers),
weight scale 0.65, learning rate 0.05, seed 101, 120 steps. Held-out
accuracy 0.090 — at the 0.10 chance level.

**Intended evidence sentence:** the first layer's gradient norm is
about 3.8e-08 on the very first step and is unchanged at step 120,
while the loss stays at the chance value (2.302 to 2.304) for all
120 steps; a failure present in full from step 1 and immovable across
steps is structural, which rules out a training dynamic that develops
over time.

**Verdict:** the vanishing gradient, structural — this network was
born unable to teach its early layers.

**Remedy mapping:** the per-layer factor itself — initialisation scale
and normalisation, with residual paths as the third leg: DL 1.02.

## The habit the exercise is grading

Read in the fixed order — shape across depth, movement across steps,
loss last — and let the evidence sentence carry the verdict. Trace A
and Trace C both end as runs that learn nothing; only the traces,
read in that order, keep them apart.
