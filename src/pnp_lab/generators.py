from __future__ import annotations

import random
from itertools import combinations

from .cnf import CNF


def random_k_sat(
    num_variables: int,
    num_clauses: int,
    *,
    k: int = 3,
    seed: int = 0,
) -> CNF:
    """Generate a random k-SAT instance without repeated variables per clause."""

    if num_variables < k:
        raise ValueError("num_variables must be at least k")
    if num_clauses < 0:
        raise ValueError("num_clauses must be non-negative")

    rng = random.Random(seed)
    clauses: list[list[int]] = []
    for _ in range(num_clauses):
        variables = rng.sample(range(1, num_variables + 1), k)
        clauses.append([variable if rng.getrandbits(1) else -variable for variable in variables])
    return CNF.from_clauses(clauses, num_variables=num_variables)


def planted_3_sat(
    num_variables: int,
    num_clauses: int,
    *,
    seed: int = 0,
) -> tuple[CNF, dict[int, bool]]:
    """Generate a 3-SAT instance together with a guaranteed satisfying assignment."""

    if num_variables < 3:
        raise ValueError("num_variables must be at least 3")

    rng = random.Random(seed)
    planted = {variable: bool(rng.getrandbits(1)) for variable in range(1, num_variables + 1)}
    clauses: list[list[int]] = []

    for _ in range(num_clauses):
        variables = rng.sample(range(1, num_variables + 1), 3)
        while True:
            clause = [variable if rng.getrandbits(1) else -variable for variable in variables]
            if any(planted[abs(literal)] == (literal > 0) for literal in clause):
                clauses.append(clause)
                break

    return CNF.from_clauses(clauses, num_variables=num_variables), planted


def pigeonhole(pigeons: int, holes: int | None = None) -> CNF:
    """Encode the pigeonhole principle as CNF.

    Variable x_(p,h) means that pigeon p is placed in hole h. The instance is
    unsatisfiable whenever pigeons > holes.
    """

    if pigeons < 1:
        raise ValueError("pigeons must be positive")
    holes = pigeons - 1 if holes is None else holes
    if holes < 1:
        raise ValueError("holes must be positive")

    def variable(pigeon: int, hole: int) -> int:
        return pigeon * holes + hole + 1

    clauses: list[list[int]] = []

    # Every pigeon occupies at least one hole.
    for pigeon in range(pigeons):
        clauses.append([variable(pigeon, hole) for hole in range(holes)])

    # No pigeon occupies two different holes.
    for pigeon in range(pigeons):
        for first, second in combinations(range(holes), 2):
            clauses.append([-variable(pigeon, first), -variable(pigeon, second)])

    # No hole contains two different pigeons.
    for hole in range(holes):
        for first, second in combinations(range(pigeons), 2):
            clauses.append([-variable(first, hole), -variable(second, hole)])

    return CNF.from_clauses(clauses, num_variables=pigeons * holes)
