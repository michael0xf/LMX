#!/usr/bin/env python3
"""Forward the staged draft to the active, source-preserving bootstrap.

There is no declaration rewrite or monkey patch. Dense groups and unsupported
new forms keep their original shape and receive the bootstrap's real refusal.
"""
from pathlib import Path
import sys

BOOTSTRAP = Path(__file__).resolve().parents[3] / "bootstrap"
sys.path.insert(0, str(BOOTSTRAP))
import bootstrap
import syntax

parse_source = syntax.parse_source


def main(argv=None):
    return bootstrap.main(argv)


if __name__ == "__main__":
    sys.exit(main())
