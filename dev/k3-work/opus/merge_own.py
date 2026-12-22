"""merge_own.py OUT BASE OURS THEIRS [BASE THEIRS ...] : the reader's own reference merged by record.
Each argument is REV:PATH of git, or a file. OURS is taken whole; of every pair (BASE, THEIRS) the records that THEIRS adds or changes
against BASE are laid over it, a new one after the record that stands before it in THEIRS,
and the ones it took out go. A record both changed is an error."""
import os, re, subprocess, sys
HEAD = re.compile(rb"== (\S+) (\d+) (\d+) \d+\n")
def read(name):
    data = open(name, "rb").read() if os.path.isfile(name) else subprocess.run(["git", "show", name], capture_output=True, check=True).stdout
    out, at, lead = [], 0, None
    while True:
        m = HEAD.search(data, at)
        if not m: break
        if lead is None: lead = data[:m.start()]
        end = m.end() + int(m[2]) + int(m[3])
        nxt = HEAD.search(data, end); stop = nxt.start() if nxt else len(data)
        out.append((m[1].decode(), data[m.start():stop])); at = stop
    assert len({n for n, _ in out}) == len(out), "a name twice in " + name
    return lead, out
out, base0, ours = sys.argv[1:4]
lead, records = read(ours); start = dict(records)
rest = [base0] + sys.argv[4:]
for base, theirs in zip(rest[::2], rest[1::2]):
    was = dict(read(base)[1]); before = None; keeps = {n for n, _ in read(theirs)[1]}
    for name in [n for n in was if n not in keeps]:  # a record that THEIRS took out goes, if nobody changed it since
        if dict(records).get(name) == was[name]: records = [(n, t) for n, t in records if n != name]; print("gone", name)
    for name, text in read(theirs)[1]:
        if was.get(name) != text:
            now = dict(records)
            if name in now:
                if now[name] != text:
                    assert now[name] == was.get(name) or name in os.environ.get("TAKE", "").split(), "both changed " + name
                    records = [(n, text if n == name else t) for n, t in records]; print("changed", name)
            else:
                i = next((k for k, (n, _) in enumerate(records) if n == before), len(records) - 1)
                records.insert(i + 1, (name, text)); print("new", name)
        before = name
open(out, "wb").write(lead + b"".join(t for _, t in records)); print(len(start), "->", len(records))
