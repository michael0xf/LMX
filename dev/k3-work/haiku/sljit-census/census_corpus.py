"""census_corpus.py PHASE (haiku, 24 December 2026; sonnet's census over the acceptance programs and the kernel).

Runs in WSL with python3. The census product (census_build.sh, the tree ff24922e5) reads one LMX text from LMX_CENSUS_PROGRAM and walks
the methods that the text's own root calls reach in the L1 graph. A text with no root calls reaches nothing, so the corpus is made in
three steps, per text:

1. the text: a case of the acceptance is its files as the preparer takes them (tools/lmx_dev/case_closure.py: the entry's file and the
   files of its folder it names; a library's modules for a library's test), concatenated; a program file is itself; a kernel module is
   itself.
2. the listing (LMX_CENSUS_LIST=1): the frames of its methods, `frame <group path> <name> <cells>`; a frame named as a TYPE is the
   formal declaration of its group (`int: a b`), any other frame of a group that holds a `return` is a body (a method).
3. the augmented text: the text plus one root call for each method, with zeros for its formals. The census then walks every method.

Phases: `names` lists the frame names of the corpus (to fix the TYPE set, CENSUS_TYPES); `run` makes the census of every text.
Texts run CENSUS_WORKERS at a time (default 4): each product run is a process of its own. Output under WORK: <name>/text.lm2,
list.out, aug.lm2, census.out; and names.tsv (names) or corpus.json (run), one record per text.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

TREE = "/tmp/k3-haiku-census-tree-ff24922e5"
PRODUCT = "/tmp/k3-haiku-census-a16/product/lmx"
WORK = "/tmp/k3-haiku-census-corpus"
TABLE = TREE + "/tools/lmx_dev/acceptance_cases.tsv"
KERNEL = TREE + "/lmx-dev/kernel-3/kernel"
TESTS = TREE + "/lmx-dev/kernel-3/tests"
CLOSURE = TREE + "/tools/lmx_dev/case_closure.py"
WORKERS = int(os.environ.get("CENSUS_WORKERS", "4"))

# the names that declare formals (`int: a b`): the primitive TYPE words of the language, and the pointer and Array forms (`@char: path`,
# `@: stream bytes`, `[]int: signed`), which are frames named by their TYPE. Any other frame of a group is a body (a method) of it.
PRIMITIVE_TYPES = {"int", "uint", "long", "ulong", "longlong", "ulonglong", "short", "ushort", "char", "uchar", "byte", "ubyte",
                   "double", "float", "real", "decimal", "bigint", "size_t", "bool"}
TYPES = PRIMITIVE_TYPES | set(os.environ.get("CENSUS_TYPES", "").split(",")) - {""}


def is_type(name):
    return name in TYPES or name.startswith("@") or name.startswith("[]")


def corpus_rows():
    rows = []
    for line in open(TABLE, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 3:
            continue
        case, filename = parts[0], parts[1]
        path = os.path.normpath(os.path.join(TESTS, filename))
        rows.append({"kind": "acceptance", "name": case, "path": path})
    for module in sorted(os.listdir(KERNEL)):
        if module.endswith(".lm2"):
            rows.append({"kind": "kernel", "name": "kernel_" + module[:-4], "path": os.path.join(KERNEL, module)})
    return rows


def closure_text(row):
    path = row["path"]
    if row["kind"] == "kernel":
        return open(path, encoding="utf-8", errors="replace").read()
    folder, name = os.path.split(path)
    library = None
    if "/libraries/" in folder and folder.endswith("/tests"):
        library = os.path.dirname(folder)
    argv = ["python3", "-I", "-B", CLOSURE, folder, name] + ([library] if library else [])
    needed = subprocess.run(argv, capture_output=True, text=True, timeout=120).stdout.split()
    if not needed:
        needed = [name]
    parts = []
    for item in needed:
        full = os.path.normpath(os.path.join(folder, item))
        if os.path.exists(full):
            parts.append(open(full, encoding="utf-8", errors="replace").read())
    return "\n".join(parts) + "\n"


def run_product(program, listing, cwd):
    # the working folder is the text's own: the texts run side by side, so no two processes share a folder
    env = dict(os.environ)
    env["LMX_CENSUS_PROGRAM"] = program
    if listing:
        env["LMX_CENSUS_LIST"] = "1"
    else:
        env.pop("LMX_CENSUS_LIST", None)
    done = subprocess.run([PRODUCT], env=env, capture_output=True, text=True, timeout=300, cwd=cwd)
    return done.returncode, done.stdout, done.stderr


def frames_from(listing_text):
    frames = []
    for line in listing_text.splitlines():
        match = re.match(r"^frame (.+) (\S+) (\d+)$", line)
        if match:
            frames.append((match.group(1), match.group(2), int(match.group(3))))
        match = re.match(r"^formal (.+) (\S+) (\d+)$", line)
        if match:
            # a declaration or record cell of a method group is one formal (a TYPE frame of cells is counted by its cells)
            frames.append((match.group(1), "\x00formal", 1))
    return frames


def augment(text, frames):
    """Root calls for the methods whose formals are all primitive (zeros as their actuals). A method with a pointer, an Array or a
    declared formal is not called: a zero is no value of that TYPE, and the translator refuses the whole text for it. Those methods are
    returned as `skipped`, with the formal that held them back, and are counted apart in the table."""
    formals = {}
    bad = {}
    bodies = []
    for group, name, cells in frames:
        if name == "\x00formal":
            # a declaration or record formal: the listing does not read its TYPE, so it is not known to be primitive
            formals[group] = formals.get(group, 0) + 1
            bad[group] = bad.get(group, 0) + 1
        elif is_type(name):
            formals[group] = formals.get(group, 0) + cells
            if name not in PRIMITIVE_TYPES:
                bad[group] = bad.get(group, 0) + cells
        elif name != "return" and re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
            # an identifier: a type alias (`S :: @Shape`) is listed as a frame named `::` and is no method
            bodies.append((group, name))
    calls = []
    skipped = []
    seen = set()
    for group, name in bodies:
        path = group + "\\" + name
        if path in seen:
            continue
        seen.add(path)
        if bad.get(group, 0):
            skipped.append(path)
            continue
        zeros = ", ".join(["0"] * formals.get(group, 0))
        calls.append(path + "(" + zeros + ")")
    return text + "\n" + "\n".join(calls) + "\n", calls, skipped


def parse_census(output):
    methods = []
    pending = None
    refused = []
    for line in output.splitlines():
        if line.startswith("form "):
            pending = line[len("form "):]
            continue
        if line.startswith("refused") or line.startswith("cannot read") or line.startswith("no LMX_CENSUS_PROGRAM"):
            refused.append(line)
            continue
        if line.endswith(" written"):
            methods.append({"path": line[: -len(" written")], "result": "written", "form": None})
            pending = None
            continue
        match = re.match(r"^(.+) fault (\d+)$", line)
        if match:
            methods.append({"path": match.group(1), "result": "fault " + match.group(2),
                            "form": pending if match.group(2) == "15" else None})
            pending = None
    return methods, refused


def process(row, phase):
    folder = os.path.join(WORK, row["name"])
    os.makedirs(folder, exist_ok=True)
    try:
        text = closure_text(row)
        open(os.path.join(folder, "text.lm2"), "w", encoding="utf-8", newline="\n").write(text)
        code, out, err = run_product(os.path.join(folder, "text.lm2"), listing=True, cwd=folder)
        open(os.path.join(folder, "list.out"), "w", encoding="utf-8").write(out)
        frames = frames_from(out)
        if phase == "names":
            counts = {}
            for _, name, _ in frames:
                counts[name] = counts.get(name, 0) + 1
            return {"names": counts, "name": row["name"]}
        augmented, calls, skipped = augment(text, frames)
        open(os.path.join(folder, "aug.lm2"), "w", encoding="utf-8", newline="\n").write(augmented)
        code, out, err = run_product(os.path.join(folder, "aug.lm2"), listing=False, cwd=folder)
        open(os.path.join(folder, "census.out"), "w", encoding="utf-8").write(out + "\n--stderr--\n" + err)
        methods, refused = parse_census(out)
        record = {"kind": row["kind"], "name": row["name"], "exit": code, "frames": len(frames),
                  "roots": len(calls), "skipped": skipped, "methods": methods, "refused": refused}
    except Exception as failure:  # one text's failure is its record, not the end of the corpus
        record = {"kind": row["kind"], "name": row["name"], "exit": -1, "frames": 0, "roots": 0,
                  "skipped": [], "methods": [], "refused": ["haiku: the census of this text failed: %s" % failure]}
    print(row["name"], "exit", record.get("exit"), "roots", record.get("roots"), "methods", len(record.get("methods", [])),
          "refused", len(record.get("refused", [])), flush=True)
    return record


def main(phase):
    os.makedirs(WORK, exist_ok=True)
    rows = corpus_rows()
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(lambda row: process(row, phase), rows))
    if phase == "names":
        counts = {}
        for record in results:
            for name, count in record.get("names", {}).items():
                counts[name] = counts.get(name, 0) + count
        with open(os.path.join(WORK, "names.tsv"), "w", encoding="utf-8") as handle:
            for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
                handle.write("%s\t%d\n" % (name, count))
        print("names:", len(counts), "distinct frame names over", len(results), "texts")
    else:
        with open(os.path.join(WORK, "corpus.json"), "w", encoding="utf-8") as handle:
            json.dump(results, handle, ensure_ascii=False, indent=1)
        print("records:", len(results))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "run")
