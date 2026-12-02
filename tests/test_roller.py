import random
import pytest
from dice_roller.cli import main
from dice_roller.parser import parse_expression
from dice_roller.roller import roll_batch, roll_dice


def test_seeded_roll_is_reproducible():
    expr = parse_expression("3d6+2")
    first = roll_dice(expr, rng=random.Random(100))
    second = roll_dice(expr, rng=random.Random(100))
    assert first == second
    assert first.total == sum(first.kept) + 2


def test_drop_lowest_keeps_highest_dice():
    expr = parse_expression("4d6")
    result = roll_dice(expr, rng=random.Random(42), drop_lowest=1)
    assert len(result.rolls) == 4
    assert len(result.kept) == 3
    assert len(result.dropped) == 1
    assert result.dropped[0] == min(result.rolls)
    assert result.total == sum(result.kept)


def test_advantage_and_disadvantage_on_d20():
    expr = parse_expression("1d20")
    adv = roll_dice(expr, rng=random.Random(7), advantage=True)
    dis = roll_dice(expr, rng=random.Random(7), disadvantage=True)
    assert adv.kept[0] == max(adv.rolls)
    assert dis.kept[0] == min(dis.rolls)


def test_invalid_roller_options_raise():
    with pytest.raises(ValueError):
        roll_dice(parse_expression("2d6"), drop_lowest=2)
    with pytest.raises(ValueError):
        roll_dice(parse_expression("2d6"), advantage=True)
    with pytest.raises(ValueError):
        roll_dice(parse_expression("1d20"), advantage=True, disadvantage=True)


def test_batch_summary_and_cli_exit_codes(capsys):
    summary = roll_batch(parse_expression("2d6"), repeat=5, seed=42)
    assert len(summary.results) == 5
    assert summary.minimum <= summary.average <= summary.maximum

    assert main(["2d6+1", "--seed", "42"]) == 0
    out = capsys.readouterr().out
    assert "2d6+1:" in out

    assert main(["invalid_dice"]) == 1