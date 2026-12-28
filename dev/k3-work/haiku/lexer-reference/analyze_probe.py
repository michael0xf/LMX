"""analyze_probe.py PROBE_OUT (haiku, 28 December 2026): reads the output of the lexer probe (make_probe.py) and checks it.

The probe prints two lines per file of its list: the path and the FNV-1a of the bytes, then the path and the answers hash.
Checks, nothing is written here:
  1. the probe's source hash equals the FNV-1a of the bytes in graph1 (the same function as the reference, computed here);
  2. for the 1148 files whose bytes did not change, the answers hash equals the reference's (the kernel reproduces the list);
  3. for the six copies of the main bytes (tests/probe-old), the source hash and the answers hash equal the reference's old
     entries (the kernel reproduces the list on the bytes the list was written for);
  4. the six changed files (graph1 bytes): the new source hash and the new answers hash, with the old one beside them.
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


def fnv(data):
    h = 2166136261
    for x in data:
        h = ((h ^ x) * 16777619) & 0xFFFFFFFF
    return h


def main():
    probe_out = sys.argv[1]
    ref_rows = {}
    order = []
    for line in git("show", f"{REF}:lmx-dev/kernel-3/tests/lexer-reference.txt").decode("utf-8").splitlines():
        if line.strip():
            src, ans, path = line.split(" ", 2)
            ref_rows[path] = (int(src, 16), int(ans, 16))
            order.append(path)
    # probe values, in its two-line order
    values = []
    with open(probe_out, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\r\n")
            if not line.strip():
                continue
            path, value = line.rsplit(" ", 1)
            values.append((path, int(value) & 0xFFFFFFFF))
    if len(values) % 2:
        raise SystemExit(f"odd number of probe lines: {len(values)}")
    got = {}
    paths_in_order = []
    for k in range(0, len(values), 2):
        (p1, src), (p2, ans) = values[k], values[k + 1]
        if p1 != p2:
            raise SystemExit(f"pair mismatch at {k}: {p1} / {p2}")
        if p1 in got:
            raise SystemExit(f"duplicate path {p1}")
        got[p1] = (src, ans)
        paths_in_order.append(p1)
    print("files in the probe output:", len(got), "| reference rows:", len(ref_rows))
    missing = [p for p in order if p not in got]
    print("reference rows the probe did not print:", len(missing))

    # 1. the probe's source hash is the FNV-1a of graph1's bytes
    fnv_bad = []
    for p in order:
        blob = git("show", f"{REF}:{p}")
        if fnv(blob) != got[p][0]:
            fnv_bad.append(p)
    print("1. probe source hash differs from FNV-1a of graph1 bytes:", len(fnv_bad), fnv_bad[:6])

    # 2. unchanged files: answers as the reference
    changed = []
    src_changed = []
    ans_mismatch = []
    for p in order:
        ref_src, ref_ans = ref_rows[p]
        if got[p][0] != ref_src:
            src_changed.append(p)
            continue
        if got[p][1] != ref_ans:
            ans_mismatch.append(p)
    print("2. files with unchanged source, answers differing from the reference:", len(ans_mismatch))
    for p in ans_mismatch[:12]:
        print("     ", p, "probe", f"{got[p][1]:08x}", "reference", f"{ref_rows[p][1]:08x}")
    print("   files whose source hash differs from the reference (the changed ones):", len(src_changed))
    for p in src_changed:
        print("     ", p)

    # 3. the old copies: the bytes the reference was written for
    print("3. old copies (main bytes) against the reference rows of the same names:")
    for n in NAMES:
        p = f"tests/parser/current/{n}.lmx"
        q = f"tests/probe-old/{n}.lmx"
        rs, ra = ref_rows[p]
        gs, ga = got[q]
        print(f"     {n}: source {'ok' if gs == rs else 'DIFF'} ({gs:08x} vs {rs:08x}); answers {'ok' if ga == ra else 'DIFF'} ({ga:08x} vs {ra:08x})")

    # 4. the changed files: new values and old values side by side
    print("4. changed files, graph1 bytes (new) against the reference (old):")
    for n in NAMES:
        p = f"tests/parser/current/{n}.lmx"
        rs, ra = ref_rows[p]
        gs, ga = got[p]
        print(f"     {n}: source {rs:08x} -> {gs:08x}; answers {ra:08x} -> {ga:08x} ({'changed' if ga != ra else 'same'})")


if __name__ == "__main__":
    main()
