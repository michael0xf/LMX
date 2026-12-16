"""Print what the binding (or typing, or expression) really wrote for ONE case of its reference, with the binary of the test and no new code.

    python dump_case.py TREE_ROOT NAME CASE OUT_ROOT

NAME is binding, typing or expression; TREE_ROOT holds `lmx-dev/kernel-3/tests/NAME-reference.txt`; CASE is the name after `== ` in it. The script writes OUT_ROOT/lmx-dev/kernel-3/tests/
NAME-reference.txt with that one case only and its expected text emptied (its byte count 0), so the test compares the written text with nothing and the case fails. Run the native of the entry
(the same binary as the gate, translated from the tree under test) with the environment variable LMX_KERNEL_TEST_ROOT=OUT_ROOT and no other:

  - binding: the test prints, for a case that does not match, the lines that Binding wrote (the noun, the text, `-> kind place path` or the line of the refusal), then `failed case:` and the
    name, then `failed cases: 1`, exit 3. Those lines are the observed rows.
  - expression and typing: the same; both tests use one matcher (ExpressionCheck source_count_expected_bytes_typed matches) that prints the text it wrote for a case that does not match, then
    `failed case:` and the name, `failed cases: 1`, exit 3. The text is the tree (expression) or the tree with its TYPEs (typing).

The header of a binding record is `== name source_bytes expected_bytes target_bytes` and of the others `== name source_bytes expected_bytes`; the bytes follow in that order. Nothing in the tree under test
is changed: only OUT_ROOT is written.
"""
import pathlib, re, sys

def main():
    root, name, case, out = (pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], pathlib.Path(sys.argv[4]))
    if name not in ("binding", "typing", "expression"):
        raise SystemExit("NAME must be binding, typing or expression")
    source = root / "lmx-dev/kernel-3/tests" / (name + "-reference.txt")
    data = source.read_bytes()
    at = 0
    while at < len(data):
        eol = data.index(b"\n", at)
        header = data[at:eol].decode("utf-8")
        m = re.match(r"^== (\S+) (\d+) (\d+)(?: (\d+))?$", header)
        if not m:
            raise SystemExit("bad header at byte %d: %r" % (at, header))
        sizes = [int(x) for x in m.groups()[1:] if x is not None]
        body = eol + 1
        end = body + sum(sizes)
        if m.group(1) == case:
            src = data[body:body + sizes[0]]
            target = data[body + sizes[0] + sizes[1]:end]
            fields = [m.group(1), str(sizes[0]), "0"] + ([str(sizes[2])] if len(sizes) == 3 else [])
            record = ("== " + " ".join(fields) + "\n").encode("utf-8") + src + target
            dest = out / "lmx-dev/kernel-3/tests" / (name + "-reference.txt")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(record)
            print("wrote %s: case %s, source %d bytes, expected cleared (was %d bytes)" % (dest, case, sizes[0], sizes[1]))
            return
        at = end
    raise SystemExit("no case %r in %s" % (case, source))

main()
