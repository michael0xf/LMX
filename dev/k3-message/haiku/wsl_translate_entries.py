"""wsl_translate_entries.py TREE CONFIG OUTDIR NAME=ENTRY

Translate one entry of one test file (NAME is the file stem under lmx-dev/kernel-3/tests) through the service's batch route
(tools/lmx_dev/runner.py, Runner.translate_batch), for the Linux LP64 target, and copy the output.c of the case into OUTDIR
as NAME.c. Writes OUTDIR/translate.json. Exit 0 only when the translation passed.
Used by wsl_run_00e0e9935.sh for the watchdog entry and the two orphan probes, which are not CASES of check_kernel_draft.py.
The same call as the Windows source-check relay (batch_net.py), with the Linux target."""
import json, os, shutil, sys
from pathlib import Path

tree, config, out, pair = sys.argv[1:5]
name, entry = pair.split("=", 1)
tree_path = Path(tree).resolve()
out_path = Path(out).resolve()
out_path.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(tree_path))
from tools.lmx_dev.runner import Runner

runner = Runner(tree_path, Path(config).resolve())
first_file = "lmx-dev/kernel-3/tests/%s.lm2" % name
case = "wsl_" + name
summary, receipts = runner.translate_batch(first_file, [(case, entry)], target={"data_model": "lp64", "target_os": "linux"},
                                           jobs=1, timeout=float(os.environ.get("BATCH_TIMEOUT", "1500")))
receipt = receipts.get(case) or {}
source = Path(summary.get("runDirectory", "")) / case / "output.c"
copied = None
if source.is_file():
    copied = out_path / (name + ".c")
    shutil.copyfile(source, copied)
row = {"entry": entry, "result": receipt.get("result"), "message": (receipt.get("message") or "")[:300],
       "output": str(copied) if copied else None, "bytes": copied.stat().st_size if copied else 0}
result = {"summary": {k: summary.get(k) for k in ("execution", "result", "message", "runDirectory", "durationSeconds", "exitCode")},
          "case": row}
(out_path / "translate.json").write_text(json.dumps(result, indent=1, default=str), encoding="utf-8")
print(name, row["result"], row["bytes"], "bytes", row["message"][:200], row["output"], flush=True)
sys.exit(0 if summary.get("result") == "passed" and copied else 1)
