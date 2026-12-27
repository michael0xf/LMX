# callgrind.out -> "name self_instructions calls", the hash suffix of a kernel name dropped. parse.py callgrind.out
import re, sys, collections
names = {}; own = collections.Counter(); calls = collections.Counter(); cur = None; called = None; skip = False
def name(spec):
    m = re.match(r"\((\d+)\)(?: (.*))?$", spec)
    if not m: return spec
    if m[2]: names[m[1]] = re.sub(r"_[0-9a-f]{16}$", "", m[2])
    return names.get(m[1], m[1])
for line in open(sys.argv[1]):
    if line.startswith("fn="): cur = name(line[3:].strip())
    elif line.startswith("cfn="): called = name(line[4:].strip())
    elif line.startswith("calls="): calls[called] += int(line[6:].split()[0]); skip = True
    elif line.startswith(("cfi=", "cob=", "fi=", "fl=", "fe=", "ob=")):
        name(line.split("=", 1)[1].strip()) if False else None
    elif line[:1].isdigit() or line[:1] in "+-*":
        if skip: skip = False; continue
        f = line.split()
        if len(f) >= 2: own[cur] += int(f[1])
for n in set(own) | set(calls): print(n, own[n], calls[n])
