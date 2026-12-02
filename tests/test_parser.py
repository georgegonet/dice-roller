import pytest
from dice_roller.parser import DiceExpression, parse_expression


def test_parse_standard_notation():
    assert parse_expression("2d6") == DiceExpression(count=2, sides=6, modifier=0)


def test_parse_omitted_count_defaults_to_one():
    assert parse_expression("d20") == DiceExpression(count=1, sides=20, modifier=0)


def test_parse_positive_and_negative_modifiers():
    assert parse_expression("4d6+2") == DiceExpression(count=4, sides=6, modifier=2)
    assert parse_expression("1d8-1") == DiceExpression(count=1, sides=8, modifier=-1)


def test_parse_case_insensitive_and_whitespace():
    assert parse_expression("  3D10+5 ") == DiceExpression(count=3, sides=10, modifier=5)


@pytest.mark.parametrize("bad_input", ["", "   ", "abc", "0d6", "2d0", "2d1", "2d6*3", "d"])
def test_parse_invalid_notation_raises(bad_input):
    with pytest.raises(ValueError):
        parse_expression(bad_input)