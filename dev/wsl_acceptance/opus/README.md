# Opus: the WSL draft acceptance scripts

Scripts the lead used on 10 December 2026 to run the full acceptance of `lmx-dev/kernel-draft/` on the WSL clone `/opt/apps/LMX`
(full checks run on WSL only: [rule](../../../AGENT_RULES.md#full-builds-on-wsl)). They were kept in a session scratchpad and are
copied here so that the next session has them. Paths are those of this machine.
The service Python must already exist at `/opt/apps/LMX/.venv/lmx-dev/bin/python`.

| Script | What it does |
| --- | --- |
| `wsl_lock_check.sh [remove]` | Shows the WSL machine lock of `lmx_dev`; with `remove`, removes it only when its owner and every run are gone. |
| `wsl_draft_acceptance.sh` | `git pull --ff-only` in the clone, writes `build/lmx_dev/acceptance-source-config.json`, runs `lmx-dev/bootstrap/check_kernel_draft.py` (all cases, one program per case, ASan and UBSan on Linux). |
| `wsl_detached.sh SCRIPT LOG` | Starts a script detached inside WSL (`setsid nohup`) and waits for it, so the run survives the Windows side. |
| `wsl_case_counts.sh RUN...` | Cases and passed cases of a finished `verification-*` report. |
| `wsl_case_log.sh RUN CASE` | The ASan or UBSan error, the free site and the tail of one case's `execute.log`. |
| `wsl_prune_runs.sh` | Deletes `program` and `translated.c` of all but the newest three runs; reports and logs stay. A run leaves about 3 GB, and the WSL disk image (`ext4.vhdx`) does not shrink by itself. |

Start from PowerShell, with `$s` the folder of these scripts as a `/mnt/c/...` path:

```powershell
wsl.exe -d Ubuntu -- bash "$s/wsl_lock_check.sh"
$p = Start-Process -FilePath "wsl.exe" -ArgumentList @("-d","Ubuntu","--","bash","$s/wsl_detached.sh","$s/wsl_draft_acceptance.sh","/opt/apps/LMX/build/opus-runs/draft-acceptance-NAME.log") -WindowStyle Hidden -PassThru
```

Each finished run gets a row in [`lmx-dev/kernel-draft/VERIFICATION.md`](../../../lmx-dev/kernel-draft/VERIFICATION.md) with the commit,
the change, the count from the report (not from the log's `PASSED` lines), the run folder and the seconds.
