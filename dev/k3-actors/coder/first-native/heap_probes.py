"""A probe, not a gate: WHERE the heap of generation 2 is corrupted. The program died at its start in malloc («corrupted top size»)
and no debugger stands in the VM; so a copy of its C gets a probe — `lm_probe(n);` calls `malloc(16)` once, after saying n — at
the places named, and the smallest n at which the program still dies is after the write that corrupts the heap.

Usage: python heap_probes.py <the product.c> <the copy to write> <n>=<text of the line after which the probe goes>[,before] ...
The line is matched as a whole line of the C (leading and trailing blanks apart); with `before` the probe goes before it.
"""
from __future__ import annotations

from pathlib import Path
import sys

PROBE = """
static void lm_probe(int n)
{
    void * probe = malloc(16);
    if (probe == 0) {
        fputs("probe: no memory\\n", stderr);
        exit(71);
    }
    (void) probe;
}
"""


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    source, out = Path(sys.argv[1]), Path(sys.argv[2])
    lines = source.read_text(encoding="utf-8").split("\n")
    places = []
    for item in sys.argv[3:]:
        where, text = item.split("=", 1)
        said = None
        if "|" in text:
            text, said = text.split("|", 1)
        before = text.endswith(",before")
        if before:
            text = text[:-len(",before")]
        places.append((int(where), text.strip(), before, said))
    done = 0
    for number, text, before, said in sorted(places, reverse=True):
        found = [at for at, line in enumerate(lines) if line.strip() == text and not line.startswith("static void lm_probe")]
        if len(found) != 1:
            print("the line is in the C %d times, not once: %s" % (len(found), text[:120]))
            continue
        at = found[0]
        indent = lines[at][:len(lines[at]) - len(lines[at].lstrip())]
        # with `|<text>` after the anchor, that text is inserted (a statement of C: a trace of the values); else the probe
        lines.insert(at if before else at + 1, indent + (said if said is not None else "lm_probe(%d);" % number))
        done += 1
    main_at = next(at for at, line in enumerate(lines) if line.startswith("int main("))
    lines[main_at:main_at] = PROBE.split("\n")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("%d probes put; written to %s" % (done, out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
