#!/usr/bin/env python3
"""direct_after.py (helper, 22 December 2026): for a list of callers, the searches that a caller makes DIRECTLY (its own name lookup:
the chain's frame 3 is the caller and frame 2 is Names' slot lookup) and the searches that go through the field query of the
printer (frame 4 is Printer's field and frame 3 the cell-asked fill). usage: direct_after.py BINARY PROBE_TXT CALLER_PREFIX...
Frames are named with addr2line (-f, -C) at the return address minus one byte."""
import subprocess
import sys


def main():
    binary, probe = sys.argv[1], sys.argv[2]
    callers = sys.argv[3:]
    chains = []
    for line in open(probe, encoding="utf-8"):
        if line.startswith("site "):
            parts = line.split()
            chains.append((int(parts[1]), [int(x, 16) for x in parts[2:]]))
    addrs = sorted(set(a for _, frames in chains for a in frames if a != 0))
    query = "\n".join("0x%x" % (a - 1) for a in addrs) + "\n"
    out = subprocess.run(["addr2line", "-f", "-C", "-e", binary], input=query, capture_output=True, text=True, check=True).stdout.splitlines()
    fn_of = {a: (out[2 * i] if 2 * i < len(out) else "?") for i, a in enumerate(addrs)}
    print("caller                                              direct-lookups   via-field-query")
    for prefix in callers:
        direct = 0
        via_field = 0
        for count, frames in chains:
            names = [fn_of.get(a, "?") if a else "-" for a in frames]
            if len(names) > 3 and names[2].startswith("l_Names_arena_slot_lookup") and names[3].startswith(prefix):
                direct += count
            if len(names) > 5 and names[4].startswith("l_Printer_arena_place_field") and names[5].startswith(prefix):
                via_field += count
        print("%-50s %14d %16d" % (prefix, direct, via_field))


if __name__ == "__main__":
    main()
