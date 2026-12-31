"""A toy test for a fictional course shop. No customer records or services."""

import sys


def can_open(purchased, requested):
    return bool(purchased) and purchased == requested


def buggy_example(purchased, requested):
    # Intentional bug: owning any course grants access to every course.
    return bool(purchased)


CASES = (
    ("own", "A", "A", True),
    ("other", "A", "B", False),
    ("guest", None, "A", False),
)


def main(args):
    if args not in ([], ["--demo-bug"]):
        print("Usage: python3 -B access.py [--demo-bug]", file=sys.stderr)
        return 2

    check = buggy_example if args else can_open
    failed = False
    for name, purchased, requested, expected in CASES:
        passed = check(purchased, requested) is expected
        print("PASS" if passed else "FAIL", name)
        failed = failed or not passed
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
