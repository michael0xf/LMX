# run_whole.py TREE CORPUS SAMPLE PROGRAM (helper, 27 December 2026; opus's decision for the census: no hook, no LMX_CASE_CLOSURE): does each program of the
# census sample RUN from a unit SLJIT made while running, and give the answer C gives?
# For every sampled text that is a case of TREE's acceptance table with an entry MODULE\method, a case t_NAME is written into TREE's tests: the program as it
# is (so its code and graph are in the product), and a method that translates the same text while running, builds the unit's root R0 by SLJIT, calls it with the
# Thread and the graph, and compares the answer with the case's expected one.
# The first line of every t_NAME is `# with: sljit_emit.lm2 <the folder files of the original's closure, the original itself and the t_ files left out>;`.
# The closure is asked of the preparation PROGRAM (argument 4) for each original, before any t_ file is written, as the preparation of its own folder asks
# it: the folder of the file, its name, no library, no packages, machine linux, the C libraries and the kernel's folder. So a name that the harness and the
# original both declare is taken from the named files only, as the clash rule takes any test's (the first line names the file, nothing else is hooked).
# The rows go to TREE/run_whole.tsv. Exits of a case: 0 the same answer; 2..5 the text is not read or not translated while running; 6 SLJIT builds no code;
# 7 another answer; anything else a crash or the program's own end. A case the preparation refuses by itself is run and counted «not prepared» (census_table.py).
# The sample is the census's: sample.txt beside this script (every fourth folder of the corpus that has aug.lm2 and is not kernel_*).
import glob, os, re, subprocess, sys

tree, corpus, sample_file, program = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
tests = tree + "/lmx-dev/kernel-3/tests/"
kernel = tree + "/lmx-dev/kernel-3/kernel"
libraries = tree + "/third_party/lmx_c99_compact/vendor"

table = {}
for line in open(tree + "/tools/lmx_dev/acceptance_cases.tsv", encoding="utf-8"):
    cells = line.rstrip("\n").split("\t")
    if len(cells) >= 4 and not line.startswith("#"):
        table[cells[0]] = cells

sample = [l.strip() for l in open(sample_file, encoding="utf-8") if l.strip()]

HARNESS = r'''%(includes)s

%(body)s

SljitTime:
    import: @layout
    # the unit's own root method: it calls the entry with every formal filled as the static start fills them
    ShapeEntry:
        thread :@
        own :@
        return: int
    Entry :: @ShapeEntry
    # a program that ends its turn (`sys.endturn()`) begins again at the first line of the root, and that is this method: the code and the graph made once are kept
    kept_code :@ 0
    kept_graph :@ 0
    return: int
    judged:
        again :@Entry SljitTime\kept_code
        answered :int again((cast: (@) Thread\ref_lmx\current()), SljitTime\kept_graph)
        if: answered != %(expected)s
            c.printf("SLJIT-OTHER %%d\n" answered)
            return: 7
        c.printf("SLJIT-SAME\n")
        return: 0
    run:
        if: SljitTime\kept_code != 0
            return: SljitTime\judged()
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        source :@char "%(quoted)s"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
        before :long (cast: (long) c.clock())
        made :@KernelLmx sys.translate(graph)
        c.printf("SLJIT-TIME translated in %%ld ms\n" ((cast: (long) c.clock()) - before) / 1000L)
        c.fflush(c.stdout)
        if: made = 0
            return: 3
        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)
        if: length(answer\errors) != 0U
            items :@@ (cast: (@@) answer\errors\storage)
            refusal :@KernelLmx (cast: (@KernelLmx) items[0])
            said :@SysDiagnosticFields (cast: (@SysDiagnosticFields) refusal\storage)
            why :@char Tool\word\text(said\rule)
            c.printf("SLJIT-REFUSED %%s\n" why)
            return: 4
        if: answer\l1 = 0
            return: 4
        # CENSUS_L1=<file> in the environment: the text of the unit is written there
        wanted_file :@char c.getenv("CENSUS_L1")
        if: wanted_file != 0
            text_file :@c.FILE c.fopen(wanted_file "wb")
            if: text_file != 0
                c.fwrite((cast: (@) (answer\l1)\storage) 1U length(answer\l1) text_file)
                c.fclose(text_file)
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
        fault :int 0
        before := (cast: (long) c.clock())
        code :@ SljitUnit\compile\made(lowered, "R0\\R0\\R0", @fault)
        c.printf("SLJIT-TIME machine code in %%ld ms\n" ((cast: (long) c.clock()) - before) / 1000L)
        c.fflush(c.stdout)
        if: code = 0 || fault != 0
            c.printf("SLJIT-NOCODE %%d\n" fault)
            return: 6
        SljitTime\kept_graph := (cast: (@) graph)
        SljitTime\kept_code := code
        before := (cast: (long) c.clock())
        outcome :int SljitTime\judged()
        c.printf("SLJIT-TIME ran in %%ld ms\n" ((cast: (long) c.clock()) - before) / 1000L)
        return: outcome
'''


def library_for(folder, row_packages):
    """The library field of prepare_case.sh: a case of a library's tests names the library's folder, unless the library's name is one of the row's packages."""
    if re.search(r"/libraries/[^/]+/tests$", folder):
        lib = folder[:-len("/tests")]
        if os.path.basename(lib) not in row_packages.split():
            return lib
    return "-"


def ask_closure(path, row_packages):
    """The preparation program's closure of the original at PATH, asked as the preparation of its own folder asks it (see the header). Returns (names, words).
    The packages are not passed (no rows file): they name package rows, not the folder's names; the library field is the preparation's."""
    folder = os.path.dirname(os.path.abspath(path))
    first = os.path.basename(path)
    stdin = "\n".join([folder, first, library_for(folder, row_packages), "-", "linux", libraries, kernel, "0"]) + "\n"
    done = subprocess.run([program], input=stdin, capture_output=True, text=True)
    if done.returncode != 0:
        return None, done.stderr.strip()
    return [l.strip() for l in done.stdout.split("\n") if l.strip()], ""


def with_line(original, closure):
    """The first line of a harness: the sljit_emit file, and the folder files of the original's closure except the original and the t_ files."""
    base = os.path.basename(original)
    chosen = ["sljit_emit.lm2"]
    for name in closure or []:
        if name in chosen or name == base or name == original or name.startswith("t_") or "/" in name:
            continue
        chosen.append(name)
    line = "# with: " + " ".join(chosen) + ";"
    if len(line) > 4000:
        raise SystemExit("run_whole: the with: line of %s is too long" % original)
    return line


# phase 1: every valid case and the closure of its original, before any t_ file is written
cases, skipped = [], {}
for name in sample:
    cells = table.get(name)
    why = None
    if cells is None:
        why = "not a case of the table"
    elif not re.match(r"^[A-Za-z_]\w*(\\[A-Za-z_]\w*)+$", cells[2]):
        why = "no method entry"
    elif not re.match(r"^-?\d+$", cells[3]):
        why = "no number expected"
    if why is None:
        path = tests + cells[1]
        source = open(path, encoding="utf-8").read().replace("\r\n", "\n")
        module = cells[2].split("\\")[0]
        lines = [l for l in source.split("\n") if not re.match(r"^[A-Za-z_]\w*(\\\w+)*\(.*\)\s*$", l) and not l.startswith("#")]
        program_text = "\n".join(lines).strip("\n")
        includes = [l for l in program_text.split("\n") if l.startswith("include:")]
        body = "\n".join(l for l in program_text.split("\n") if not l.startswith("include:")).strip("\n")
        text = "\n".join(includes + [body, cells[2] + "()", ""])
        items = [l for l in text.split("\n") if l and not l[0].isspace() and not l.startswith("---") and not l.startswith(")")]
        at = next((i for i, l in enumerate(items) if re.match(r"^%s\s*:" % re.escape(module), l)), None)
        if at is None:
            why = "the module is not found in its file"
    if why is not None:
        skipped.setdefault(why, []).append(name)
        continue
    note = cells[4] if len(cells) > 4 else ""
    packages = note[len("packages: "):].split(";")[0] if note.startswith("packages: ") else ""
    row_packages = (packages + " sljit").strip()
    closure, words = ask_closure(path, row_packages)
    cases.append({"name": name, "cells": cells, "includes": includes, "body": body, "text": text, "module": module,
                  "closure": closure, "words": words, "row_packages": row_packages})

# phase 2: the harnesses, each with its first line, and the rows
rows, refused_closure = [], []
for case in cases:
    name, cells = case["name"], case["cells"]
    quoted = case["text"].replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    harness = HARNESS % {"includes": "\n".join(case["includes"]), "body": case["body"], "quoted": quoted,
                         "path": (case["module"] + "\\" + cells[2]).replace("\\", "\\\\"), "at": 0, "expected": cells[3]}
    if case["closure"] is None:
        refused_closure.append(name)
    head = with_line(cells[1], case["closure"])
    open(tests + "t_%s.lm2" % name, "w", encoding="utf-8", newline="\n").write(head + "\n" + harness)
    note = cells[4] if len(cells) > 4 else ""
    packages = note[len("packages: "):].split(";")[0] if note.startswith("packages: ") else ""
    # a case whose own end is a signal (134, a named abort) ends the unit too: the row expects that end
    ending = cells[3] if int(cells[3]) >= 128 else "0"
    rows.append("t_%s\tt_%s.lm2\tSljitTime\\run\t%s\tpackages: %s; run_whole" % (name, name, ending, (packages + " sljit").strip()))

open(tree + "/run_whole.tsv", "w", encoding="utf-8", newline="\n").write("".join(r + "\n" for r in rows))
print("sample", len(sample), "cases written", len(rows), "skipped", {k: len(v) for k, v in skipped.items()})
if refused_closure:
    print("the program refuses the closure of the original (the harness keeps only sljit_emit.lm2 in its with: line; the preparation decides):", " ".join(refused_closure))
