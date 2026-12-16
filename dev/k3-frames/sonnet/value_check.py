"""val_run.py LOWER_RUN_OUTPUT.txt WORKDIR: the VALUE check of the cases that lower_run printed as C.

The entry LowerRunCheck only lowers each case and prints `=== run / name / expected N / === c / <C text>` (or `not lowered`); the value of a case is what its C gives when
compiled and run (the second step of the case, the old tools/run_probes.py): the C text, a main that prints lmx_probe(), gcc -std=c99 -O0, one run with a timeout.
Prints one line per case: name, expected, lowered or not, and the value (or the compiler/runtime failure)."""
import pathlib, re, subprocess, sys

out = pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8", "replace").replace("\r", "")
work = pathlib.Path(sys.argv[2]); work.mkdir(parents=True, exist_ok=True)
rows = []
for block in out.split("=== run\n")[1:]:
    lines = block.split("\n")
    name = lines[0]
    expected = None
    for line in lines[1:3]:
        if line.startswith("expected "):
            expected = int(line.split()[1])
    body = "\n".join(lines[1:])
    if "=== c\n" not in body:
        rule = ""
        m = re.search(r"refused:\n([^\n]*)\n", body)
        if m:
            rule = m.group(1)
        rows.append((name, expected, "not lowered", rule))
        continue
    code = body.split("=== c\n", 1)[1].split("=== run")[0].split("=== end")[0]
    c_file = work / (name + ".c"); exe = work / (name + ".exe")
    c_file.write_text(code + "\n#include <stdio.h>\nint main(void) {\n    printf(\"%d\\n\", lmx_probe());\n    return 0;\n}\n", encoding="utf-8")
    comp = subprocess.run(["gcc", "-std=c99", "-O0", "-g0", str(c_file), "-o", str(exe)], capture_output=True, text=True)
    if comp.returncode != 0:
        first = [l for l in comp.stderr.split("\n") if "error" in l][:1]
        rows.append((name, expected, "C does not compile", first[0][:140] if first else comp.stderr[:140]))
        continue
    try:
        run = subprocess.run([str(exe)], capture_output=True, text=True, timeout=20)
        value = run.stdout.strip()
        rows.append((name, expected, "lowered", "value " + value + (" OK" if value == str(expected) else " WRONG") + ("" if run.returncode == 0 else " (exit %d)" % run.returncode)))
    except subprocess.TimeoutExpired:
        rows.append((name, expected, "lowered", "run timed out"))
for name, expected, state, note in rows:
    print("%-34s expected %-5s %-18s %s" % (name, expected, state, note))
good = sum(1 for r in rows if r[2] == "lowered" and r[3].endswith(" OK"))
print("%d cases, %d lowered and right, %d not lowered, %d wrong or failed" % (len(rows), good, sum(1 for r in rows if r[2] == "not lowered"), sum(1 for r in rows if r[2] != "not lowered" and not r[3].endswith(" OK"))))
