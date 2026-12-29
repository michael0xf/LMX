# apply_all.py TREE [--no-chunks]: one version of the memory of the start for 232 (opus, 28 December): sonnet's S1 (the builder's arena and the Emit), fifth's reading of
# one text at a time, mac-sonnet's chunks taken from the system. TREE holds lmx-dev/kernel-3 and tools of the base; each script belongs to the one named and only they
# change it
import pathlib, subprocess, sys

tree = pathlib.Path(sys.argv[1]).resolve()
work = pathlib.Path(__file__).resolve().parents[2]
steps = [("sonnet/emit/apply_s1.py", tree), ("fifth/texts/apply_texts.py", tree)]
# a base that holds the chunks already (refs/opus/232g and after) takes them no second time
given = "chunk_bytes_capacity" in (tree / "lmx-dev" / "kernel-3" / "kernel" / "arena.lm2").read_text(encoding="utf-8")
if "--no-chunks" not in sys.argv and not given:
    steps.append(("mac-sonnet/chunks/apply.py", tree / "lmx-dev" / "kernel-3" / "kernel"))
# the arena of a base that caches the table behind its own (apply_cache.py laid): that cache reads a growing table's old Array
if "sealed_slots" in (tree / "lmx-dev" / "kernel-3" / "kernel" / "layout.lm2").read_text(encoding="utf-8"):
    steps.append(("fifth/name-table/apply_cachefix.py", tree / "lmx-dev" / "kernel-3" / "kernel"))
for script, argument in steps:
    done = subprocess.run([sys.executable, "-I", str(work / script), str(argument)])
    if done.returncode != 0:
        sys.exit("apply_all.py: %s did not apply (status %d)" % (script, done.returncode))
print("apply_all.py: applied " + ", ".join(script for script, _ in steps))
