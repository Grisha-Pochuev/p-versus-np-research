# Experiments

Each experiment should live in a dated directory:

```text
experiments/YYYY-MM-DD-short-name/
```

Recommended contents:

```text
README.md          Question, hypothesis, and parameter grid
commands.txt       Exact commands used
results.jsonl      One JSON object per run
summary.md         Observations and limitations
environment.txt    Python version, operating system, and hardware
```

## Minimum reporting standard

An experiment record is complete only when another person can reproduce the instance family and rerun the same commands from a named commit.

Every summary must distinguish:

- implementation validation;
- finite observations;
- statistical patterns;
- conjectural explanations;
- proved statements.

Do not report a solver timeout as an unsatisfiable result. Do not infer asymptotic complexity from elapsed time alone. Preserve raw records even when a run contradicts the working hypothesis.

## Suggested first run

```bash
mkdir -p experiments/2026-07-22-random-3sat-baseline
python scripts/run_benchmark.py \
  --family random-3sat \
  --variables 24 \
  --ratio 4.25 \
  --instances 20 \
  --seed 100 \
  > experiments/2026-07-22-random-3sat-baseline/results.jsonl
```

The directory should be committed only after the command, environment, and interpretation notes are added.
