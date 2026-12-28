"""analyze_pos.py PROBE_OUT (haiku, 28 December 2026): reads the per-position lexer probe (make_pos_probe.py) for the six changed
samples and says, for each position whose answers differ between main's bytes and graph1's bytes, where it is: the nearest
changed byte, the line, and the characters. Nothing is written.

A position's answers come from the kernel's scanners at that position: the classes of its byte and the slices of 0 to 3
bytes and of the rest of the file. So a position can change because a byte near it, or a token it scans, has changed.
"""
import subprocess
import sys

GIT = "C:/Nyasha_Planet/LMX"
REF = "refs/opus/graph1"
NAMES = [
    "blank_08b_blank_inside_raw_comment",
    "parts_constructs",
    "parts_unterminated_fence",
    "quotes_raw_n3",
    "quotes_raw_n4",
    "quotes_raw_n80",
]


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, cwd=GIT)
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)}: {result.stderr.decode(errors='replace')}")
    return result.stdout


def line_of(data, index):
    return data.count(b"\n", 0, index) + 1


def main():
    groups = {}
    with open(sys.argv[1], encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            raw = raw.rstrip("\r\n")
            if not raw.strip():
                continue
            path, value = raw.rsplit(" ", 1)
            groups.setdefault(path, []).append(int(value) & 0xFFFFFFFF)
    total_diff = 0
    for name in NAMES:
        old_path = f"tests/probe-old/{name}.lmx"
        new_path = f"tests/parser/current/{name}.lmx"
        old_bytes = git("show", f"HEAD:tests/parser/current/{name}.lmx")
        new_bytes = git("show", f"{REF}:{new_path}")
        old_vals = groups.get(old_path, [])
        new_vals = groups.get(new_path, [])
        print(f"== {name}: bytes old {len(old_bytes)} new {len(new_bytes)}; positions printed old {len(old_vals)} new {len(new_vals)}")
        if len(old_vals) != len(old_bytes) or len(new_vals) != len(new_bytes) or len(old_bytes) != len(new_bytes):
            print("   the counts do not agree with the bytes: no comparison")
            continue
        changed = [i for i in range(len(new_bytes)) if old_bytes[i] != new_bytes[i]]
        differs = [i for i in range(len(new_bytes)) if old_vals[i] != new_vals[i]]
        total_diff += len(differs)
        print(f"   changed bytes: {len(changed)} (lines {sorted({line_of(new_bytes, i) for i in changed})[:12]})")
        print(f"   positions whose answers differ: {len(differs)}")
        if not changed:
            continue
        distances = []
        for i in differs:
            nearest = min(changed, key=lambda c: abs(c - i))
            distances.append(i - nearest)
        if distances:
            lo, hi = min(distances), max(distances)
            print(f"   offset from the nearest changed byte: from {lo} to {hi}")
        shown = 0
        for i in differs:
            if shown >= 14:
                print("   ...")
                break
            nearest = min(changed, key=lambda c: abs(c - i))
            context = new_bytes[max(0, i - 6): i + 7].decode("utf-8", "replace").replace("\n", "\\n")
            print(f"     pos {i} line {line_of(new_bytes, i)}: byte {chr(old_bytes[i])!r}->{chr(new_bytes[i])!r}, "
                  f"nearest change at {nearest} (offset {i - nearest}), context {context!r}")
            shown += 1
    print(f"total positions with changed answers over the six: {total_diff}")


if __name__ == "__main__":
    main()
