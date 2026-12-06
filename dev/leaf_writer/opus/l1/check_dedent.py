"""opus, 2026-11-30; sonnet, 2026-12-06: indentation check of .lm2 files before a build.

    python -I check_dedent.py FILE...                 # the current norm
    python -I check_dedent.py --former-p0 FILE...     # the former P0 error 13 (the stopped former line only)

Default: the norm of 6 Dec 2026 (work_plan.md#parser-semantic-closure-20261206, grammar#parser-semantic-boundary).
Closing a block is optional in DATA and CODE. A dedent to any established level completes any number of levels, so a
dedent of two or more levels is never reported, with or without `---`. What is still an error: a line that dedents to
a column that is no established level of the file (lmx-dev/bootstrap/syntax.py refuses the same). A step is not
assumed; a level is the indentation column of an earlier line that still encloses this one. Empty lines and comment
lines are skipped; only leading spaces count. Prints FILE:LINE for each such line and exits 1 when any is found.

--former-p0 reproduces the former P0 error 13 for the stopped former line only ("source level decrease must be one
step unless a tail cutter is used"): it finds the dedents of two or more steps without a tail cutter in .lm2 files,
before a build of the former compiler. A step is 4 spaces. Empty lines and comment lines are skipped. Prints
FILE:LINE for each code line whose depth is two or more below the depth of the previous code line; a `---` line is a
code line at its own depth, so `---` at each intermediate level makes a deep dedent legal. Exit 1 when any is found.
"""
import sys


def check_norm(paths):
    bad = 0
    for path in paths:
        columns = [0]
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                text = line.rstrip("\n").rstrip("\r")
                body = text.lstrip(" ")
                if not body or body.startswith("#"):
                    continue
                column = len(text) - len(body)
                if column > columns[-1]:
                    columns.append(column)
                    continue
                while len(columns) > 1 and columns[-1] > column:
                    columns.pop()
                if columns[-1] != column:
                    print("%s:%d: dedent to column %d, which is no established level (%s): %s"
                          % (path, n, column, ",".join(str(c) for c in columns), body[:80]))
                    bad += 1
                    columns.append(column)
    print("unestablished dedents:", bad)
    return bad


def check_former_p0(paths):
    bad = 0
    for path in paths:
        prev = 0
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                text = line.rstrip("\n").rstrip("\r")
                body = text.lstrip(" ")
                if not body or body.startswith("#"):
                    continue
                depth = (len(text) - len(body)) // 4
                # A tail cutter `---` may close several levels; at depth 0 a function ends with `return`/`end:` or the
                # next top-level form begins (the published sources compile with both).
                cutter = body.startswith("---")
                top = depth == 0
                if depth <= prev - 2 and not cutter and not top:
                    print("%s:%d: depth %d after %d: %s" % (path, n, depth, prev, body[:80]))
                    bad += 1
                prev = depth
    print("deep dedents:", bad)
    return bad


def main(argv):
    former = False
    paths = []
    for arg in argv:
        if arg == "--former-p0":
            former = True
        elif arg.startswith("--"):
            sys.stderr.write("usage: python -I check_dedent.py [--former-p0] FILE...\n")
            return 2
        else:
            paths.append(arg)
    bad = check_former_p0(paths) if former else check_norm(paths)
    return 1 if bad else 0


sys.exit(main(sys.argv[1:]))
