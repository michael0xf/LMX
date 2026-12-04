"""sonnet, 4 Dec 2026 (OPUS-SONNET-WSL-BUILD-20261204-02): the Linux delivery of Astra (commit 3f4d3b265, selfbuild/) merged into the
s5 sources, by content, into dev/linux_bootstrap/sonnet/astra_port/ -- the tracked s5 sources are not touched.

    python -I -B astra_port_merge.py

What 3f4d3b265 changed in selfbuild/ and where the s5 line stands:
  * lmx_clock, lmx_manager_running, lmx_manager_running_lane, lmx_process_deadline (src/l2src) and tools/lmxtool_methods, replay,
    suite: the base stage s3-01 holds them byte for byte as they were before the commit, so Astra's versions replace them;
  * lmx_platform (src/l2src): new;
  * tools/build.lm2 and src/l2src/l2_frontend_lower.lm2: the s5 line forks them (dev/pointer_forms/sonnet/s5), so they are merged
    three ways (base: selfbuild before the commit, ours: the s5 fork, theirs: selfbuild after it).
build.lm2 has two conflicts, both between additions that sit side by side; they are resolved by keeping both.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / "astra_port"
BS = chr(92)
COMMIT = "3f4d3b265"
TAKE = ["src/l2src/lmx_clock.lm2", "src/l2src/lmx_manager_running.lm2", "src/l2src/lmx_manager_running_lane.lm2",
        "src/l2src/lmx_platform.lm2", "src/l2src/lmx_process_deadline.lm2", "tools/lmxtool_methods.lm2",
        "tools/replay.lm2", "tools/suite.lm2"]
MERGE = ["tools/build.lm2", "src/l2src/l2_frontend_lower.lm2"]
PORT_FIXES = [   # (file, text before, text after), found one by one by running the POSIX-target translation (WSL-BUILD.md)
    ("src/l2src/lmx_manager_running.lm2", "            lmx_manager_running_body(lane" + BS + "slot)" + chr(10),
     "            lmx_manager_running_body((cast: (@) lane" + BS + "slot))" + chr(10)),
    ("src/l2src/lmx_manager_running_lane.lm2", "            lmx_mgr_work_entry(box" + BS + "work)" + chr(10),
     "            lmx_mgr_work_entry((cast: (@) box" + BS + "work))" + chr(10)),
]


def show(rev, path):
    return subprocess.run(["git", "show", "%s:%s" % (rev, path)], cwd=ROOT, capture_output=True, check=True).stdout


def merge3(ours, base, theirs):
    with tempfile.TemporaryDirectory() as d:
        paths = []
        for name, data in (("ours", ours), ("base", base), ("theirs", theirs)):
            p = Path(d) / name
            p.write_bytes(data)
            paths.append(str(p))
        r = subprocess.run(["git", "merge-file", "-p", *paths], capture_output=True)
        return r.stdout, r.returncode


def resolve_build(text):
    lines = text.decode("utf-8").split("\n")
    out, i, n = [], 0, 0
    # The predef Astra put first in decl_driver_carrier's one fputs line, as the L2 string holds it.
    astra_predef = "predef: " + BS + '"l2src/lmx_platform.lm1' + BS + '"' + BS + "n"
    while i < len(lines):
        if not lines[i].startswith("<<<<<<<"):
            out.append(lines[i])
            i += 1
            continue
        mid = next(k for k in range(i, len(lines)) if lines[k].startswith("======="))
        end = next(k for k in range(mid, len(lines)) if lines[k].startswith(">>>>>>>"))
        ours, theirs = lines[i + 1:mid], lines[mid + 1:end]
        n += 1
        if n == 1:   # two blocks of names that were added side by side: both stay
            out += ours + theirs
        else:        # the s5 line of declarations with Astra's first predef in front
            assert len(ours) == 1 and len(theirs) == 1 and astra_predef in theirs[0] and astra_predef not in ours[0]
            head = 'if: c.fputs("'
            at = ours[0].index(head) + len(head)
            out.append(ours[0][:at] + astra_predef + ours[0][at:])
        i = end + 1
    assert n == 2, n
    return "\n".join(out).encode("utf-8")


def main():
    s5 = ROOT / "dev/pointer_forms/sonnet/s5"
    for rel in TAKE + MERGE:
        (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
    for rel in TAKE:
        (OUT / rel).write_bytes(show(COMMIT, "selfbuild/" + rel))
    for rel in MERGE:
        merged, rc = merge3((s5 / rel).read_bytes(), show(COMMIT + "^", "selfbuild/" + rel), show(COMMIT, "selfbuild/" + rel))
        if rc and rel == "tools/build.lm2":
            merged = resolve_build(merged)
        elif rc:
            sys.exit("conflicts in " + rel)
        (OUT / rel).write_bytes(merged)
    # The changes that are not Astra's and not a merge: the maintained frontends (a4e and s5 alike) refuse to pass the void pointer field
    # of her POSIX records (slot of LmxPosixLane, work of LmxManagerThread) to a callee without a cast ("assignment value has unknown
    # type"); the same files already cast such pointers the other way round.
    for rel, before, after in PORT_FIXES:
        path = OUT / rel
        text = path.read_text(encoding="utf-8")
        assert text.count(before) == 1, (rel, before)
        path.write_bytes(text.replace(before, after).encode("utf-8"))
    for rel in TAKE + MERGE:
        data = (OUT / rel).read_bytes()
        print("%8d %s%s" % (len(data), rel, "  CONFLICT MARKERS" if b"<<<<<<<" in data else ""))


main()
