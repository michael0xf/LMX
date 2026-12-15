"""The lead's own P0 run of the whole examples catalogue through lmx-dev, compared with the classes of index.tsv.

    python verify_catalogue_p0.py OUT.tsv

One check per text (the accepted closure, phase syntax); `notRun` is retried up to 40 times with a pause (another
holder of the machine lock). Output: id, file, index p0, index class, result, first diagnostic code, runId. Exit 1 when
a text with p0 0 did not pass or a text with p0 6 passed.
"""
import csv
import io
import json
import subprocess
import sys
import time

ROOT = "C:/Nyasha_Planet/LMX"
PY = ROOT + "/build2/lmx_dev/venv/Scripts/python.exe"
ENTRY = ROOT + "/tools/lmx_dev/entry.py"


def main():
    with io.open(ROOT + "/tests/doc_examples/index.tsv", encoding="utf-8", newline="") as handle:
        rows = [line for line in csv.reader(handle, delimiter="\t") if line and line[0] and not line[0].startswith("#")]
    bad = 0
    with io.open(sys.argv[1], "w", encoding="utf-8", newline="\n") as out:
        for number, row in enumerate(rows, 1):
            name, p0, klass = row[0], row[3], row[6]
            source = None
            for suffix in (".lm3", ".lmx"):
                path = "%s/tests/doc_examples/src/%s%s" % (ROOT, name, suffix)
                if __import__("os").path.isfile(path):
                    source = path
            if source is None:
                out.write("\t".join([name, "-", p0, klass, "MISSING", "", ""]) + "\n")
                bad += 1
                continue
            for attempt in range(40):
                done = subprocess.run([PY, ENTRY, "check", source, "--phase", "syntax"], capture_output=True, text=True, errors="replace")
                try:
                    answer = json.loads(done.stdout)
                except ValueError:
                    answer = {"result": "noJson"}
                if answer.get("execution") != "unavailable":
                    break
                time.sleep(3)
            diagnostics = answer.get("diagnostics") or []
            code = str(diagnostics[0].get("code")) if isinstance(diagnostics, list) and diagnostics and isinstance(diagnostics[0], dict) else (
                str(diagnostics.get("code")) if isinstance(diagnostics, dict) and diagnostics else "")
            result = answer.get("result")
            out.write("\t".join([name, source, p0, klass, str(result), code, str(answer.get("runId"))]) + "\n")
            out.flush()
            if (p0 == "0" and result != "passed") or (p0 == "6" and result == "passed") or result not in ("passed", "rejected"):
                bad += 1
                print("MISMATCH %s: index p0 %s class %s -> %s code %s %s" % (name, p0, klass, result, code, answer.get("message", "")[:80]))
            if number % 100 == 0:
                print("%d of %d" % (number, len(rows)), flush=True)
    print("texts %d, mismatches %d" % (len(rows), bad))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
