# apply_all.py TREE [--no-chunks] [--t1]: the tree of the builder's version, right after 232 (opus, 29 December): sonnet's S1 (the builder's arena and the Emit), fifth's
# reading of one text at a time, sonnet's one look of a cell's name at the bind of the native rows; T1 (a program's graph in an arena of its own) only with --t1 while
# the kernel cells seen from a program's root are not all answered for (29 December); mac-sonnet's chunks where the base has them not. TREE holds lmx-dev/kernel-3 and tools of the base; each script belongs to the one named and only they
# change it
import pathlib, subprocess, sys

tree = pathlib.Path(sys.argv[1]).resolve()
work = pathlib.Path(__file__).resolve().parents[2]
steps = [("sonnet/emit/apply_s1.py", tree), ("fifth/texts/apply_texts.py", tree)]
# Astra's mend of Emit (the storage of an Array at offset 1 of a chunk), with its row
steps.append(("fifth/emit-storage/apply_emit_storage.py", tree))
# a base that holds the chunks already (refs/opus/232g and after) takes them no second time
given = "chunk_bytes_capacity" in (tree / "lmx-dev" / "kernel-3" / "kernel" / "arena.lm2").read_text(encoding="utf-8")
if "--no-chunks" not in sys.argv and not given:
    steps.append(("mac-sonnet/chunks/apply.py", tree / "lmx-dev" / "kernel-3" / "kernel"))
# the arena of a base that caches the table behind its own (apply_cache.py laid): that cache reads a growing table's old Array
if "sealed_slots" in (tree / "lmx-dev" / "kernel-3" / "kernel" / "layout.lm2").read_text(encoding="utf-8"):
    steps.append(("fifth/name-table/apply_cachefix.py", tree / "lmx-dev" / "kernel-3" / "kernel"))
steps.append(("sonnet/apply_native_rows.py", tree))
# the check of interpreter_records that read its own arena's first chunk (fable_pc and opus, 29 December: mended in the row, with S1)
steps.append(("fifth/steady-chunk/apply_steady.py", tree))
if "--t1" in sys.argv:
    steps.append(("fifth/t1/apply_t1form.py", tree))
    steps.append(("helper/t1-climbs/apply_q1.py", tree))
for script, argument in steps:
    done = subprocess.run([sys.executable, "-I", str(work / script), str(argument)])
    if done.returncode != 0:
        sys.exit("apply_all.py: %s did not apply (status %d)" % (script, done.returncode))
print("apply_all.py: applied " + ", ".join(script for script, _ in steps))
