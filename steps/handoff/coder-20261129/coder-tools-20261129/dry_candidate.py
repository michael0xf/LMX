"""Read-only dry check of a registered candidate closure against real bundle files.

    python dry_candidate.py <scratch-root> <out-folder>

Copies the live flat configuration to a temporary one (its runs, permit, lock and busy markers point to the out
folder), registers the lead's candidate bundle by its two manifest files, and reads it back with the package code:
status, selection, pins and the exact stage/src set. No producer is started, no permit is written, the live
configuration, permit and lock are only read.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CHAIN = REPO / "build2/codex_fix250generationchain01"
STAGE = CHAIN / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-structural-result-accept-20261124/root01/service-candidate-return-at"
LIVE = REPO / "build2/lmx_dev/config.json"
NAME = "return-at-graph05"


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main():
    scratch, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    live_bytes = LIVE.read_bytes()
    data = json.loads(live_bytes)
    closure = {
        "role": "candidate",
        "description": "21.7 K3 candidate: RT04 runtime, Graph05 graph tool, FEH04 frontend; the stage/src of the bundle.",
        "acceptedRevision": "0c79ce0e34b202d6d9ab06c973ab2e780842c69f",
        "variables": {"graph": str(CHAIN / "sol-m14-field-values-01/codex-k3-return-at-graph05/graph_trans-prod.exe"),
                      "fe": str(CHAIN / "sol-m14-field-values-01/codex-k3-return-at-feh04/l2trans.exe")},
        "stage": str(STAGE), "stageManifest": str(STAGE / "stage.sha256"),
        "pinsManifest": str(STAGE / "artifacts.sha256"),
        "pins": {str(STAGE / "stage.sha256"): sha(STAGE / "stage.sha256"),
                 str(STAGE / "artifacts.sha256"): sha(STAGE / "artifacts.sha256")},
    }
    data.update(runs=str(out / "runs"), permit=str(out / "permit.json"), lock=str(out / "lock"),
                busy_markers=[str(out / "busy")], closures={NAME: closure})
    config = out / "dry-config.json"
    config.write_text(json.dumps(data, indent=2), encoding="utf-8")
    before = (sha(LIVE), LIVE.stat().st_size)
    python = REPO / "build2/lmx_dev/venv/Scripts/python.exe"
    done = subprocess.run([str(python), "-m", "tools.lmx_dev", "--root", str(scratch), "--config", str(config), "status"],
                          cwd=str(scratch), capture_output=True, text=True)
    status = json.loads(done.stdout)
    print("status exit", done.returncode)
    print("accepted:", {k: status["closures"]["accepted"].get(k) for k in ("role", "admitted", "operations")})
    print("candidate:", json.dumps(status["closures"][NAME], indent=1))
    probe = ("import json,sys\n"
             "sys.path.insert(0, %r)\n"
             "from pathlib import Path\n"
             "from tools.lmx_dev.runner import Runner\n"
             "from tools.lmx_dev.closures import select, verify_pins, verify_producer, stage_inventory\n"
             "runner = Runner(Path(%r), Path(%r))\n"
             "effective = select(runner.load(), %r)\n"
             "pins = verify_pins(effective)\n"
             "print('pins verified', len(pins))\n"
             "print('producers', json.dumps(verify_producer(effective, 'check:syntax')))\n"
             "inventory, files = stage_inventory(effective)\n"
             "print('stage', json.dumps(inventory))\n"
             "print('files listed', len(files))\n"
             "print('effectiveHash', effective['effectiveHash'])\n" % (str(scratch), str(scratch), str(config), NAME))
    done = subprocess.run([str(python), "-c", probe], cwd=str(scratch), capture_output=True, text=True)
    print(done.stdout, done.stderr)
    after = (sha(LIVE), LIVE.stat().st_size)
    print("live config unchanged:", before == after, "| permit written:", (out / "permit.json").exists(),
          "| runs made:", (out / "runs").exists(), "| lock made:", (out / "lock").exists())
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())
