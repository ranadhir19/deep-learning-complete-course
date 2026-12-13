# Introduction — Deep Learning — The Complete Course

Companion material for the course Introduction video on The Architect's AI Workshop.

Course repository: https://github.com/ranadhir19/deep-learning-complete-course

## What this introduction does

By the end of the introduction, you will know whether this course is for you, how it is built, and exactly what to do first. This course assumes you have already met deep learning once: backpropagation and what a gradient is doing, the standard optimisers, at least one convolutional network and at least one sequence model trained, and reading a training curve. If that does not fit yet, take the Machine Learning pathway first — that is directions, not a failure. This course deliberately does not repeat the first exposure.

## The four teaching commitments

1. Training is the subject, not the setup.
2. Every architecture is built from scratch once, by hand, before any framework version appears.
3. Pathologies are curriculum: dead units, divergence, silent shape errors and false plateaus are produced deliberately, diagnosed from their traces, and fixed on camera.
4. Every claim is a run: comparative numbers come from the course's own controlled runs, with seeds and budgets stated.

## Roadmap — three modules, twelve topics, three capstones

### Module 1 — Training deep networks as a craft
- DL 1.01 Signal flow and why depth is hard
- DL 1.02 Initialisation and normalisation
- DL 1.03 Optimisation in depth
- DL 1.04 Precision, scale and the debugging discipline
- Capstone 1: Train it properly — rescue a training run that was configured to fail and defend every fix with trace evidence.

### Module 2 — Architectures by modality, in depth
- DL 2.01 The convolutional family in depth
- DL 2.02 Sequence and attention, ending in a complete transformer built end to end from scratch
- DL 2.03 Graph neural networks
- DL 2.04 Representation learning and self-supervision
- Capstone 2: Build the architecture — implement one architecture faithfully, then remove one component at a time and interpret what changes.

### Module 3 — Generative and efficient deep learning
- DL 3.01 Autoencoders and variational autoencoders
- DL 3.02 Generative adversarial networks and diffusion models
- DL 3.03 Efficient deep learning through distillation, quantisation and pruning
- DL 3.04 Deep learning systems — where large models actually live
- Capstone 3: Build and ship — train a real model, evaluate it honestly, compress it for a stated deployment budget, and serve it with a reproducibility package.

## Format

Every topic is taught four ways: a Learning Session, a Whiteboard session, a Coding Session, and a Tutorial with an exercise. Twelve topics, four parts each: 48 lessons. Three capstones, a trailer and the introduction bring the course to 56 videos.

## How to study

Watch in order. Do each exercise before opening its reference solution. Keep a diagnosis log from the very first topic (see diagnosis_log_template.md): what you predicted, what the trace showed, what you changed.

## Honesty rule

Report the number you obtained, the seed and budget behind it, and the pathologies you found. A capstone that reports a number it did not obtain fails on honesty, whatever its other marks.

## Start here

1. Work through readiness_self_check.md and answer the five questions honestly.
2. Write your first diagnosis-log entry using diagnosis_log_template.md.
3. Continue to DL 1.01, Signal flow — why depth is hard.
