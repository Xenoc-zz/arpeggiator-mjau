"""
Run every test module in one go.

    uv run python tests/run_all.py
"""

import sys
import traceback

from test_core import run_all as run_core
from test_player import run_all as run_player
from test_capture import run_all as run_capture

SUITES = [
    ("core", run_core),
    ("player", run_player),
    ("capture", run_capture),
]


def main() -> int:
    failures = 0
    for name, run in SUITES:
        print(f"\n=== {name} ===")
        try:
            ok = run()
        except Exception:
            traceback.print_exc()
            ok = False
        if not ok:
            failures += 1

    print()
    if failures:
        print(f"{failures} suite(s) failed")
        return 1
    print("All suites passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
