#!/usr/bin/env python3
"""Retired market executor. This compatibility entrypoint is fail-closed."""

from __future__ import annotations

import sys


DISABLED_MESSAGE = (
    "DISABLED: the legacy market executor is retired; "
    "no upload, market action, or execution log is permitted."
)


def main() -> int:
    print(DISABLED_MESSAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
