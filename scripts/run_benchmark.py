#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from pnp_lab.dpll import solve
from pnp_lab.generators import pigeonhole, planted_3_sat, random_k_sat


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run reproducible SAT baseline experiments")
    parser.add_argument(
        "--family",
        choices=("random-3sat", "planted-3sat", "pigeonhole"),
        default="random-3sat",
    )
    parser.add_argument("--variables", type=int, default=20)
    parser.add_argument("--clauses", type=int)
    parser.add_argument("--ratio", type=float, default=4.25)
    parser.add_argument("--instances", type=int, default=1)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--pigeons", type=int, default=5)
    parser.add_argument("--holes", type=int)
    return parser


def record_for(formula, *, family: str, seed: int | None, parameters: dict[str, object]) -> dict[str, object]:
    result = solve(formula)
    return {
        "family": family,
        "seed": seed,
        "variables": formula.num_variables,
        "clauses": len(formula.clauses),
        "satisfiable": result.satisfiable,
        "decisions": result.stats.decisions,
        "propagations": result.stats.propagations,
        "recursive_calls": result.stats.recursive_calls,
        "conflicts": result.stats.conflicts,
        "elapsed_seconds": round(result.elapsed_seconds, 9),
        "parameters": parameters,
    }


def main() -> None:
    args = build_parser().parse_args()

    if args.family == "pigeonhole":
        formula = pigeonhole(args.pigeons, args.holes)
        print(
            json.dumps(
                record_for(
                    formula,
                    family=args.family,
                    seed=None,
                    parameters={"pigeons": args.pigeons, "holes": args.holes},
                ),
                sort_keys=True,
            )
        )
        return

    num_clauses = args.clauses if args.clauses is not None else round(args.variables * args.ratio)
    for offset in range(args.instances):
        seed = args.seed + offset
        if args.family == "random-3sat":
            formula = random_k_sat(args.variables, num_clauses, k=3, seed=seed)
        else:
            formula, _ = planted_3_sat(args.variables, num_clauses, seed=seed)

        print(
            json.dumps(
                record_for(
                    formula,
                    family=args.family,
                    seed=seed,
                    parameters={
                        "requested_variables": args.variables,
                        "requested_clauses": num_clauses,
                        "ratio": args.ratio,
                    },
                ),
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
