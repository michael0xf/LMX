"""Run an original codex control script on the direct Graph call (CODER-HELPER-CORPUS-MIGRATION-20261204-13).

    python3 -I -B hijack_posix.py SCRIPT GRAPH OUTPUT_DIR
    python3 -I -B hijack_posix.py --chain check_call_sources.py GRAPH OUTPUT_DIR

SCRIPT names one of dev/pointer_forms/codex/p2911/check_*.py. The driver imports scope_posix
first, so `from check_scope import observe` inside the original script binds the direct-call
observe; for check_system_check, which loads its own copy of check_scope by file, the driver
patches its SCOPE.observe the same way. The original main() then runs unchanged: the case lists,
the receipts and the pass/fail verdicts are the original file's own. Nothing of the codex kit is
modified; every derived file goes under OUTPUT_DIR.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parents[2] / "codex" / "p2911"

sys.path.insert(0, str(HERE))
import scope_posix  # noqa: E402,F401  -- registers the patched `check_scope` in sys.modules


def main():
    rest = sys.argv[1:]
    name = next(one for one in rest if not one.startswith("--"))
    flags = [one for one in rest if one.startswith("--")]
    spec = importlib.util.spec_from_file_location("ctl_" + Path(name).stem, KIT / name)
    if spec is None:
        raise SystemExit("no such control script: " + str(KIT / name))
    module = importlib.util.module_from_spec(spec)
    sys.argv = [str(KIT / name)] + flags + [one for one in rest if one != name]
    spec.loader.exec_module(module)
    if name == "check_system_check.py":
        module.SCOPE.observe = scope_posix.observe
    return module.main()


if __name__ == "__main__":
    raise SystemExit(main())
