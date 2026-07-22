from pnp_lab.cnf import CNF, parse_dimacs
from pnp_lab.dpll import solve
from pnp_lab.generators import pigeonhole, planted_3_sat, random_k_sat


def test_dimacs_round_trip() -> None:
    formula = CNF.from_clauses([[1, -2], [2, 3], [-1]])
    assert parse_dimacs(formula.to_dimacs()) == formula


def test_satisfiable_formula() -> None:
    formula = CNF.from_clauses([[1, 2], [-1, 2], [1, -2]])
    result = solve(formula)
    assert result.satisfiable
    assert result.assignment is not None
    assert formula.evaluate(result.assignment) is True


def test_unsatisfiable_formula() -> None:
    formula = CNF.from_clauses([[1], [-1]])
    result = solve(formula)
    assert not result.satisfiable
    assert result.assignment is None


def test_pigeonhole_boundary() -> None:
    assert solve(pigeonhole(3, 3)).satisfiable
    assert not solve(pigeonhole(4, 3)).satisfiable


def test_planted_assignment_is_valid() -> None:
    formula, planted = planted_3_sat(12, 40, seed=11)
    assert formula.evaluate(planted) is True
    assert solve(formula).satisfiable


def test_random_generator_is_reproducible() -> None:
    first = random_k_sat(10, 25, seed=9)
    second = random_k_sat(10, 25, seed=9)
    assert first == second
