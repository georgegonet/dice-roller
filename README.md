# dice-roller

`dice-roller` is a Python command-line utility for rolling tabletop dice using standard `NdS+M` notation (such as `2d6`, `d20`, or `4d6+2`). It provides reproducible seeded rolls, drop-lowest filtering for ability score generation, d20 advantage/disadvantage mechanics, and multi-roll summary statistics (minimum, maximum, and average).

Built as a lightweight, zero-runtime-dependency CLI tool, it separates expression parsing from rolling logic so every rule and edge case can be verified deterministically.

## Installation

**Prerequisites:** Python 3.12+ and [`uv`](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/georgegonet/dice-roller.git
cd dice-roller
uv sync```

## Usage

Run the `roll` CLI through `uv run`:

```bash
uv run roll <expression> [options]
```

### Options
- `-d N`, `--drop-lowest N`: Drop the `N` lowest dice from each roll.
- `-a`, `--advantage`: Roll `2d20` and keep the higher die (valid only for `1d20`).
- `-D`, `--disadvantage`: Roll `2d20` and keep the lower die (valid only for `1d20`).
- `-r N`, `--repeat N`: Repeat the roll `N` times and display min/max/average stats.
- `-s INT`, `--seed INT`: Seed the random number generator for reproducible output.

## Examples

**1. Standard attack or damage roll with modifier:**
```bash
$ uv run roll 2d6+3 --seed 42
2d6+3: [6, 1] +3 = 10
```

**2. D&D ability score generation (4d6 drop lowest, repeated 6 times):**
```bash
$ uv run roll 4d6 --drop-lowest 1 --repeat 6 --seed 42
=== 4d6 (x6) ===
  Roll 1: [1, 6, 6] (dropped: [1]) -> 13
  Roll 2: [2, 2, 3] (dropped: [2]) -> 7
  Roll 3: [6, 6, 6] (dropped: [1]) -> 18
  Roll 4: [4, 5, 5] (dropped: [1]) -> 14
  Roll 5: [1, 1, 2] (dropped: [1]) -> 4
  Roll 6: [2, 5, 5] (dropped: [1]) -> 12
Summary -> Min: 4 | Max: 18 | Avg: 11.33
```

**3. Rolling a d20 check with advantage:**
```bash
$ uv run roll 1d20 --advantage --seed 7
1d20: [11] (dropped: [5]) = 11
```

## Running Tests

```bash
uv run pytest -v
```

## Known Limitations & Future Ideas
- Currently supports single-term expressions (`NdS+M`) rather than compound expressions like `2d6+1d4+2`.
- Future additions could include exploding dice (`!`) and JSON output formatting (`--json`).