import re
lines = open("p0.log", encoding="utf-8").read().splitlines()
indent = lambda s: len(s) - len(s.lstrip())
strip = lambda s: re.sub(r" ## @\d+\+\d+ \d+:\d+", "", s.strip())
seen = []
for i, line in enumerate(lines):
    if not any(h in line for h in ('frame head="probe"', 'frame head="sys' + chr(92) + 'compile"', 'frame head="sys' + chr(92) + 'nothing"')):
        continue
    body = []
    j = i + 1
    while j < len(lines) and indent(lines[j]) > indent(line):
        body.append(" " * (indent(lines[j]) - indent(line)) + strip(lines[j]))
        j += 1
    print(line.strip())
    print("\n".join(body))
    seen.append((strip(line), tuple(body)))
for n, (head, body) in enumerate(seen):
    print(n, head, "-> subtree", sorted(set(b for _, b in seen), key=len).index(body))
