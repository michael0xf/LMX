# Working tool of coder for the slice P0/MIX A2: the three changed modules of the candidate translated by the
# accepted frontend ALONE, in the mode the build uses for them (a machine module: --library --machine NAME...), in a
# scratch stage whose P0 header the candidate's tool has already written. The chain reaches these translations
# after minutes; this answers in seconds. A translation writes the module's L1 in place in the scratch stage, as
# the build does; nothing of the tree or of an accepted stage is touched.
#   python -I a2_quick.py REPO FE_DIR STAGE
import io
import os
import re
import subprocess
import sys

HEAD = re.compile(r"^(?:fn|sub): ([A-Za-z0-9_]+) ")


def names_of_module(path):
    names = []
    with io.open(path, encoding="utf-8") as handle:
        for line in handle:
            hit = HEAD.match(line)
            if hit:
                names.append(hit.group(1))
    return names


def names_of_build(path, table):
    names = {}
    with io.open(path, encoding="utf-8") as handle:
        for line in handle:
            hit = re.match(r'\s*' + re.escape(table) + r'\[(\d+)\] := "([A-Za-z0-9_]+)"', line)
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
    return done.returncode, errors


def main():
    repo, fe_dir, stage = sys.argv[1:4]
    # An optional fourth argument names another selfbuild directory (a dry copy) instead of the tree.
    tree = sys.argv[4] if len(sys.argv) > 4 else repo + "/selfbuild"
    build = tree + "/tools/build.lm2"
    for name in ("p0_own", "p0_parser", "l2_graph_tool"):
        with io.open(tree + "/src/l2src/" + name + ".lm2", "rb") as handle:
            data = handle.read()
        with io.open(stage + "/src/l2src/" + name + ".lm2", "wb") as handle:
            handle.write(data)
    plan = [
        ("p0_own", names_of_module(tree + "/src/l2src/p0_own.lm2"), True),
        ("p0_parser", names_of_build(build, "parser_names"), False),
        ("l2_graph_tool", ["lm_graph_main", "lm_graph_emit_program", "lm_graph_run_file"], True),
    ]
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
