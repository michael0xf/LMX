# Working tool of coder for the slice P0/MIX A3: the two changed modules of the candidate (p0_scan, p0_parser) translated
# by the accepted frontend ALONE, in the mode the build uses for them (a machine module: --library --machine NAME...),
# in the scratch stage of A2 (its P0 header is that of the base coder-p0a205: A3 changes no record of the header). The
# chain reaches these translations after minutes; this answers in seconds. Nothing of the tree or of an accepted stage
# is touched.   python -I a3_quick.py REPO FE_DIR STAGE
import io
import os
import re
import subprocess
import sys


def names_of_build(path, table):
    names = {}
    with io.open(path, encoding="utf-8") as handle:
        for line in handle:
            hit = re.match(r"\s*" + re.escape(table) + r"\[(\d+)\] := \"([A-Za-z0-9_]+)\"", line)
            if hit:
                names[int(hit.group(1))] = hit.group(2)
    return [names[key] for key in sorted(names)]


def translate(fe_dir, stage, module, names, header):
    words = [fe_dir + "/l2trans.exe"] + io.open(fe_dir + "/launch.txt", encoding="utf-8").read().split()
    words += ["--library"]
    for name in names:
        words += ["--machine", name]
    if header:
        words += ["--header", "l2src/" + module + ".h.lm1"]
    words += ["l2src/" + module + ".lm2", "l2src/convert.lm2", "l2src/primitive.lm2", "l2src/" + module + ".lm1"]
    done = subprocess.run(words, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=stage + "/src")
    text = (done.stdout + done.stderr).replace(b"\r\n", b"\n").decode("utf-8", "replace")
    errors = [line for line in text.split("\n") if "error" in line or "detail" in line]
    if done.returncode != 0 and os.environ.get("QUICK_TAIL"):
        errors += ["TAIL " + line for line in text.split("\n")[-int(os.environ["QUICK_TAIL"]):] if line.strip()]
    return done.returncode, errors


def main():
    repo, fe_dir, stage = sys.argv[1:4]
    # An optional fourth argument names another selfbuild directory (a dry copy) instead of the tree.
    tree = sys.argv[4] if len(sys.argv) > 4 else repo + "/selfbuild"
    for name in ("p0_scan", "p0_parser"):
        with io.open(tree + "/src/l2src/" + name + ".lm2", "rb") as handle:
            data = handle.read()
        with io.open(stage + "/src/l2src/" + name + ".lm2", "wb") as handle:
            handle.write(data)
    plan = [
        ("p0_scan", names_of_build(tree + "/tools/build.lm2", "scan_names"), True),
        # The header of the parser module is written as the build writes it: the tool module knows the P0 by it.
        ("p0_parser", names_of_build(tree + "/tools/build.lm2", "parser_names"), True),
    ]
    # A fifth argument `tool` adds the module of the Graph tool (a dry copy that changes it).
    if len(sys.argv) > 5 and sys.argv[5] == "tool":
        with io.open(tree + "/src/l2src/l2_graph_tool.lm2", "rb") as handle:
            data = handle.read()
        with io.open(stage + "/src/l2src/l2_graph_tool.lm2", "wb") as handle:
            handle.write(data)
        plan.append(("l2_graph_tool", ["lm_graph_main", "lm_graph_emit_program", "lm_graph_run_file"], True))
    bad = 0
    for module, names, header in plan:
        code, errors = translate(fe_dir, stage, module, names, header)
        print("%s: %d names | exit %d" % (module, len(names), code))
        for line in errors[:12]:
            print("   " + line.replace(stage.replace("/", chr(92)) + "/src/", "")[:260])
        if code != 0:
            bad += 1
            break
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
