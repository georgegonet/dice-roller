from dataclasses import dataclass
import random
from dice_roller.parser import DiceExpression


@dataclass(frozen=True)
class RollResult:
    expression: DiceExpression
    rolls: list[int]
    kept: list[int]
    dropped: list[int]
    total: int


@dataclass(frozen=True)
class BatchSummary:
    results: list[RollResult]
    minimum: int
    maximum: int
    average: float


def roll_dice(
    expr: DiceExpression,
    rng: random.Random | None = None,
    drop_lowest: int = 0,
    advantage: bool = False,
    disadvantage: bool = False,
) -> RollResult:
    """Execute a single dice expression roll with optional drop-lowest or advantage/disadvantage."""
    if advantage and disadvantage:
        raise ValueError("Cannot apply both advantage and disadvantage.")
    if drop_lowest < 0:
        raise ValueError("drop_lowest cannot be negative.")
    if drop_lowest >= expr.count:
        raise ValueError(
            f"Cannot drop {drop_lowest} dice when only rolling {expr.count}."
        )

    generator = rng if rng is not None else random.Random()

    if advantage or disadvantage:
        if expr.count != 1 or expr.sides != 20:
            raise ValueError("Advantage/disadvantage is only supported for 1d20 rolls.")
        rolls = [generator.randint(1, 20), generator.randint(1, 20)]
        sorted_rolls = sorted(rolls)
        if advantage:
            dropped = [sorted_rolls[0]]
            kept = [sorted_rolls[1]]
        else:
            kept = [sorted_rolls[0]]
            dropped = [sorted_rolls[1]]
    else:
        rolls = [generator.randint(1, expr.sides) for _ in range(expr.count)]
        if drop_lowest > 0:
            sorted_rolls = sorted(rolls)
            dropped = sorted_rolls[:drop_lowest]
            kept = sorted_rolls[drop_lowest:]
        else:
            dropped = []
            kept = list(rolls)

    total = sum(kept) + expr.modifier
    return RollResult(
        expression=expr,
        rolls=rolls,
        kept=kept,
        dropped=dropped,
        total=total,
    )


def roll_batch(
    expr: DiceExpression,
    repeat: int = 1,
    seed: int | None = None,
    drop_lowest: int = 0,
    advantage: bool = False,
    disadvantage: bool = False,
) -> BatchSummary:
    """Roll a dice expression one or more times and compute summary statistics."""
    if repeat < 1:
        raise ValueError("Repeat count must be at least 1.")

    rng = random.Random(seed)
    results = [
        roll_dice(
            expr,
            rng=rng,
            drop_lowest=drop_lowest,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        for _ in range(repeat)
    ]
    totals = [r.total for r in results]
    return BatchSummary(
        results=results,
        minimum=min(totals),
        maximum=max(totals),
        average=round(sum(totals) / len(totals), 2),
    )