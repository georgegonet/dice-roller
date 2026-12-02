import argparse
import sys
from dice_roller.parser import parse_expression
from dice_roller.roller import roll_batch


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="roll",
        description="Roll tabletop dice using standard NdS+M notation (e.g., 2d6, d20, 4d6+2).",
    )
    parser.add_argument(
        "expressions",
        nargs="+",
        help="One or more dice expressions to roll (e.g., 2d6 1d20+5).",
    )
    parser.add_argument(
        "-d",
        "--drop-lowest",
        type=int,
        default=0,
        metavar="N",
        help="Drop the N lowest dice from each roll (e.g., 4d6 --drop-lowest 1).",
    )
    parser.add_argument(
        "-a",
        "--advantage",
        action="store_true",
        help="Roll 2d20 and keep the highest die (only valid for 1d20).",
    )
    parser.add_argument(
        "-D",
        "--disadvantage",
        action="store_true",
        help="Roll 2d20 and keep the lowest die (only valid for 1d20).",
    )
    parser.add_argument(
        "-r",
        "--repeat",
        type=int,
        default=1,
        metavar="N",
        help="Number of times to repeat each roll expression (default: 1).",
    )
    parser.add_argument(
        "-s",
        "--seed",
        type=int,
        default=None,
        metavar="INT",
        help="Optional random seed for reproducible rolls.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        for idx, raw_expr in enumerate(args.expressions):
            expr = parse_expression(raw_expr)
            # Offset seed per expression if multiple expressions are passed
            expr_seed = (args.seed + idx) if args.seed is not None else None
            summary = roll_batch(
                expr,
                repeat=args.repeat,
                seed=expr_seed,
                drop_lowest=args.drop_lowest,
                advantage=args.advantage,
                disadvantage=args.disadvantage,
            )

            if args.repeat == 1:
                res = summary.results[0]
                dropped_note = f" (dropped: {res.dropped})" if res.dropped else ""
                mod_note = f" {expr.modifier:+d}" if expr.modifier != 0 else ""
                print(f"{expr}: {res.kept}{dropped_note}{mod_note} = {res.total}")
            else:
                print(f"=== {expr} (x{args.repeat}) ===")
                for i, res in enumerate(summary.results, start=1):
                    dropped_note = f" (dropped: {res.dropped})" if res.dropped else ""
                    print(f"  Roll {i}: {res.kept}{dropped_note} -> {res.total}")
                print(
                    f"Summary -> Min: {summary.minimum} | Max: {summary.maximum} | Avg: {summary.average}"
                )
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())