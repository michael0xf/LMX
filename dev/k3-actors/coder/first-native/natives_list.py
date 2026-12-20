"""The first list of proof 5 as a table: what the tool said on every native that stays, by form, with the methods (reading only).
Usage: python natives_list.py <a folder with <case>/tool.out files> <the markdown to write>
"""
from collections import defaultdict
from pathlib import Path
import sys

folder, out = Path(sys.argv[1]), Path(sys.argv[2])
forms = defaultdict(lambda: defaultdict(set))  # the form -> the method it stands in -> the cases
others = defaultdict(set)  # a line that is no form and no place -> the cases
per_case = {}
for file in sorted(folder.glob("*/tool.out")):
    case = file.parent.name
    lines = [line.rstrip("\n") for line in file.read_text(encoding="utf-8", errors="replace").split("\n") if line.strip()]
    per_case[case] = len(lines)
    pending = None
    for line in lines:
        if line.startswith("a form is not written yet: "):
            pending = line[len("a form is not written yet: "):]
            forms[pending]["(no place said)"].add(case)
            continue
        if line.startswith("in ") and pending is not None:
            forms[pending]["(no place said)"].discard(case)
            forms[pending][line[3:]].add(case)
            pending = None
            continue
        if line.startswith(("tool: exit", "the text of the unit", "at the name ")):
            continue
        others[line].add(case)
cases = sorted(per_case)
text = []
text.append("| the form the walk does not write | the methods it stands in (the cases, where not all) | in how many cases |")
text.append("| --- | --- | --- |")
for form in sorted(forms, key=lambda f: -sum(len(v) for v in forms[f].values())):
    row_cases = set()
    methods = []
    for method, here in sorted(forms[form].items()):
        if not here:
            continue
        row_cases |= here
        methods.append(method if len(here) == len(cases) else "%s (%s)" % (method, ", ".join(sorted(here))))
    text.append("| `%s` | %s | %d |" % (form, "; ".join(methods) or "—", len(row_cases)))
text.append("")
text.append("| what was said after the walk, of the unit's text or of its reading | in the cases |")
text.append("| --- | --- |")
for line, here in sorted(others.items(), key=lambda item: -len(item[1])):
    text.append("| %s | %d: %s |" % (line.replace("|", "\\|"), len(here), ", ".join(sorted(here))))
text.append("")
text.append("The cases, with the number of lines the tool said on each: " + "; ".join("%s %d" % (case, per_case[case]) for case in cases) + ".")
out.write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
print("\n".join(text))
