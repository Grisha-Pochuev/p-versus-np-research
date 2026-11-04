# P versus NP Research

An experimental workspace for studying the **P versus NP problem** through small, reproducible computations involving Boolean satisfiability, reductions, search trees, and benchmark families.

> **Project status:** exploratory research infrastructure. This repository does not claim a proof of `P = NP` or `P != NP`.

## Motivation

The P versus NP problem asks whether every problem whose proposed solutions can be verified in polynomial time can also be solved in polynomial time. SAT is the canonical NP-complete problem, so it provides a concrete laboratory for studying the gap between efficient verification and apparently expensive search.

This repository focuses on questions that can be investigated computationally without confusing experiments with proofs:

- How do branching heuristics change DPLL search-tree size?
- Which structured SAT families are difficult for a simple solver?
- How do elementary reductions affect instance size and solver behavior?
- What empirical signatures distinguish random, planted, and highly structured formulas?
- Which observations remain stable across seeds and instance sizes?

## Repository layout

```text
src/pnp_lab/          Core CNF representation, generators, and DPLL solver
scripts/              Command-line benchmark runner
tests/                Correctness tests for the experimental code
docs/                 Research notes and methodological constraints
experiments/          Conventions for reproducible experiment records
.github/workflows/    Automated test workflow
```

## Quick start

```bash
python -m pip install -e .[dev]
pytest
python scripts/run_benchmark.py --family random-3sat --variables 24 --instances 10 --seed 7
python scripts/run_benchmark.py --family pigeonhole --pigeons 5
```

The benchmark command prints one JSON record per instance. Records include satisfiability, decisions, propagations, recursive calls, elapsed time, and the generator parameters.

## Current baseline

The first baseline is a deliberately compact DPLL solver with:

- unit propagation;
- pure-literal elimination;
- a frequency-based branching heuristic;
- exact model validation;
- deterministic behavior for a fixed formula.

It is not intended to compete with modern CDCL solvers. Its purpose is to expose a transparent search process that can be instrumented and modified.

## Research discipline

Computational evidence can refute a universal claim by producing a valid counterexample, but finite experiments cannot prove an asymptotic statement such as `P = NP` or `P != NP`. Results in this repository should therefore be classified as one of:

1. verified implementation facts;
2. finite experimental observations;
3. conjectures suggested by data;
4. formally proved statements.

These categories should never be merged in reports.

## Planned directions

- Add exact encodings for graph coloring and Hamiltonian path.
- Compare branching heuristics on matched benchmark sets.
- Record full search-tree profiles rather than only elapsed time.
- Add proof traces for unsatisfiable instances.
- Study scaling near the random 3-SAT phase-transition region.
- Implement small reduction chains and verify assignment preservation.

## License

MIT License. See [LICENSE](LICENSE).

Subscribe to my Telegram blog, where I write about psychology and much more: https://t.me/let_people_dance
