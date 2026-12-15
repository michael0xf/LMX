"""Count what is left of the forms removed on 14 December in the committed active trees.

From the repository root:

    python -B lmx-dev/review/fable/tools/census_removed_forms.py [REVISION]

The count reads the committed text of REVISION (default HEAD) with `git grep`, so uncommitted
edits in the shared working tree do not affect it.  A hit is a line that matches the pattern;
it is NOT yet a defect: a text that names a form in order to cancel it matches as well.
The script prints totals by top folder, the files with most hits and a few sample lines.
"""
import collections
import subprocess
import sys

REVISION = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
PATHS = ["docs/spec", "docs/short", "docs/core_catalog", "html", "tests", "lmx-dev/kernel-3",
         "lmx-dev/bootstrap", "tools/lmx_dev", "READ.ME", "AGENTS.md", "AGENT_RULES.md"]
EXCLUDE = [":!docs/spec/reviews", ":!*.gz", ":!html/search-index", ":!*.pdf", ":!*.xlsx"]
SOURCES = ["*.lm2", "*.lm3", "*.lmx"]
TYPE = r"(u?int|u?long|size_t|u?char|double|float|ldouble|u?short|byte|bool|@[\w@\\\[\]()]*|\[[^\]]*\][\w@\\\[\]()]*)"
FORMS = [
    ("F1", "operatorPriority as the mark of an operator", r"operatorPriority", None),
    ("F2", "isArgument", r"\bisArgument\b", None),
    ("F3a", "lexical prefix node\\", r"\bnode\\", None),
    ("F3b", "lexical prefix up.", r"(?<![\w.])up\.[A-Za-z_(]", None),
    ("F4", "modifier dynamic:", r"(?<![\w.\\])dynamic:", None),
    ("F5", "group declaration of exactly one variable", r"^\s+" + TYPE + r": [a-z_]\w*( := [^,]*)?$", SOURCES),
    ("F6", "occurrence selected by a square prefix in a path", r"\\\[[0-9]+\][A-Za-z_]", None),
    ("F7", "placeholders e0, e1, n0 of a computed type head", r"\b(e0|e1|n0)\b", None),
    ("F8", "call form methods\\(dispatch(code(arg)))", r"\\\(dispatch\(", None),
    ("F9a", "Message-local symbolic type bindings", r"[Mm]essage-local symbolic", None),
    ("F9b", "indefinite type any in LMX code", r":\s?any\b|\bany:", SOURCES),
    ("F10", "one shared set of DATA places for a group",
     r"общ(ий|его|ему|ем|ее|ую|ие|их) DATA|общее место активного|один кадр на групп|"
     r"shared DATA|one DATA frame|same DATA frame|retained DATA frame", None),
    ("F11", "a space after the path operator in LMX code", r"[\w)]\\ [A-Za-z_(]", SOURCES),
]


def grep(pattern: str, globs) -> list[tuple[str, int, str]]:
    command = ["git", "grep", "-n", "-I", "-P", "-e", pattern, REVISION, "--"]
    if globs:
        command += [path + "/" + glob for path in PATHS if "." not in path.split("/")[-1] for glob in globs]
        command += [":(glob)" + path + "/**/" + glob for path in PATHS if "." not in path.split("/")[-1]
                    for glob in globs]
    else:
        command += PATHS
    command += EXCLUDE
    done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    hits = []
    seen = set()
    for line in done.stdout.split("\n"):
        parts = line.split(":", 3)
        if len(parts) < 4:
            continue
        key = (parts[1], parts[2])
        if key in seen:
            continue
        seen.add(key)
        hits.append((parts[1], int(parts[2]), parts[3]))
    return hits


revision = subprocess.run(["git", "rev-parse", "--short", REVISION], capture_output=True, text=True).stdout.strip()
print("revision", revision)
for code, title, pattern, globs in FORMS:
    hits = grep(pattern, globs)
    files = collections.Counter(path for path, _, _ in hits)
    tops = collections.Counter()
    for path, count in files.items():
        parts = path.split("/")
        tops["/".join(parts[:2]) if parts[0] in ("docs", "lmx-dev", "tools") else parts[0]] += count
    print("%s %s: %d hits in %d files" % (code, title, len(hits), len(files)))
    print("    by tree: " + ", ".join("%s %d" % item for item in tops.most_common(8)))
    print("    top files: " + ", ".join("%s %d" % item for item in files.most_common(5)))
    for path, number, text in hits[:6]:
        print("    %s:%d | %s" % (path, number, text.strip()[:130]))
