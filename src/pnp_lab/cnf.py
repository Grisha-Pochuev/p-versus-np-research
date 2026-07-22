from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

Literal = int
Clause = tuple[Literal, ...]


@dataclass(frozen=True)
class CNF:
    """A Boolean formula in conjunctive normal form.

    Positive integers denote variables and negative integers denote negations.
    Variable numbering starts at one, following the DIMACS convention.
    """

    num_variables: int
    clauses: tuple[Clause, ...]

    def __post_init__(self) -> None:
        if self.num_variables < 0:
            raise ValueError("num_variables must be non-negative")
        for clause in self.clauses:
            if not clause:
                continue
            for literal in clause:
                if literal == 0:
                    raise ValueError("zero is not a valid literal")
                if abs(literal) > self.num_variables:
                    raise ValueError("literal exceeds declared variable count")

    @classmethod
    def from_clauses(cls, clauses: Iterable[Iterable[int]], num_variables: int | None = None) -> "CNF":
        normalized = tuple(tuple(dict.fromkeys(int(lit) for lit in clause)) for clause in clauses)
        inferred = max((abs(lit) for clause in normalized for lit in clause), default=0)
        declared = inferred if num_variables is None else num_variables
        if declared < inferred:
            raise ValueError("declared variable count is too small")
        return cls(declared, normalized)

    def evaluate(self, assignment: dict[int, bool]) -> bool | None:
        """Evaluate under a partial assignment.

        Returns True if every clause is satisfied, False if some clause is false,
        and None if the formula is not yet decided.
        """

        unresolved = False
        for clause in self.clauses:
            clause_satisfied = False
            clause_unresolved = False
            for literal in clause:
                value = assignment.get(abs(literal))
                if value is None:
                    clause_unresolved = True
                    continue
                if value == (literal > 0):
                    clause_satisfied = True
                    break
            if clause_satisfied:
                continue
            if not clause_unresolved:
                return False
            unresolved = True
        return None if unresolved else True

    def to_dimacs(self) -> str:
        lines = [f"p cnf {self.num_variables} {len(self.clauses)}"]
        lines.extend(" ".join(map(str, clause)) + " 0" for clause in self.clauses)
        return "\n".join(lines) + "\n"


def parse_dimacs(text: str) -> CNF:
    num_variables: int | None = None
    expected_clauses: int | None = None
    clauses: list[list[int]] = []
    pending: list[int] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("c"):
            continue
        if line.startswith("p"):
            fields = line.split()
            if len(fields) != 4 or fields[1] != "cnf":
                raise ValueError("invalid DIMACS header")
            num_variables = int(fields[2])
            expected_clauses = int(fields[3])
            continue
        for token in line.split():
            literal = int(token)
            if literal == 0:
                clauses.append(pending)
                pending = []
            else:
                pending.append(literal)

    if pending:
        raise ValueError("unterminated DIMACS clause")
    if num_variables is None or expected_clauses is None:
        raise ValueError("missing DIMACS header")
    if len(clauses) != expected_clauses:
        raise ValueError("DIMACS clause count does not match header")
    return CNF.from_clauses(clauses, num_variables=num_variables)


def load_dimacs(path: str | Path) -> CNF:
    return parse_dimacs(Path(path).read_text(encoding="utf-8"))
