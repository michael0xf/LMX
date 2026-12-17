"""batch_net_t.py: batch_net.py with the target of the translation taken from the environment (LMX_TARGET_MODEL, default llp64; LMX_TARGET_OS, default win), so that one batch translation of several entries gives the C for another data model; run as LMX_TARGET_MODEL=lp64 LMX_TARGET_OS=linux python -u batch_net_t.py WT PFX OUT.json NAME=ENTRY ... (copy of the scratch script of S53L)."""
"""batch_net.py WT PFX OUT.json NAME=ENTRY ... : translate several entries of ONE closure in ONE lock capture and ONE analysis (the service's batch
route, Windows target llp64/win), jobs=1. NAME is the test file stem under lmx-dev/kernel-3/tests, ENTRY its entry. Waits 40 s while the lock is busy or
memory is short (the service refuses below memory_start_mb). Writes OUT.json: the summary and, per case, the result and the path of output.c.
keep_runs=None keeps the config's value (null = nothing pruned, so other agents' runs are never deleted)."""
import json, sys, time
from pathlib import Path
wt, pfx, out = sys.argv[1:4]
pairs = [a.split("=", 1) for a in sys.argv[4:]]
sys.path.insert(0, wt)
from tools.lmx_dev.runner import Runner
root = Path(wt).resolve()
runner = Runner(root, Path("C:/Nyasha_Planet/LMX/tools/lmx_dev/windows-source-check.config.json"))
first_file = "lmx-dev/kernel-3/tests/%s.lm2" % pairs[0][0]
cases = [("%s_%s" % (pfx, n), e) for n, e in pairs]
for attempt in range(1, 400):
    summary, receipts = runner.translate_batch(first_file, cases, target={"data_model": __import__("os").environ.get("LMX_TARGET_MODEL", "llp64"), "target_os": __import__("os").environ.get("LMX_TARGET_OS", "win")}, jobs=1, timeout=float(__import__("os").environ.get("BATCH_TIMEOUT", "300")))
    message = summary.get("message") or ""
    if summary.get("execution") == "unavailable" and ("Pipeline busy" in message or "memory" in message.lower() or "MiB" in message):
        print(f"attempt {attempt}: refused ({message[:90]}); waiting 40 s", flush=True); time.sleep(40); continue
    break
rows = {}
for case, entry in cases:
    r = receipts.get(case) or {}
    c = Path(summary.get("runDirectory", "")) / case / "output.c"
    rows[case] = {"entry": entry, "result": r.get("result"), "message": (r.get("message") or "")[:200], "output": str(c) if c.is_file() else None,
                  "bytes": c.stat().st_size if c.is_file() else 0}
json.dump({"summary": {k: summary.get(k) for k in ("execution", "result", "message", "runDirectory", "durationSeconds", "stale", "exitCode")}, "cases": rows},
          open(out, "w", encoding="utf-8"), indent=1, default=str)
print("batch:", summary.get("execution"), summary.get("result"), "seconds", summary.get("durationSeconds"), "stale", summary.get("stale"), "dir", summary.get("runDirectory"))
if summary.get("message"): print("message:", summary["message"][:300])
for case, v in rows.items(): print("  %-34s %-9s %9d bytes  %s" % (case, v["result"], v["bytes"], v["message"][:100]))
sys.exit(0 if summary.get("result") == "passed" else 1)
