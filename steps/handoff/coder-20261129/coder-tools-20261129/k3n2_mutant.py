"""Prepare a mutant of the K3n part 2 kernel in an isolated copy (never in the repository tree), and run the rows of
the tail on a built mutant.

    python k3n2_mutant.py prepare N1|N2|N3|C|S|T|P   -> R2 = <tmp>/k3n2-mutant-<M>/repo, S2 = CF/coder-k3n2-mutant-<m>
    bash k3n2_mutant.sh N1|N2|N3|C|S|T|P            -> runtime of the mutant (guarded build), the self-test row, the rows
    python k3n2_mutant.py rows N1                   -> the rows of the tail and of part 1 on the built mutant

Mutants, each one edit of the candidate kernel of the slice (lmx_graph_run.lm2):
  N1: no execution roots in the tail: neither the Structure under construction nor the temporary Value.
  N2: the temporary Value is a root, the Structure under construction is not.
  N3: the Structure under construction is a root, the temporary Value is not.
  C : the number of items is not compared with the number of the described fields.
  S : the items after a failed one are still evaluated.
  T : the value of an item is not received as the declared type of its field.
  P : the new place of an item is not named as its field.
The repository's working tree is only read.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
CAND = CF / "coder-k3n2-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
RUN = "selfbuild/src/l2src/lmx_graph_run.lm2"
BASE = CF / "cold-candidate48/full48/g2/frontend"
T = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
LIST = T / "w21-7-k3-structure-coder-2/regression.tsv"

PUSH = r'''    c.lmx_execution_roots_push(g\arena, @ tail_roots, (cast: (@) (@ value)), 1U, 0, 0U, (cast: (@) made), 0)
'''
RECEIVE = r'''    if: branch = 1
        status := lmx_graph_result_receive_as(g, c.LMX_TYPE_FOREIGN, (cast: (@) pool\scalar_abi), value)
    else:
        if: branch = 2
            status := lmx_graph_result_receive_as(g, c.LMX_TYPE_INT, (cast: (@) value\scalar_abi), value)
        ---
    ---
    if: status != 0
        return: status
'''
EDITS = {
    "N1": [(RUN, PUSH, "    # MUTANT N1: no execution roots for the Structure under construction and the temporary Value.\n")],
    "N2": [(RUN, PUSH, r'''    c.lmx_execution_roots_push(g\arena, @ tail_roots, (cast: (@) (@ value)), 1U, 0, 0U, 0, 0)
''')],
    "N3": [(RUN, PUSH, r'''    c.lmx_execution_roots_push(g\arena, @ tail_roots, 0, 0U, 0, 0U, (cast: (@) made), 0)
''')],
    "C": [(RUN,
           r'''    if: described = 0 || n != c.lmx_graph_count(described)
''',
           "    if: described = 0\n")],
    "S": [(RUN,
           r'''    while: i < n && status = 0
        c.lmx_walk_value_clear(@ value)
        status := lmx_graph_eval_record(g, code, c.lmx_graph_get_in(g, statement, i), @ value)
''',
           "    while: i < n\n        c.lmx_walk_value_clear(@ value)\n"
           "        status := lmx_graph_eval_record(g, code, c.lmx_graph_get_in(g, statement, i), @ value)\n")],
    "T": [(RUN, RECEIVE, "    # MUTANT T: the value is not received as the declared type of its field.\n")],
    "P": [(RUN,
           r'''    if: place = 0 || c.lmx_graph_name_address(g, place, name) != 0
''',
           "    if: place = 0\n")],
}


def apply(root, edits, staged=False):
    for rel, old, new in edits:
        path = root / (rel.replace("selfbuild/", "", 1) if staged else rel)
        text = path.read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("mutant anchor found %d times in %s" % (text.count(old), path))
        path.write_bytes(text.replace(old, new).encode("utf-8"))


def prepare(name):
    edits = EDITS[name]
    r2 = TMP / ("k3n2-mutant-%s" % name) / "repo"
    s2 = CF / ("coder-k3n2-mutant-%s" % name.lower())
    if s2.exists():
        raise SystemExit("the mutant stage exists: " + str(s2))
    if r2.parent.exists():
        shutil.rmtree(r2.parent)
    r2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", r2 / "selfbuild")
    shutil.copytree(CAND, s2)
    apply(r2, edits)
    apply(s2, edits, staged=True)
    repo_sha = hashlib.sha256((REPO / RUN).read_bytes()).hexdigest()[:16]
    mutant_sha = hashlib.sha256((r2 / RUN).read_bytes()).hexdigest()[:16]
    print("%s  repo %s  mutant %s" % (RUN, repo_sha, mutant_sha))
    print("R2", r2)
    print("S2", s2)
    return mutant_sha


def letter(text):
    match = re.search(r"l2_eternal_driver: exit (\d+), expected", text)
    if match:
        return "exit" + match.group(1)
    return "ok" if "42 checks, 0 roots" in text else "?"


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace") if os.path.isfile(path) else ""


def rows(name):
    s2 = CF / ("coder-k3n2-mutant-%s" % name.lower())
    rt = s2 / ("coder-k3n2-mutant-%s-rt01" % name.lower())
    tool = str(CAND / "coder-k3n2-tool01/lmxtool-tool.exe")
    fe = str(CAND / "coder-k3n2-feh01/l2trans.exe")
    graph = str(CAND / "coder-k3n2-graph02/graph_trans-prod.exe")
    out = TMP / "k3n2-accept01" / ("mutant-%s" % name.lower()) / "rows"
    out.mkdir(parents=True, exist_ok=True)
    killed, table = [], []
    for line in LIST.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        row_name, kind, source, pin, entry = line.split("\t")
        if not (row_name.startswith("sc_tail_") or row_name.startswith("sc_nested_")):
            continue
        row = out / row_name
        if row.exists():
            shutil.rmtree(row)
        command = [tool, "0", "entry", "0", "--", "graph-check", str(REPO), str(s2), str(BASE), fe, str(rt), graph, str(row),
                   "%s/tests/graph/%s.lm3" % (CAND, row_name), "%s/tests/graph/%s.expected" % (CAND, row_name)] + pin.split() + [entry]
        done = subprocess.run(command, cwd=str(s2), capture_output=True, text=True, errors="replace")
        (out.parent / (row_name + ".log")).write_text(done.stdout + done.stderr, encoding="utf-8", newline="\n")
        verdicts = []
        for text in done.stdout.splitlines():
            words = text.split()
            if len(words) >= 4 and words[0] == "GRAPH-CHECK":
                verdicts.append("%s=%s" % (words[1], words[3]))
        text = "exit %d | %s | interp %s" % (done.returncode, " ".join(verdicts), letter(read(row / "interp.log")))
        table.append("%-32s %s" % (row_name, text))
        if done.returncode != 0:
            killed.append(row_name)
    (out / "table.txt").write_text("\n".join(table) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(table))
    print("MUTANT %s: %d rows fail (%d rows run)%s" % (name, len(killed), len(table), (" " + " ".join(killed)) if killed else ""))
    return len(killed)


def main():
    mode, name = sys.argv[1], sys.argv[2]
    if mode == "prepare":
        prepare(name)
    elif mode == "rows":
        raise SystemExit(0 if rows(name) else 3)
    else:
        raise SystemExit("prepare NAME | rows NAME")


if __name__ == "__main__":
    main()
