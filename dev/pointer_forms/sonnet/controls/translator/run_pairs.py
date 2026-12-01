"""Translate each pair of make_pairs.py with one L2 translator and compare the L1 texts; translate each admission
module and compare translates or refused with ADMISSION.tsv.

    python -I -B run_pairs.py L2TRANS STAGE_SRC LABEL

L2TRANS is the module translator under test, STAGE_SRC a stage's src folder (its l2src headers and tables). Writes
candidate-LABEL/RESULTS.md next to this script: identical, differ, or refused with the first error line of each side.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def translate(tool, src, source, out):
    command = [tool, "0", "entry", "0", "--", "--library", "--machine", "probe", str(source),
               "l2src/convert.lm2", "l2src/primitive.lm2", str(out)]
    done = subprocess.run(command, cwd=src, capture_output=True, text=True, timeout=1200, errors="replace")
    errors = [s for s in (done.stdout + done.stderr).split("\n") if "l2trans" in s]
    return done.returncode, (errors[0] if errors else "")


def main():
    tool, src, label = sys.argv[1], sys.argv[2], sys.argv[3]
    target = HERE / ("candidate-" + label)
    target.mkdir(parents=True, exist_ok=True)
    rows = ["# Prefix-count equalities on the module translator, " + label, "",
            "| pair | verdict | first | second |", "| --- | --- | --- | --- |"]
    names = [s.split("\t")[0] for s in (HERE / "EXPECTED.tsv").read_text(encoding="utf-8").split("\n")[1:] if s]
    for name in names:
        answers, texts = [], []
        for side in ("a", "b"):
            out = target / (name + "-" + side + ".lm1")
            code, error = translate(tool, src, HERE / name / side / "probe.lm2", out)
            answers.append("%d %s" % (code, error))
            texts.append(out.read_bytes() if code == 0 and out.is_file() else None)
        if None in texts:
            verdict = "refused"
        else:
            verdict = "identical" if texts[0] == texts[1] else "differ"
        rows.append("| %s | %s | %s | %s |" % (name, verdict, answers[0][:160], answers[1][:160]))
    rows += ["", "| admission | expected | answer |", "| --- | --- | --- |"]
    for line in (HERE / "ADMISSION.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if not line:
            continue
        name, _, _, expected = line.split("\t")
        code, error = translate(tool, src, HERE / name / "probe.lm2", target / (name + ".lm1"))
        answer = "translates" if code == 0 else "refused"
        rows.append("| %s | %s | %s %s |" % (name, expected, answer, error[:200]))
    (target / "RESULTS.md").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(rows))


main()
