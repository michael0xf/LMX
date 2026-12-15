# WSL draft acceptance

Run the full acceptance of `lmx-dev/kernel-draft/` on the WSL clone `/opt/apps/LMX`.
The service Python must already exist at `/opt/apps/LMX/.venv/lmx-dev/bin/python`.
[Project rules](../../../AGENT_RULES.md#full-builds-on-wsl)

Acceptance checks run on the machine's pinned TinyCC only. `--toolchain checked` selects the
separate GCC ASan/UBSan control and stays off the acceptance path ([the TinyCC transition
rule](../../../work_plan.md#wsl-tinycc-first-20261211), 11 December 2026). Ordinary runs pass no
profile flags — the wrapper supplies the pinned compiler and the profile itself.

| Script | What it does |
| --- | --- |
| `wsl_lock_check.sh [remove]` | Shows the WSL machine lock of `lmx_dev`; with `remove`, removes it only when its owner and every run are gone. |
| `wsl_draft_acceptance.sh` | Updates the clone with `git pull --ff-only` and uses the machine's pinned TinyCC for all ordinary cases and both P5 outputs. Use `--case NAME` for a short run or `--toolchain checked` for the separate GCC ASan/UBSan control. |
| `wsl_detached.sh SCRIPT LOG` | Starts a script detached inside WSL (`setsid nohup`) and waits for it, so the run survives the Windows side. |
| `wsl_case_counts.sh RUN...` | Cases and passed cases of a finished `verification-*` report. |
| `wsl_case_log.sh RUN CASE` | The ASan or UBSan error, the free site and the tail of one case's `execute.log`. |
| `wsl_prune_runs.sh` | Deletes `program` and `translated.c` of all but the newest three runs; reports and logs stay. A run leaves about 3 GB, and the WSL disk image (`ext4.vhdx`) does not shrink by itself. |

Set the single WSL TinyCC pin before running either scope. The full run adds
`--lowered base --lowered c_call_one_actual` to all ordinary cases. To run only a
lowered check, provide `--lowered NAME`. [Pin and commands](../../../lmx-dev/C99.md#wsl-pinned-tinycc)

## Recreate the source-check configuration

After removing generated `build/`, recreate `build/lmx_dev/config.json` from the WSL clone root before running `wsl_draft_acceptance.sh`. This Python-only command writes the configuration and starts no check, compiler, or LMX program. It refuses to overwrite an existing config and does not create a permit file:

```bash
cd /opt/apps/LMX
.venv/lmx-dev/bin/python -B - <<'PY'
from pathlib import Path
import json

root = Path.cwd().resolve()
if not (root / "lmx-dev/bootstrap/check_kernel_draft.py").is_file():
    raise SystemExit("run from the LMX clone root")
work = root / "build/lmx_dev"
config = {
    "version": 1,
    "runs": str(work / "runs"),
    "lock": str(work / "machine.lock.d"),
    "permit": str(work / "compiler-permit.json"),
    "busy_markers": [str(work / "docs-check.running"), str(work / "quiet.running")],
    # Values selected for the current WSL host; adjust for another machine.
    "memory_start_mb": 2500,
    "memory_floor_mb": 600,
    "bootstrapSourceChecks": {"enabled": True, "keepRuns": 3},
}
target = work / "config.json"
work.mkdir(parents=True, exist_ok=True)
with target.open("x", encoding="utf-8") as output:
    json.dump(config, output, ensure_ascii=False, indent=2)
    output.write("\n")
print(target)
PY
```

The 2500 MiB start threshold was chosen for this host's heavy runs; the 600 MiB floor came from the older W3 profile. Neither is a project-wide requirement or a measured optimum. `keepRuns=3` is the service default. `check_kernel_draft.py` explicitly keeps up to 60 of its own acceptance runs, so this setting does not cap that full acceptance run.

Start from PowerShell, with `$s` the folder of these scripts as a `/mnt/c/...` path:

```powershell
wsl.exe -d Ubuntu -- bash "$s/wsl_lock_check.sh"
$p = Start-Process -FilePath "wsl.exe" -ArgumentList @("-d","Ubuntu","--","bash","$s/wsl_detached.sh","$s/wsl_draft_acceptance.sh","/opt/apps/LMX/build/opus-runs/draft-acceptance-NAME.log") -WindowStyle Hidden -PassThru
```

Each finished run gets a row in [`lmx-dev/kernel-draft/VERIFICATION.md`](../../../lmx-dev/kernel-draft/VERIFICATION.md) with the commit,
the change, the count from the report (not from the log's `PASSED` lines), the run folder and the seconds.
