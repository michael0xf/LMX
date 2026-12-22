"""Pin the accepted W3 producers. Creating configuration does not open the pipeline."""
from pathlib import Path

from .runner import sha, write_json


def accepted_w3(root: Path, output: Path) -> dict:
    chain = root / "build/codex_fix250generationchain01"
    stage = chain / "sol-m14-field-values-01"
    t = chain / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
    baseline = t / "w4-accept-20261124/root01/baseline-w3-immutable-stage"
    values = {
        "tool": stage / "codex-w3-s2126i-g2-tool/lmxtool-tool.exe",
        "fe": stage / "codex-w3-s2126i-g2-frontend/l2trans.exe",
        "graph": stage / "codex-w3-s2126i-g2-graph/graph_trans-prod.exe",
        "runtime": stage / "codex-w3-s2126i-g2-runtime/driver.o",
        "observed": stage / "codex-w3-s2126i-g2-runtime/driver-observe.o",
        "base": chain / "cold-candidate48/full48/g2/frontend"
    }
    required = [*values.values(), baseline / "src"]
    absent = [str(p) for p in required if not p.exists()]
    if absent:
        raise ValueError("Accepted closure is incomplete: " + ", ".join(absent))
    data = {
        "version": 1,
        "acceptedRevision": "cb7a8798a1c9a271ec7cb544db335f1f908563e9",
        "description": "W3 accepted producers.",
        "runs": str(root / "build/lmx_dev/runs"),
        "permit": str(root / "build/lmx_dev/compiler-permit.json"),
        "lock": str(t / "machine.lock.d"),
        "busy_markers": [str(t / "docs-check.running"), str(t / "quiet.running")],
        "stage": str(baseline),
        "variables": {k: str(v) for k, v in values.items()},
        "pins": {str(p): sha(p) for p in list(values.values())[:5]},
        "watch": [str(baseline), str(values["base"])],
        "memory_start_mb": 900, "memory_floor_mb": 600,
        "operations": {
            "check:syntax": {
                "hosted_exit_adapter": "p0-v1",
                "description": "Accepted Graph P0 parser only. No initializer/test/body execution; no sys-check claim.",
                "argv": ["{graph}", "0", "entry", "0", "--", "p0", "{source}"],
                "cwd": "{stage}/src", "timeout": 30, "rejected_codes": [2],
                "achieved_phase": "P0 syntax"
            },
            "check:static": {
                "unavailable": "This accepted W3 frontend has no --check-only word (it predates the hosted L2 CHECK phase). check:static is wired only for a bundle that declares \"static\": true for a frontend that has the word; it is not the normative sys-check."
            },
            "check:translate": {
                "description": "Accepted frontend translates L2 to L1 (includes its CHECK), without executing the target program. Not sys\\translate.",
                "argv": ["{fe}", "0", "entry", "0", "--", "{source}", "{run}/output.lm1"],
                "cwd": "{stage}/src", "timeout": 300, "suffixes": [".lm2"], "rejected_codes": [1, 2],
                "artifacts": ["{run}/output.lm1"], "achieved_phase": "L1 translation"
            }
        }
    }
    write_json(output, data)
    return {"config": str(output), "compilerWindow": "closed", "producerPins": len(data["pins"])}
