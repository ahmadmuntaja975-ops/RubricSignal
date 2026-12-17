"""Measure agreement between two graders with Cohen’s kappa and a disagreement log."""
import argparse
import json
from pathlib import Path
from collections import Counter


def analyze(ratings):
    first, second = map(Counter, zip(*ratings))
    n = len(ratings)
    diff = [i for i, (a, b) in enumerate(ratings) if a != b]
    observed = 1 - len(diff) / n
    chance = sum(first[x] * second[x] for x in first) / n**2
    return dict(agreement=observed, expected=chance, disagreements=diff,
                kappa=(observed - chance) / (1 - chance) if chance < 1 else None)


EXAMPLE = {'ratings': [['A', 'A'], ['B', 'A'], ['B', 'B'], ['A', 'B']]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["kappa"] == 0 and output["disagreements"] == [1,3]):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
