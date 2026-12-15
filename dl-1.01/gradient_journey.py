"""DL 1.01 Coding Session — instrumenting gradient norms across depth.
Original course code. Data is generated in code with a fixed seed.
Requires: torch, numpy. No external dataset is downloaded.
"""
import numpy as np
import torch
from torch import nn

SEED = 101

def make_data(seed=SEED, per_class=200, n_classes=10):
    rng = np.random.default_rng(seed)
    centres = rng.normal(0, 4.0, size=(n_classes, 2))
    xs, ys = [], []
    for label, centre in enumerate(centres):
        xs.append(rng.normal(centre, 0.7, size=(per_class, 2)))
        ys.append(np.full(per_class, label))
    x = np.concatenate(xs).astype(np.float32)
    y = np.concatenate(ys).astype(np.int64)
    order = rng.permutation(len(x))
    x, y = x[order], y[order]
    mu, sd = x.mean(0), x.std(0)
    x = (x - mu) / sd
    cut = int(0.8 * len(x))
    return (torch.tensor(x[:cut]), torch.tensor(y[:cut]),
            torch.tensor(x[cut:]), torch.tensor(y[cut:]))

def build(depth, width=64, scale=0.7, activation=nn.Tanh):
    layers, d_in = [], 2
    for _ in range(depth):
        lin = nn.Linear(d_in, width)
        nn.init.normal_(lin.weight, std=scale / np.sqrt(d_in))
        nn.init.zeros_(lin.bias)
        layers += [lin, activation()]
        d_in = width
    layers.append(nn.Linear(d_in, 10))
    return nn.Sequential(*layers)

def grad_norm_table(model):
    """One row: gradient norm of every Linear layer, input to output."""
    norms = []
    for module in model:
        if isinstance(module, nn.Linear):
            norms.append(0.0 if module.weight.grad is None
                         else float(module.weight.grad.norm()))
    return norms

def run(depth, scale, steps=60, lr=0.05):
    torch.manual_seed(SEED)
    xtr, ytr, xte, yte = make_data()
    model = build(depth, scale=scale)
    opt = torch.optim.SGD(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()
    table = []
    for _ in range(steps):
        opt.zero_grad()
        loss = loss_fn(model(xtr), ytr)
        loss.backward()
        table.append(grad_norm_table(model))
        opt.step()
    with torch.no_grad():
        acc = float((model(xte).argmax(1) == yte).float().mean())
    return float(loss), acc, table

if __name__ == "__main__":
    for depth in (4, 12, 30, 50):
        loss, acc, table = run(depth, scale=0.7)
        first, last = table[-1][0], table[-1][-1]
        print(f"depth={depth:2d} final loss={loss:.3f} "
              f"held-out acc={acc:.3f} first-layer grad={first:.3e} "
              f"last-layer grad={last:.3e}")
    loss, acc, table = run(12, scale=2.2)
    print(f"swelling run: final loss={loss} held-out acc={acc:.3f} "
          f"first-layer grad={table[-1][0]:.3e}")
