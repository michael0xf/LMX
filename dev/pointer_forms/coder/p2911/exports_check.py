"""Read the export lists of the machine modules in every copy of tools/build.lm2.

    python -I -B exports_check.py COPY ... RULES

coder, 5 December 2026. A lead's reading tool for the acceptance of a change that adds or frees functions:
a function of a machine module that another module calls as `c.name` must be in the module's list of names
(the build writes the prototypes of the listed names into the generated header). A list is an array variable:
declared by `char@@: VAR c.calloc(N ...)`, filled by `VAR[i] := "name"`, closed by the call
`bld_machine_module(..., "MODULE", VAR, COUNT, ...)`. The list of a call is the nearest declaration of its
variable before the call and the items between that declaration and the call (the declarations of many
arrays stand together, the items of each follow later). For every copy the tool prints, per module, the declared
count, the calloc size, the holes (an index never given) and the faults against RULES (a file of `MODULE name`
lines that must be listed and `-MODULE name` lines that must be gone). Only the modules of RULES are printed.
"""
import re
import sys
from pathlib import Path

CALLOC = re.compile(r'char@@: (\w+) c\.calloc\((\d+)U')
ITEM = re.compile(r'(\w+)\[(\d+)\] := "([^"]+)"')
CALL = re.compile(r'bld_machine_module\(.*?"([A-Za-z0-9_]+)", (\w+), (\d+),')


def lists(text):
    callocs = {}
    items = {}
    found = {}
    for number, line in enumerate(text.splitlines(), 1):
        calloc = CALLOC.search(line)
        if calloc:
            callocs.setdefault(calloc.group(1), []).append((number, int(calloc.group(2))))
            continue
        item = ITEM.search(line)
        if item:
            items.setdefault(item.group(1), []).append((number, int(item.group(2)), item.group(3)))
            continue
        call = CALL.search(line)
        if call:
            var = call.group(2)
            declared = [c for c in callocs.get(var, []) if c[0] < number]
            begin, size = declared[-1] if declared else (number, None)
            mine = {index: name for at, index, name in items.get(var, []) if begin < at < number}
            found[call.group(1)] = (int(call.group(3)), mine, size, begin, number)
    return found


def main():
    rest = sys.argv[1:]
    if len(rest) < 2:
        raise SystemExit(__doc__)
    rules = [l.split() for l in Path(rest[-1]).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.lstrip().startswith("#")]
    modules = []
    for rule in rules:
        name = rule[0].lstrip("-")
        if name not in modules:
            modules.append(name)
    bad = 0
    for copy in rest[:-1]:
        found = lists(Path(copy).read_text(encoding="utf-8", errors="replace"))
        print("==", copy)
        for module in modules:
            if module not in found:
                print("   %-26s (no list in this copy)" % module)
                continue
            count, names, calloc, begin, end = found[module]
            holes = [i for i in range(count) if i not in names]
            print("   %-26s declared %d, calloc %s, lines %s-%d, holes %d%s" % (
                module, count, calloc, begin, end, len(holes), (" " + str(holes[:6])) if holes else ""))
            if holes or (calloc is not None and (count > calloc or (names and max(names) >= calloc))):
                print("      FAULT: holes, or a count or an index beyond the calloc size")
                bad += 1
            values = set(names.values())
            twice = sorted(n for n in values if sum(1 for v in names.values() if v == n) > 1)
            if twice:
                print("      FAULT: a name is listed twice: %s" % twice)
                bad += 1
            for rule in rules:
                if len(rule) != 2 or rule[0].lstrip("-") != module:
                    continue
                there = rule[1] in values
                if rule[0].startswith("-") and there:
                    print("      STILL LISTED: %s" % rule[1])
                    bad += 1
                if not rule[0].startswith("-") and not there:
                    print("      MISSING: %s" % rule[1])
                    bad += 1
    print("RESULT:", "faults %d" % bad if bad else "every copy carries the required names")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
