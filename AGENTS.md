# AGENTS.md

## Overview
`dice-roller` is a Python 3.12+ CLI application that parses standard tabletop dice notation (`NdS+M`) and evaluates single or batched dice rolls with drop-lowest and d20 advantage/disadvantage support.

## Setup & Running
- Install dependencies and sync virtual environment: `uv sync`
- Run the CLI: `uv run roll 2d6+3`
- View CLI help: `uv run roll --help`

## Testing
- Run the full test suite: `uv run pytest -v`
- CI runs `uv sync --locked` and `uv run pytest -v` automatically on every push to `main` via `.github/workflows/ci.yml`.

## Repository Layout
- `src/dice_roller/parser.py`: Regex parsing and validation for `NdS+M` dice expressions into immutable `DiceExpression` objects.
- `src/dice_roller/roller.py`: Pure rolling engine (`roll_dice`, `roll_batch`) accepting injectable `random.Random` instances for deterministic testing.
- `src/dice_roller/cli.py`: `argparse` CLI definition, terminal output formatting, and exit-code error handling.
- `tests/test_parser.py`: Unit tests for valid notation variants and malformed inputs.
- `tests/test_roller.py`: Unit tests for seeded reproducibility, drop-lowest, advantage/disadvantage, batch summaries, and CLI exit codes.
- `pyproject.toml`: Package metadata, `roll` console script entrypoint, and `pytest` dev dependency.

## Conventions & Guardrails
- **Separation of concerns:** Keep `parser.py` and `roller.py` free of `print()` or `sys.exit()` calls; raise `ValueError` on invalid inputs and handle terminal output/exit codes in `cli.py`.
- **Zero runtime dependencies:** Rely on Python standard library modules (`re`, `random`, `argparse`, `dataclasses`) for core functionality.
- **Commit style:** Use concise conventional commit prefixes (`feat:`, `fix:`, `test:`, `ci:`, `docs:`).
- **Do not break:** Preserve the `roll = "dice_roller.cli:main"` entrypoint in `pyproject.toml` and keep `.github/workflows/ci.yml` passing on `main`.