"""Write the three proposed fixes of the packet's examples (a missing tail cutter before a decrease of two levels)
into probe files and run the P0 syntax check of the lmx-dev service on each.

    python probe_fix3.py OUT_DIR [--check]

The fixed texts are the catalogue texts of the repository with one cutter line inserted; OUT_DIR must be inside
the project (the service checks only files of the project). With --check each file goes through
`entry.py check FILE --phase syntax --closure hosted-static-21-7` and the result lines are printed.
"""
import io
import json
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
SRC = REPO / "tests/doc_examples/src"
# id, text to find (one line), cutter line to insert after it
FIXES = [
    ("03_domain_and_persistence__016_repository_comparision.b01", "            return: row\\id = id", "    ---"),
    ("05_cloud_and_resilience__039_retry_comparision.b02", "            delay(1 << (attempt - 1))", "    ---"),
    ("LMX_examples_and_analogies.ru.b33", "                    return: 0\n                if:", None),
]
# The third fix is not "after a line": the cutter goes between the inner return and the next line of the outer body.
THIRD_OLD = "                    return: 0\n            i += 1\n"
THIRD_NEW = "                    return: 0\n                ---\n            i += 1\n"


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    fixed = {}
    for name, old, cutter in FIXES:
        path = next(p for p in (SRC / (name + ".lm3"), SRC / (name + ".lmx")) if p.is_file())
        text = path.read_bytes().decode("utf-8")
        assert "\r" not in text
        if cutter is None:
            assert text.count(THIRD_OLD) == 1, name
            new = text.replace(THIRD_OLD, THIRD_NEW)
        else:
            assert text.count(old + "\n") == 1, name
            new = text.replace(old + "\n", old + "\n" + cutter + "\n")
        target = out / (name + ".fixed.lm3")
        target.write_bytes(new.encode("utf-8"))
        fixed[name] = target
        print("%s: %d -> %d lines" % (name, text.count("\n"), new.count("\n")))
    if "--check" in sys.argv:
        python = REPO / "build2/lmx_dev/venv/Scripts/python.exe"
        entry = REPO / "tools/lmx_dev/entry.py"
        for name, target in fixed.items():
            done = subprocess.run([str(python), str(entry), "check", str(target), "--phase", "syntax", "--closure", "hosted-static-21-7"],
                                  capture_output=True, text=True, errors="replace")
            try:
                answer = json.loads(done.stdout)
                line = "%s %s exit %s %s %s" % (answer.get("execution"), answer.get("result"), answer.get("exitCode"),
                                               (answer.get("diagnostics") or [""])[0][:120] if isinstance(answer.get("diagnostics"), list) else "", answer.get("runId"))
            except ValueError:
                line = (done.stdout + done.stderr)[-300:]
            print("   ", name, "->", line)


if __name__ == "__main__":
    main()
