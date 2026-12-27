# run_whole.py TREE CORPUS [SAMPLE]: (helper copy, 27 December 2026: the names come from SAMPLE, sample.txt beside this script) does each program of the census sample RUN from a unit SLJIT made while running, and give the answer C gives?
# For every sampled text that is a case of TREE's acceptance table with an entry MODULE\method, a case t_NAME is written into TREE's tests: the program as it
# is (so its code and graph are in the product), and a method that translates the same text while running, builds the unit's root R0 by SLJIT, calls it with the
# Thread and the graph, and compares the answer with the case's expected one.
# The rows go to TREE/run_whole.tsv. Exits of a case: 0 the same answer; 2..5 the text is not read or not translated while running; 6 SLJIT builds no code;
# 7 another answer; anything else a crash or the program's own end.
# The sample is the census's: every fourth text of the corpus that has a program, the kernel's modules left out (census/l1/again.sh).
import glob, os, re, sys

tree, corpus = sys.argv[1], sys.argv[2]
tests = tree + "/lmx-dev/kernel-3/tests/"

table = {}
for line in open(tree + "/tools/lmx_dev/acceptance_cases.tsv", encoding="utf-8"):
    cells = line.rstrip("\n").split("\t")
    if len(cells) >= 4 and not line.startswith("#"):
        table[cells[0]] = cells

# the names: sample.txt beside this script (27 December 2026, the task of sonnet: made once from the corpus by this census's rule, every fourth folder
# of the corpus that has aug.lm2 and is not kernel_*); a third argument names another file. The corpus argument is kept, not read.
sample_file = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.txt")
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

rows, originals, skipped = [], [], {}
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
        program = "\n".join(lines).strip("\n")
        includes = [l for l in program.split("\n") if l.startswith("include:")]
        body = "\n".join(l for l in program.split("\n") if not l.startswith("include:")).strip("\n")
        text = "\n".join(includes + [body, cells[2] + "()", ""])
        items = [l for l in text.split("\n") if l and not l[0].isspace() and not l.startswith("---") and not l.startswith(")")]
        at = next((i for i, l in enumerate(items) if re.match(r"^%s\s*:" % re.escape(module), l)), None)
        if at is None:
            why = "the module is not found in its file"
    if why is not None:
        skipped.setdefault(why, []).append(name)
        continue
    quoted = text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    lowered_path = (module + "\\" + cells[2]).replace("\\", "\\\\")
    harness = HARNESS % {"includes": "\n".join(includes), "body": body, "quoted": quoted, "path": lowered_path, "at": at, "expected": cells[3]}
    open(tests + "t_%s.lm2" % name, "w", encoding="utf-8", newline="\n").write(harness)
    originals.append("t_%s.lm2 %s" % (name, cells[1]))
    note = cells[4] if len(cells) > 4 else ""
    packages = note[len("packages: "):].split(";")[0] if note.startswith("packages: ") else ""
    # a case whose own end is a signal (134, a named abort) ends the unit too: the row expects that end
    ending = cells[3] if int(cells[3]) >= 128 else "0"
    rows.append("t_%s\tt_%s.lm2\tSljitTime\\run\t%s\tpackages: %s; run_whole" % (name, name, ending, (packages + " sljit").strip()))

open(tree + "/run_whole.tsv", "w", encoding="utf-8", newline="\n").write("".join(r + "\n" for r in rows))
# the closure of a case t_X (LMX_CASE_CLOSURE of prepare_case.sh): itself, the emitter, and what X itself needs. The usual closure would take every file
# that defines a name the harness uses, so the other harnesses and the originals, which define the same names
open(tree + "/run_whole_originals.txt", "w", encoding="utf-8", newline="\n").write("".join(o + "\n" for o in originals))
closure = tree + "/run_whole_closure.sh"
open(closure, "w", encoding="utf-8", newline="\n").write("""#!/bin/sh
folder=$2; name=$3
orig=$(awk -v n="$name" '$1 == n {print $2}' %s/run_whole_originals.txt)
{ echo "$name"; echo sljit_emit.lm2; python3 -B %s/tools/lmx_dev/case_closure.py "$folder" "$orig" | grep -v -x "$orig" | grep -v '^t_'; } | awk '!seen[$0]++'
""" % (tree, tree))
os.chmod(closure, 0o755)
print("sample", len(sample), "cases written", len(rows), "skipped", {k: len(v) for k, v in skipped.items()})
