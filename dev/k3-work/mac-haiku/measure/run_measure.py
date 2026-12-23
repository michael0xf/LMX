#!/usr/bin/env python3
# dev/k3-work/mac-haiku/measure/run_measure.py (mac-haiku, 23 December 2026, for mac's measure of the table of native entries, asked
# through fable_pc): for each generated C file given, (1) preprocesses it with this Mac's TinyCC and the build's flags, so that only the
# branch this Mac compiles remains; (2) counts the functions printed as their own C function (the l_ definitions that remain) and their
# distinct C signatures (return type and parameter types, names dropped); (3) writes the scratch without.c (the file, unchanged) and with.c
# (the file with the table of {method, thunk} rows and one thunk per distinct signature appended, each thunk one real call), both under
# build/mac-haiku/measure/<tag>/; (4) compiles both with TinyCC and the build's flags and takes their sizes. One line of numbers per file
# goes to the results TSV. Changes no kernel file; the C files given are only read (copy them first if they may move).
#   python3 -B dev/k3-work/mac-haiku/measure/run_measure.py <results TSV> <tag>=<the C file> [<tag>=<the C file> ...]
import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path.cwd()
HERE = ROOT / "dev/k3-work/mac-haiku/measure"
TCC = pathlib.Path(os.environ.get("TCC", str(pathlib.Path.home() / ".local/opt/lmx-tcc-mac/bin/tcc")))
SHIM = ROOT / "dev/k3-work/mac/mac_shim.h"
FLAGS = ["-pthread", "-D_GNU_SOURCE", "-include", str(SHIM)]


def run(cmd, what):
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"{what} failed ({done.returncode}): {(done.stderr or done.stdout)[-600:]}")
    return done


def measure(tag, c_file):
    work = ROOT / "build/mac-haiku/measure" / tag
    work.mkdir(parents=True, exist_ok=True)
    pre = work / "pre.i"
    run([str(TCC), *FLAGS, "-E", str(c_file), "-o", str(pre)], f"{tag}: preprocess")
    active_json = work / "active.json"
    run(["python3", "-B", str(HERE / "count_natives.py"), str(pre), str(active_json)], f"{tag}: count")
    textual_json = work / "textual.json"
    run(["python3", "-B", str(HERE / "count_natives.py"), str(c_file), str(textual_json)], f"{tag}: count as written")
    data_active = json.loads(active_json.read_text(encoding="utf-8"))
    data_text = json.loads(textual_json.read_text(encoding="utf-8"))
    run(["python3", "-B", str(HERE / "make_scratch.py"), str(c_file), str(active_json), str(work / "scratch")], f"{tag}: scratch")
    without_c = work / "scratch/without.c"
    with_c = work / "scratch/with.c"
    without_bin = work / "without.bin"
    with_bin = work / "with.bin"
    run([str(TCC), *FLAGS, "-o", str(without_bin), str(without_c)], f"{tag}: TinyCC without")
    run([str(TCC), *FLAGS, "-o", str(with_bin), str(with_c)], f"{tag}: TinyCC with")
    size_without = os.path.getsize(without_bin)
    size_with = os.path.getsize(with_bin)
    return {
        "tag": tag,
        "source": str(c_file),
        "source_bytes": os.path.getsize(c_file),
        "l_text": data_text["definitions"],
        "l_active": data_active["definitions"],
        "sig_text": data_text["distinct_signatures"],
        "sig_active": data_active["distinct_signatures"],
        "rows": len(data_active["rows"]),
        "thunks": len(data_active["signatures"]),
        "bin_without": size_without,
        "bin_with": size_with,
        "delta": size_with - size_without,
    }


def main(results, pairs):
    out = []
    for pair in pairs:
        tag, path = pair.split("=", 1)
        out.append(measure(tag, pathlib.Path(path)))
    cols = ["tag", "source_bytes", "l_text", "l_active", "sig_text", "sig_active", "rows", "thunks", "bin_without", "bin_with", "delta"]
    lines = ["\t".join(cols)] + ["\t".join(str(r[c]) for c in cols) for r in out]
    pathlib.Path(results).write_text("\n".join(lines) + "\n", encoding="utf-8")
    for r in out:
        print(json.dumps(r))
    print(f"results: {results}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2:])
