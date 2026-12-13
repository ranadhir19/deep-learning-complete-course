# Diagnosis log — template

Keep one log from DL 1.01 onward. This log becomes your Capstone 1 deliverable and is graded on its reasoning, not only on the final number.

| Prediction | Trace | Change |
|---|---|---|
| What you predicted before the run | What the trace actually showed (loss, gradient norms, activation statistics) | The single change you made, and why |

## Worked example (fictional teaching example)

Prediction: the fifty-layer network would train slowly but steadily. Trace: loss stayed flat and gradient norms shrank toward zero in the early layers. Change: only the initialisation scale was changed, then the run was repeated so the effect could be read cleanly.

Course repository: https://github.com/ranadhir19/deep-learning-complete-course
