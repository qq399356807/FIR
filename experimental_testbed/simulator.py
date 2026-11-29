#!/usr/bin/env python3
"""Generate reproducible FIR v1.1 synthetic data; never empirical observations."""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path
from typing import Iterable

DATA_STATUS = "SYNTHETIC_SIMULATION_ONLY"
CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))


def assignments(trials_per_cell: int, rng: random.Random) -> Iterable[tuple[int, int, int]]:
    """Yield balanced 2x2 assignments in randomized four-trial blocks."""
    if trials_per_cell <= 0:
        raise ValueError("trials_per_cell must be positive")
    if trials_per_cell % 1:
        raise ValueError("trials_per_cell must be an integer")
    for block in range(trials_per_cell):
        order = list(CELLS)
        rng.shuffle(order)
        for a, b in order:
            yield block, a, b


def generate_model(model: str, trials_per_cell: int, seed: int) -> list[dict[str, int | str]]:
    if model not in {"target", "negative_control"}:
        raise ValueError("model must be 'target' or 'negative_control'")
    rng = random.Random(seed)
    rows: list[dict[str, int | str]] = []
    for trial, (block, a, b) in enumerate(assignments(trials_per_cell, rng), start=1):
        c_t = rng.randint(0, 1)  # deliberately independent and unused below
        noise = int(rng.random() < 0.10)
        if model == "target":
            c_next = a ^ b ^ noise
        else:
            c_next = a ^ noise
        rows.append({
            "data_status": DATA_STATUS,
            "model": model,
            "block": block + 1,
            "trial": trial,
            "A": a,
            "B": b,
            "C_t": c_t,
            "C_next": c_next,
            "noise": noise,
            "seed": seed,
        })
    return rows


def write_csv(path: Path, rows: list[dict[str, int | str]]) -> None:
    if not rows:
        raise ValueError("no rows to write")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--trials-per-cell", type=int, default=400)
    parser.add_argument("--output", type=Path, default=Path("fir_synthetic.csv"))
    args = parser.parse_args()

    target = generate_model("target", args.trials_per_cell, args.seed)
    control = generate_model("negative_control", args.trials_per_cell, args.seed + 1)
    write_csv(args.output, target + control)
    print(f"Wrote {len(target) + len(control)} SYNTHETIC rows to {args.output}")
    print("These rows are simulated software outputs, not empirical observations.")


if __name__ == "__main__":
    main()
