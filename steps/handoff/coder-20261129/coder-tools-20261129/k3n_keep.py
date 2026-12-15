"""Copy the run artifacts of the K3n slice 1 from the temporary folder to the acceptance folder of the slice under T
(logs, verdicts, lists, sources of the probes; no executables, objects or generated C).

    python k3n_keep.py
"""
import hashlib
import os
import shutil
from pathlib import Path

SRC = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
CF = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01")
T = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
DST = T / "w21-7-k3-structure-accept-20261124/runs"
KEEP = ["k3n-accept01", "k3n-bench01", "k3n-bench01-linear", "k3n-bench01-growth", "k3n-bench01-control"]
SKIP_EXT = (".exe", ".o", ".empty", ".pyc")
SKIP_NAMES = ("p.c", "p.lm1", "graph_structure_result_code.lm3", "graph_structure_result_batch.lm3",
              "graph_structure_result_f.lm3", "graph_structure_result_s.lm3", "graph_structure_result_g.lm3",
              "graph_structure_result_x.lm3", "graph_structure_result_p.lm3", "k3n_probe_code.lm3")
# the script folder keeps the scripts of the slice beside the runs
SCRIPTS = sorted((SRC).glob("k3n_*.py")) + sorted((SRC).glob("k3n_*.sh")) + sorted((SRC).glob("patch_k3n*.py")) + [
    SRC / "assemble_k3n.py", SRC / "prepare_k3n_pkg.py", SRC / "commit_k3n.txt"]


def copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    return hashlib.sha256(target.read_bytes()).hexdigest()


def main():
    if DST.exists():
        raise SystemExit("the acceptance folder of the runs exists: " + str(DST))
    rows, total = [], 0
    for name in KEEP:
        for folder, _, files in os.walk(SRC / name):
            for file in files:
                if file.endswith(SKIP_EXT) or file in SKIP_NAMES:
                    continue
                source = Path(folder) / file
                target = DST / source.relative_to(SRC)
                rows.append((source.relative_to(SRC).as_posix(), copy(source, target)))
                total += target.stat().st_size
    (DST / "scripts").mkdir(parents=True)
    for script in SCRIPTS:
        rows.append(("scripts/" + script.name, copy(script, DST / "scripts" / script.name)))
    (DST / "SHA256SUMS").write_bytes("".join("%s  %s\n" % (digest, rel) for rel, digest in sorted(rows)).encode("ascii"))
    print("%d files, %.1f MB -> %s" % (len(rows), total / 1e6, DST))


if __name__ == "__main__":
    main()
