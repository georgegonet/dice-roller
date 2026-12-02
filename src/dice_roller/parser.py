from dataclasses import dataclass
import re

DICE_PATTERN = re.compile(r"^\s*(\d*)d(\d+)([+-]\d+)?\s*$", re.IGNORECASE)


@dataclass(frozen=True)
class DiceExpression:
    count: int
    sides: int
    modifier: int = 0

    def __str__(self) -> str:
        mod_str = f"{self.modifier:+d}" if self.modifier != 0 else ""
        return f"{self.count}d{self.sides}{mod_str}"


def parse_expression(notation: str) -> DiceExpression:
    """Parse standard tabletop dice notation (e.g., '2d6+3', 'd20', '4d6-1')."""
    if not notation or not isinstance(notation, str):
        raise ValueError("Dice notation must be a non-empty string.")

    match = DICE_PATTERN.match(notation)
    if not match:
        raise ValueError(
            f"Invalid dice notation '{notation}'. Expected format like '2d6', 'd20', or '4d6+2'."
        )

    count_str, sides_str, mod_str = match.groups()
    count = int(count_str) if count_str else 1
    sides = int(sides_str)
    modifier = int(mod_str) if mod_str else 0

    if count < 1:
        raise ValueError("Number of dice must be at least 1.")
    if sides < 2:
        raise ValueError("Number of sides must be at least 2.")

    return DiceExpression(count=count, sides=sides, modifier=modifier)