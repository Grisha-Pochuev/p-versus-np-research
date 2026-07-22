from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

from .cnf import CNF, Clause


@dataclass
class SolverStats:
    decisions: int = 0
    propagations: int = 0
    recursive_calls: int = 0
    conflicts: int = 0


@dataclass(frozen=True)
class SolveResult:
    satisfiable: bool
    assignment: dict[int, bool] | None
    stats: SolverStats
    elapsed_seconds: float


def _simplify(clauses: tuple[Clause, ...], variable: int, value: bool) -> tuple[Clause, ...] | None:
    true_literal = variable if value else -variable
    false_literal = -true_literal
    reduced: list[Clause] = []

    for clause in clauses:
        if true_literal in clause:
            continue
        if false_literal in clause:
            new_clause = tuple(lit for lit in clause if lit != false_literal)
            if not new_clause:
                return None
            reduced.append(new_clause)
        else:
            reduced.append(clause)
    return tuple(reduced)


def _unit_literals(clauses: tuple[Clause, ...]) -> list[int]:
    return [clause[0] for clause in clauses if len(clause) == 1]


def _pure_literals(clauses: tuple[Clause, ...], assigned: set[int]) -> list[int]:
    polarity: dict[int, int] = {}
    for clause in clauses:
        for literal in clause:
            variable = abs(literal)
            if variable in assigned:
                continue
            sign = 1 if literal > 0 else -1
            previous = polarity.get(variable, 0)
            if previous == 0:
                polarity[variable] = sign
            elif previous != sign:
                polarity[variable] = 2
    return [variable * sign for variable, sign in polarity.items() if sign in (-1, 1)]


def _choose_variable(clauses: tuple[Clause, ...], assigned: set[int]) -> int:
    frequency: dict[int, int] = {}
    for clause in clauses:
        weight = max(1, 8 - len(clause))
        for literal in clause:
            variable = abs(literal)
            if variable not in assigned:
                frequency[variable] = frequency.get(variable, 0) + weight
    if not frequency:
        raise RuntimeError("no unassigned variable remains")
    return max(frequency, key=lambda variable: (frequency[variable], -variable))


def _search(
    clauses: tuple[Clause, ...],
    assignment: dict[int, bool],
    stats: SolverStats,
) -> dict[int, bool] | None:
    stats.recursive_calls += 1

    while True:
        if not clauses:
            return assignment
        if any(len(clause) == 0 for clause in clauses):
            stats.conflicts += 1
            return None

        changed = False
        for literal in _unit_literals(clauses):
            variable, value = abs(literal), literal > 0
            existing = assignment.get(variable)
            if existing is not None and existing != value:
                stats.conflicts += 1
                return None
            if existing is None:
                assignment = dict(assignment)
                assignment[variable] = value
                stats.propagations += 1
            simplified = _simplify(clauses, variable, value)
            if simplified is None:
                stats.conflicts += 1
                return None
            clauses = simplified
            changed = True

        if changed:
            continue

        pure = _pure_literals(clauses, set(assignment))
        if pure:
            for literal in pure:
                variable, value = abs(literal), literal > 0
                assignment = dict(assignment)
                assignment[variable] = value
                stats.propagations += 1
                simplified = _simplify(clauses, variable, value)
                if simplified is None:
                    stats.conflicts += 1
                    return None
                clauses = simplified
            continue
        break

    variable = _choose_variable(clauses, set(assignment))
    stats.decisions += 1
    for value in (True, False):
        branch_assignment = dict(assignment)
        branch_assignment[variable] = value
        simplified = _simplify(clauses, variable, value)
        if simplified is None:
            stats.conflicts += 1
            continue
        result = _search(simplified, branch_assignment, stats)
        if result is not None:
            return result
    return None


def solve(formula: CNF) -> SolveResult:
    """Solve a CNF formula using a small deterministic DPLL implementation."""

    stats = SolverStats()
    start = perf_counter()
    assignment = _search(formula.clauses, {}, stats)
    elapsed = perf_counter() - start

    if assignment is not None:
        for variable in range(1, formula.num_variables + 1):
            assignment.setdefault(variable, False)
        if formula.evaluate(assignment) is not True:
            raise AssertionError("solver produced an invalid assignment")

    return SolveResult(
        satisfiable=assignment is not None,
        assignment=assignment,
        stats=stats,
        elapsed_seconds=elapsed,
    )
