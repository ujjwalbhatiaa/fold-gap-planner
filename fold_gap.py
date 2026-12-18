"""Plan leakage-aware chronological validation folds by ordered time group."""
import argparse
import json
import sys


def plan(groups, train, test, gap=0, step=None, window="expanding"):
    """Return half-open group-index ranges; no fold is partial."""
    if min(groups, train, test) < 1 or gap < 0:
        raise ValueError("groups, train, and test must be positive; gap cannot be negative")
    if step is None:
        step = test
    if step < 1 or window not in ("expanding", "sliding"):
        raise ValueError("step must be positive and window must be expanding or sliding")
    if train + gap + test > groups:
        raise ValueError("not enough time groups for a complete fold")
    return [
        {"fold": i, "train": [end - train if window == "sliding" else 0, end],
         "gap": [end, end + gap], "test": [end + gap, end + gap + test]}
        for i, end in enumerate(range(train, groups - gap - test + 1, step), start=1)
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--groups", type=int, required=True, help="number of ordered time groups")
    parser.add_argument("--train", type=int, required=True, help="initial training group count")
    parser.add_argument("--test", type=int, required=True, help="test groups per fold")
    parser.add_argument("--gap", type=int, default=0, help="unused groups before each test block")
    parser.add_argument("--step", type=int, help="stride in groups; defaults to --test")
    parser.add_argument("--window", choices=["expanding", "sliding"], default="expanding")
    args = parser.parse_args(argv)
    try:
        result = plan(**vars(args))
    except ValueError as exc:
        parser.error(str(exc))
    json.dump(result, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
