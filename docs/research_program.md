# Research Program

## Central question

The P versus NP problem is asymptotic and mathematical. No finite collection of solver runs can settle it. The role of computation here is narrower: to expose structural phenomena, test reductions, reject false lemmas, and identify statements that may deserve formal proof.

## Working objects

The initial laboratory uses CNF-SAT because SAT is NP-complete and admits both transparent encodings and highly optimized reference solvers. The local solver is intentionally simple enough that every branching and propagation rule can be inspected.

## Initial experiment families

### Random 3-SAT

Random formulas allow controlled variation of the clause-to-variable ratio. The region near the satisfiability transition is particularly useful for comparing branching behavior, but observed finite-size effects must not be treated as asymptotic theorems.

### Planted 3-SAT

A hidden satisfying assignment is generated first, after which clauses are sampled subject to satisfying that assignment. This family distinguishes search difficulty from uncertainty about satisfiability.

### Pigeonhole principle

The standard CNF encoding gives a structured unsatisfiable family. It is useful for studying how search trees grow when the contradiction is global rather than immediately visible through local propagation.

## Measurements

Every experiment should record at least:

- generator name and all parameters;
- random seed;
- number of variables and clauses;
- satisfiability result;
- branching decisions;
- propagations;
- recursive calls;
- conflicts;
- elapsed wall-clock time;
- source commit.

Timing alone is not a reliable complexity measure because it depends on hardware, interpreter version, and implementation details. Search-tree statistics are therefore first-class outputs.

## Falsifiable near-term hypotheses

The following are experimental hypotheses, not established results:

1. Frequency-weighted branching will reduce the median search tree on random 3-SAT relative to selecting the smallest unassigned variable.
2. Pigeonhole instances will show more stable growth in decision count than random formulas of similar size.
3. Planted instances with high clause density will often become easier because propagation increasingly exposes the planted assignment.
4. Heuristic rankings will not remain constant across random and structured instance families.

Each hypothesis should be tested on preregistered parameter grids and multiple seeds.

## Proof-oriented directions

Computational work becomes mathematically useful when it supports a precise formal target. Candidate targets include:

- proving assignment preservation for a concrete reduction;
- deriving upper or lower bounds for a restricted solver model;
- identifying an invariant of a structured formula family;
- producing machine-checkable certificates for finite claims;
- finding minimal counterexamples to proposed combinatorial lemmas.

## Interpretation rule

A polynomial-looking curve over a small range is not evidence of a polynomial-time algorithm. Likewise, exponential behavior of one implementation is not evidence that every algorithm must be exponential. Reports must state exactly which algorithm, family, parameter range, and statistic were measured.
