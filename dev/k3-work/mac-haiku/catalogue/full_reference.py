#!/usr/bin/env python3
# dev/k3-work/mac-haiku/catalogue/full_reference.py (mac-haiku, 25 December 2026): the FULL catalogue database of the author's server,
# kept on disk. commander_rows.py writes only the public projection into build.sqlite; its private database lives in a TemporaryDirectory and
# is deleted. Mac-opus asked to compare the full database (CATALOGUE.md section 5: the sorted dump of every table equals the author's server),
# so this runs the same catalogue calls as commander_rows.py export(), up to the private database, and keeps that database.
# Nothing of the server is changed: the product and its lmx.rows are read as build.sh leaves them.
#   python3 -B dev/k3-work/mac-haiku/catalogue/full_reference.py BUILD KEPT
#   BUILD: the server's OUT folder (product/lmx and product/lmx.rows beside it); KEPT: a new folder for the full database
#   The result: KEPT/full.sqlite (a copy of the private database), KEPT/lmx (the private database as the catalogue wrote it).
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue  # noqa: E402  (the same module commander_rows.py imports)


def main(argv):
    if len(argv) != 3:
        print("usage: full_reference.py BUILD KEPT", file=sys.stderr)
        return 2
    build = Path(argv[1]).resolve()
    kept = Path(argv[2]).resolve()
    product = build / "product/lmx"
    rows = catalogue.rows_beside(product)
    if not rows.exists():
        print("no lmx.rows beside the product:", rows, file=sys.stderr)
        return 2
    kept.mkdir(parents=True, exist_ok=True)
    private = kept / "lmx"
    report = catalogue.build_application(build, private, "src", rows=rows)
    if report["result"] != "passed":
        print("Could not import the Tool's rows:", report.get("result"), file=sys.stderr)
        return 1
    database = catalogue.beside_database(private)
    if not database.exists():
        print("the private database was not written:", database, file=sys.stderr)
        return 1
    shutil.copyfile(database, kept / "full.sqlite")
    print("full database:", kept / "full.sqlite")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
