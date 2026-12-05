"""List the wide-set rows whose interpreter MARKER changed between two runs (ok <-> ans N <-> ?).

    python -I -B marker_shift.py OLD_ROWS NEW_ROWS

coder, 4 December 2026. A lead's reading tool for the review of a corpus migration: a row red on both builds may
hide a change of behaviour behind a changed print (a refusal on the old build, a success on the new one). The marker
is the `interp:PHASE` field of the verdict file. Prints per row whose marker differs: name, old marker, new marker.
"""
import sys
from pathlib import Path


def marker(root):
    out = {}
    for verdict in Path(root).glob("graph-part*/graph-rows/*.verdict"):
        name = verdict.name[:-len(".verdict")]
        text = verdict.read_text(encoding="utf-8", errors="replace")
        parts = [p.strip() for p in text.split("|")]
        fields = parts[2].split() if len(parts) > 2 else []
        phase = next((f.split(":", 1)[1] for f in fields if f.startswith("interp:")), "")
        out[name] = (phase, parts[0], parts[1] if len(parts) > 1 else "")
    return out


def main():
    rest = sys.argv[1:]
    if len(rest) != 2:
        raise SystemExit(__doc__)
    old, new = marker(rest[0]), marker(rest[1])
    shifted = sorted(n for n in old.keys() & new.keys() if old[n][0] != new[n][0])
    print(f"rows {len(old)} / {len(new)}; marker shifted: {len(shifted)}")
    for name in shifted:
        o, n = old[name], new[name]
        way = "to success" if n[0] == "ok" else ("from success" if o[0] == "ok" else "answer to answer")
        print(f"  {way:16} {name:34} {o[0] or '-'} -> {n[0] or '-'}   old [{o[1]}; {o[2]}]  new [{n[1]}; {n[2]}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
