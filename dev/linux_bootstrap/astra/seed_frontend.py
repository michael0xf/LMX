#!/usr/bin/env python3
"""Recorded, one-hop adapter from the current machine recipe to the frozen seed.

The adapter is deliberately not a general frontend. It accepts only the exact
machine-library protocol used by build.lm2 and refuses graph/program requests.
Its sibling config.json names the actual pinned producer and the recovery log.
After recovery the maintained frontend must build from the unmodified sources.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SOURCE = Path(__file__).resolve().parents[1] / "seed_recovery"
sys.path.insert(0, str(SOURCE))
from seed_spelling import normalize
from seed_target import select_os
from foreign_actuals import project as project_foreign_actuals
from frontend_foreign_actuals import project as project_frontend_foreign_actuals
from pointer_difference import (project as project_pointer_difference,
                                combine_projections,
                                materialize_support as materialize_pointer_support)
from scalar_aliases import (project as project_scalar_aliases,
                           materialize_support as materialize_scalar_support)
from dereference_actuals import project as project_dereference_actuals
from build_recovery_tool import file_states, run_recorded, write_receipt


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    config_path = Path(os.environ.get("LMX_RECOVERY_CONFIG", str(HERE / "seed_config.json")))
    config = json.loads(config_path.read_text())
    producer = Path(config["producer"]).resolve(strict=True)
    log_root = Path(config["log_root"]).resolve(strict=True)
    args = sys.argv[1:]
    if args and args[0] == "--primitive-profile":
        if len(args) != 3:
            raise ValueError("Recovery profile expects one input and one output")
        from primitive_profile import project
        source, target = Path(args[1]).resolve(strict=True), Path(args[2]).resolve()
        if source == target or (target.exists() and target.samefile(source)):
            raise ValueError("Profile output aliases its source")
        text, note = project(source.read_bytes().decode("utf-8"), str(source))
        target.write_bytes(text.encode("utf-8"))
        note["output"] = str(target)
        attempt = Path(tempfile.mkdtemp(prefix="primitive-profile-", dir=log_root))
        (attempt / "receipt.json").write_text(json.dumps(note, indent=2) + "\n")
        return 0
    if not args or args[0] != "--library":
        raise ValueError("Recovery adapter accepts only machine libraries and primitive-profile")
    options = [args[0]]
    at = 1
    names = []
    while at < len(args) and args[at] == "--machine":
        if at + 1 >= len(args):
            raise ValueError("Missing machine name")
        names.append(args[at + 1])
        options.extend(args[at:at + 2])
        at += 2
    if not names:
        raise ValueError("A recovery library needs explicit machine exports")
    outputs = []
    if at < len(args) and args[at] == "--header":
        if at + 1 >= len(args):
            raise ValueError("Missing header output")
        header = Path(args[at + 1]).resolve()
        outputs.append(header)
        options.extend(["--header", str(header)])
        at += 2
    if len(args) - at < 2 or any(x.startswith("--") for x in args[at:]):
        raise ValueError("Expected source parts followed by one output; unknown options are refused")
    parts = [Path(p).resolve(strict=True) for p in args[at:-1]]
    output = Path(args[-1]).resolve()
    outputs.append(output)
    if len(set(outputs)) != len(outputs):
        raise ValueError("Header and body outputs must be distinct")
    for target in outputs:
        if any(target == p or (target.exists() and target.samefile(p)) for p in parts):
            raise ValueError("Machine output aliases a source part")
    attempt = Path(tempfile.mkdtemp(prefix=parts[0].stem + "-", dir=log_root))
    note = {"scope": "single historical machine recovery hop", "status": "PREPARING", "producer": str(producer),
            "producer_sha256": digest(producer), "exports": names, "parts": [],
            "cwd": str(Path.cwd()), "target": "default", "config": str(config_path.absolute())}
    runner = Path(__file__).with_name("build_recovery_tool.py")
    helpers = [Path(__file__), runner, Path(__file__).with_name("seed_target.py"),
               *[SOURCE / name for name in ("seed_spelling.py", "foreign_actuals.py",
                  "foreign_actuals_contract.json", "frontend_foreign_actuals.py",
                  "frontend_foreign_actuals_inventory.json", "pointer_difference.py",
                  "pointer_difference_inventory.json", "lmx_recovery_char_ptrdiff.lm1",
                  "lmx_recovery_actual_ptrdiff.lm1", "scalar_aliases.py",
                  "scalar_aliases_inventory.json", "lmx_recovery_scalar_types.h.lm1",
                  "dereference_actuals.py", "dereference_actuals_inventory.json")]]
    note["sources_before"] = file_states([*parts, config_path, *helpers])
    log = attempt / "translate.log"
    def publish():
        write_receipt(attempt / "receipt.json", note)
    try:
        publish()
        joined = []
        generated_support = []
        dependent_inputs = []
        line = 1
        for part in parts:
            original = part.read_bytes().decode("utf-8")
            # These independently reviewed ranges all refer to original bytes.
            # Combining them before spelling normalization preserves each guard.
            _, foreign_note = project_foreign_actuals(original, part)
            _, frontend_note = project_frontend_foreign_actuals(original, part)
            _, difference_note = project_pointer_difference(original, part)
            _, scalar_note = project_scalar_aliases(original, part)
            _, dereference_note = project_dereference_actuals(original, part)
            received, combined_note = combine_projections(
                original, [foreign_note, frontend_note, difference_note, scalar_note, dereference_note])
            support = [*materialize_pointer_support(difference_note),
                       *materialize_scalar_support(scalar_note)]
            generated_support.extend(Path(item["path"]) for item in support)
            dependent_inputs.extend(Path(item["path"]) for item in dereference_note.get("target_sources", []))
            projected, projection = normalize(received, str(part))
            projection["canonical_source_sha256"] = hashlib.sha256(original.encode("utf-8")).hexdigest()
            if foreign_note:
                projection["foreign_actuals"] = foreign_note
            if frontend_note:
                projection["frontend_foreign_actuals"] = frontend_note
            if difference_note:
                projection["pointer_difference"] = difference_note
            if scalar_note:
                projection["scalar_aliases"] = scalar_note
            if dereference_note:
                projection["dereference_actuals"] = dereference_note
            if support:
                projection["generated_support"] = support
            if combined_note["changes"]:
                projection["combined_projections"] = combined_note
            projected, selections = select_os(projected, "default")
            prelude_lines = [directive for support_note in (difference_note, scalar_note)
                             for directive in support_note.get("prelude_lines", [])]
            prelude = "".join(directive + "\n" for directive in prelude_lines)
            if prelude_lines:
                projection["recovery_prelude"] = {"first_joined_line": line, "lines": prelude_lines}
            projection.update(os_selection=selections,
                              selected_sha256=hashlib.sha256(projected.encode()).hexdigest(),
                              first_joined_line=line + len(prelude_lines) + 1)
            note["parts"].append(projection)
            chunk = prelude + "# Recovery part: " + str(part) + "\n" + projected + "\n\n"
            joined.append(chunk)
            line += chunk.count("\n")
        source = attempt / "joined.lm2"
        source.write_bytes("".join(joined).encode("utf-8"))
        command = [str(producer), *options, str(source), str(output)]
        env = os.environ.copy()
        env["L2_OS_TARGET"] = "default"
        code = run_recorded(command, cwd=Path.cwd(), env=env, log=log, note=note,
                            publish=publish, inputs=[*parts, source, config_path, *helpers,
                                                     *generated_support, *dependent_inputs], outputs=outputs,
                            kill_leaf_on_parent_death=True)
        sys.stdout.write(log.read_text(errors="replace"))
        return code
    except BaseException as exc:
        if note["status"] == "PREPARING":
            note.update(status="INTERRUPTED" if isinstance(exc, KeyboardInterrupt) else "PREPARATION_ERROR",
                        error_type=type(exc).__name__, error=str(exc))
        raise
    finally:
        note["outputs"] = file_states(outputs)
        note["sources_after"] = file_states([*parts, config_path, *helpers])
        publish()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt as exc:
        signum = getattr(exc, "signum", signal.SIGINT)
        print("recovery frontend: " + str(exc), file=sys.stderr)
        raise SystemExit(128 + signum)
    except subprocess.TimeoutExpired as exc:
        print("recovery frontend: " + str(exc), file=sys.stderr)
        raise SystemExit(124)
    except (OSError, ValueError, KeyError) as exc:
        print("recovery frontend: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
