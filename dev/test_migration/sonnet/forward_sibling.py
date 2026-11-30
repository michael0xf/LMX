"""Former tests in which the code of a method calls, by its short name, a sibling method declared later at the same
level (the case of FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01), and what the migration cards say about them."""
from pathlib import Path
import re
import subprocess

ROOT = Path("C:/Nyasha_Planet/LMX")
DECL = re.compile(r"^(\s*)(fn|sub):\s+(\w+)")


def lines_of(text):
    out = []
    for raw in text.split("\n"):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        out.append((len(raw) - len(raw.lstrip()), stripped, raw))
    return out


def forward_calls(text):
    rows = lines_of(text)
    found = []
    for i, (depth, stripped, raw) in enumerate(rows):
        m = DECL.match(raw)
        if not m:
            continue
        name = m.group(3)
        end = i + 1
        while end < len(rows) and rows[end][0] > depth:
            end += 1
        body = rows[i + 1:end]
        later = set()
        j = end
        while j < len(rows) and rows[j][0] >= depth:
            n = DECL.match(rows[j][2])
            if n and rows[j][0] == depth:
                later.add(n.group(3))
            j += 1
        later.discard(name)
        declared_inside = {DECL.match(r[2]).group(3) for r in body if DECL.match(r[2])}
        for _, line, _ in body:
            if DECL.match(line):
                continue
            for call in re.findall(r"(?<![\\\w.])(\w+)\(", line):
                if call in later and call not in declared_inside:
                    found.append((name, call, depth))
    return sorted(set(found))


tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "selfbuild/tests", "tests/l2", "tests/parser",
                          "l2src/tests", "dev/l2src_sandbox/tests"], capture_output=True, text=True, check=True).stdout
cards = {}
for table in sorted((ROOT / "dev/test_migration").rglob("*.tsv")):
    rel = table.relative_to(ROOT).as_posix()
    if "bak" in rel or "cards" not in table.name or "git_head" in table.name or "before" in table.name:
        continue
    lines = table.read_text(encoding="utf-8", errors="replace").split("\n")
    head = lines[0].split("\t")
    if "class" not in head:
        continue
    k = head.index("class")
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) > k:
            cards.setdefault(Path(cells[0]).name, []).append((rel, cells[k], " | ".join(cells[k + 1:])))

hits = 0
for path in tracked.split("\n"):
    if not path.endswith((".lm2", ".lm3")):
        continue
    text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
    calls = forward_calls(text)
    if not calls:
        continue
    hits += 1
    name = Path(path).name
    print("%s | %s" % (path, ", ".join("%s->%s%s" % (a, b, "" if d == 0 else " (nested)") for a, b, d in calls)))
    for rel, cls, note in cards.get(name, []):
        print("    card %s: %s | %s" % (rel.replace("dev/test_migration/", ""), cls, note[:200]))
    for control in sorted((ROOT / "dev/test_migration").rglob(Path(name).stem + ".lm?.control")):
        print("    control file", control.relative_to(ROOT).as_posix())
print("files with the case:", hits)
