# Working tool of coder: compact the memory index (one line per entry): the full text of the long lines given is
# appended to its topic file under a heading, then the index line is replaced by the short text given.
#   python -I memory_compact_20261128.py MEMORY_DIR
import io
import os
import sys

root = sys.argv[1]
index = os.path.join(root, "MEMORY.md")
HEADING = "## Details moved from the index on 2026-11-28"
# the number of the line in the index (1-based, by the listing of 15:12), the topic file, the short line
SHORT = {
    1: ("p0mix-priority-slice-20261128.md",
        "- [P0/MIX PRIORITY SLICE (since 14:00 SP 28 Nov, the author via Sol): the next CODE slice after П1.1; design AGREED "
        "(A1 state record + step -> A2 append-only sequential input with `need more` -> A3 `py.*` by the boundaries of `c.*` -> A4); "
        "A1 draft in `build2/coder-grammar-20261127/p0mix-a1/draft/`; the П1.2 design is saved and waits](p0mix-priority-slice-20261128.md) "
        "- the recovery order of П1.1 and the facts inside"),
    4: ("names-slice-20261128.md",
        "- [NAMES: П1.1 candidate `coder-p108` accepted by Sol 13:50 SP 28 Nov on the receipt, code UNCOMMITTED (stage `stage-p1-08`, "
        "Graph d95ca7d6, receipt `build2/coder-grammar-20261127/p1-08/RECEIPT.md`); wide checks 13:54-15:06: full list 237/48 same rows, "
        "self-tests 17/0, graph set 541 equal and 124 rows to run again; publish only at 665 equal](names-slice-20261128.md) "
        "- what was rejected, Sol's decisions and the lessons inside"),
    5: ("hosted-assign-slice-20261128.md",
        "- [`:=` LOCATED REFUSAL PUBLISHED bbad344aa (10:30 SP 28 Nov); NEW BASE coder-assign02 (tool 99e77e46, FE 92fc063f, "
        "Graph 8561bf68; stage-assign-02b; closure hosted-assign-assign02); wide checks 237/48, 17/0, 665/665, G1 = G2]"
        "(hosted-assign-slice-20261128.md)"),
    7: ("assign-token-slice-20261128.md",
        "- [ASSIGN-1 PUBLISHED 1ae7083cf (06:31 SP 28 Nov), closed by 29729b4a3: `:=` at the start of a field is an atom of the "
        "common P0 (base coder-assign01); suite 593/0; the open norm gaps inside](assign-token-slice-20261128.md)"),
    9: ("designs-shared-with-coder-20261127.md",
        "- [ORDER IN FORCE until 02:00 SP 2026-11-29: Sol's SOL-CODER-V3-RESUME-20261129; wrap-up 01:21, stop 01:54 SP 29 Nov; "
        "crons `c646d7cb`, `14656744`, `71014061`; the rules inside](designs-shared-with-coder-20261127.md)"),
    11: ("g1-boundary-observation-20261127.md",
         "- [G1 slice 1 2026-11-27 PUBLISHED b77fa97cd; base-P0 dotted head -> fixed in the GENERATOR, not P0]"
         "(g1-boundary-observation-20261127.md) - receipts and the next slices inside"),
    12: ("generator-member-address-20261127.md",
         "- [Generator slice 2026-11-27 PUBLISHED 413830f34 (+ 8769bf151): record members through the address; head via one typed "
         "pointer; set coder-gen05](generator-member-address-20261127.md)"),
    13: ("cursor-return-slice-1a-20261127.md",
         "- [Slices 1a + 1b + 1c 2026-11-27/28 PUBLISHED e6ad4faf5, 417aee7aa, 5126a1ed1: call body and round group on one line read "
         "by return (P0), one count of a bounded body; NEW BASE coder-g1c01](cursor-return-slice-1a-20261127.md) - the lessons inside"),
}


def main():
    text = io.open(index, encoding="utf-8", newline="").read()
    lines = text.split("\n")
    for number, (topic, short) in sorted(SHORT.items()):
        full = lines[number - 1]
        if "](" + topic + ")" not in full:
            raise SystemExit("line %d does not point to %s: %s" % (number, topic, full[:80]))
        path = os.path.join(root, topic)
        body = io.open(path, encoding="utf-8", newline="").read()
        if HEADING not in body:
            eol = "\r\n" if "\r\n" in body else "\n"
            body = body.rstrip("\r\n") + eol + eol + HEADING + eol + eol + full.strip() + eol
            io.open(path, "w", encoding="utf-8", newline="").write(body)
        lines[number - 1] = short
    io.open(index, "w", encoding="utf-8", newline="").write("\n".join(lines))
    size = len("\n".join(lines).encode("utf-8"))
    print("index: %d bytes, %d lines" % (size, len([l for l in lines if l.strip()])))
    for number in sorted(SHORT):
        print("  line %2d: %4d -> %4d bytes, details in %s" % (number, len(full.encode("utf-8")), len(lines[number - 1].encode("utf-8")), SHORT[number][0]))


if __name__ == "__main__":
    main()
