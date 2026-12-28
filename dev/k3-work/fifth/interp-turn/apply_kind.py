# apply_kind.py KERNELFOLDER (over 230): what a cell is (Printer\arena_place\field) asked once for a statement and once for an expression, and again only where
# the cell at hand changes; the chain of checks asked it anew at every line (opus's choice of 28 December, the third mend of one turn of the interpreted loop)
import io, re, sys
p = sys.argv[1] + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
ask = "Printer\\arena_place\\field(arena slot)"
assert "cell_kind" not in s
def mend(header):
    global s
    head = "            %s:\n                arena :@KernelArena state\\arena\n                if: %s = Printer\\field\\depth || %s = Printer\\field\\frame\n" % (header, ask, ask)
    assert s.count(head) == 1, (header, s.count(head))
    a = s.index(head)
    end = re.compile(r"^(            [a-z_0-9]+:$|        ---$)", re.M).search(s, a + len(head))
    body = s[a:end.start()]
    assert body.count("slot := dotted\n") == 1
    new_head = "            %s:\n                arena :@KernelArena state\\arena\n                # what the cell at hand is, asked once; asked again only where slot is moved\n                cell_kind :int %s\n                if: cell_kind = Printer\\field\\depth || cell_kind = Printer\\field\\frame\n" % (header, ask)
    rest = body[len(head):]
    rest = rest.replace(ask, "cell_kind")
    rest = re.sub(r"^( +)(slot := dotted|slot := parts \+ lifted_count)$", lambda m: "%s%s\n%scell_kind := %s" % (m.group(1), m.group(2), m.group(1), ask), rest, flags=re.M)
    moved = [l for l in rest.split("\n") if re.match(r" +slot := ", l)]
    assert all(("slot := dotted" in l) or ("slot := parts + lifted_count" in l) for l in moved), moved
    s = s[:a] + new_head + rest + s[end.start():]
    print(header, "asked", body.count(ask), "times in the text before")
mend("statement")
mend("computed")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok what a cell is, asked once")
