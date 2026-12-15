#!/usr/bin/env python3
"""Prepare evidence for resuming this initial standalone frontend recovery.

No stage file or generated body is changed. Only successful, byte-matching
machine receipts permit reuse. The normal selected-component recipe regenerates
the remaining modules and then builds backend, libc and frontend; REUSE_BUNDLE
is deliberately absent. Run after the current stage job has stopped.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import shutil
import sys

from prepare_stage import inputs as package_inputs

ROOT = Path(__file__).resolve().parents[3]
RECOVERY = Path(__file__).resolve().parents[1] / "seed_recovery"
sys.path.insert(0, str(RECOVERY))
from seed_spelling import tokens


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def function(text: str, name: str) -> str:
    start = re.search(r"^fn: " + re.escape(name) + r" ", text, re.M)
    if start is None:
        raise ValueError("Recipe function is absent: " + name)
    end = re.search(r"^end: " + re.escape(name) + r"\s*$", text[start.end():], re.M)
    if end is None:
        raise ValueError("Recipe function must have an explicit end: " + name)
    return text[start.start():start.end() + end.end()]


def recipe(text: str) -> tuple[list[str], dict, list[str]]:
    body = function(text, "bld_p0_l2_selected")
    selectors = list(re.finditer(r'^    if: bld_p0_part_selected\(only, "([a-z0-9_]+)"\) != 0$', body, re.M))
    order = [m[1] for m in selectors]
    if len(order) != 21 or len(set(order)) != len(order):
        raise ValueError("Review the changed frontend selector inventory before resuming")
    modules = {}
    for number, selected in enumerate(selectors):
        block = body[selected.end():selectors[number + 1].start() if number + 1 < len(selectors) else len(body)]
        calls = re.findall(r'bld_machine_module\(rec, previous_fe, src, base, out, res, "([a-z0-9_]+)", ([a-z_]+), ([0-9]+), 1\)', block)
        expected = ["lmx_language_words", "p0_parser"] if selected[1] == "p0_parser" else [selected[1]]
        if [c[0] for c in calls] != expected:
            raise ValueError("Review the changed component recipe: " + selected[1])
        for name, table, count in calls:
            rows = re.findall(r'\b' + table + r'\[([0-9]+)\] := "([a-zA-Z0-9_]+)"', body)
            if [int(i) for i, _ in rows] != list(range(int(count))):
                raise ValueError("Changed export table: " + table)
            modules[name] = [symbol for _, symbol in rows]
    before = body[:selectors[0].start()]
    abi = ["src/l1src/libc_abi.lm1"] + ["src/" + p for p in re.findall(r'decl_write\(txt_path\(src, "([^"]+)"\), [0-9]+\)', before)]
    if len(abi) != 12 or len(set(abi)) != 12 or "decl_write(libc_abi, 51)" not in before:
        raise ValueError("Review the changed 12-declaration invariant set")
    return order, modules, abi


def canonical_name(name: str) -> str:
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or str(path) != name or "\\" in name:
        raise ValueError("Unsafe canonical input path: " + name)
    return name


def check_joined_layout(joined: bytes, parts: list[dict]) -> dict:
    """Validate layout only; this never asserts that a translation succeeded."""
    offsets = [0, *[match.end() for match in re.finditer(b"\n", joined)]]
    def line_offset(number):
        if type(number) is not int or number < 1 or number > len(offsets):
            raise ValueError("Invalid joined source line number")
        return offsets[number - 1]
    layout = []
    for part in parts:
        first = part["first_joined_line"]
        content_start = line_offset(first)
        label_start = line_offset(first - 1)
        prelude = part.get("recovery_prelude")
        support_notes = [part.get(name, {}) for name in ("pointer_difference", "scalar_aliases")]
        recorded_lines = [line for note in support_notes for line in note.get("prelude_lines", [])]
        generated = part.get("generated_support", [])
        if prelude is None:
            if recorded_lines or generated:
                raise ValueError("A generated support prelude is missing from its part")
            group_start, prefix = label_start, b""
        else:
            lines = prelude["lines"]
            relative_paths = [canonical_name(item["relative_path"]) for item in generated]
            recorded_paths = [item["relative_path"] for note in support_notes
                              for item in note.get("support_files", [])]
            expected = ['predef: "' + name + '"' for name in relative_paths]
            if (not lines or lines != recorded_lines or lines != expected
                    or relative_paths != recorded_paths or len(set(relative_paths)) != len(relative_paths)
                    or any(not isinstance(line, str) or "\n" in line or "\r" in line for line in lines)):
                raise ValueError("Recovery prelude differs from its projection/generated_support records")
            group_start = line_offset(prelude["first_joined_line"])
            if prelude["first_joined_line"] + len(lines) != first - 1:
                raise ValueError("Recovery prelude is not immediately before its source label")
            prefix = ("\n".join(lines) + "\n").encode("utf-8")
        if joined[group_start:label_start] != prefix:
            raise ValueError("Actual recovery prelude bytes differ from the receipt")
        label = ("# Recovery part: " + part["source"] + "\n").encode("utf-8")
        if joined[label_start:content_start] != label:
            raise ValueError("Joined source label differs from the receipt")
        layout.append((group_start, content_start, part))
    if not layout or layout[0][0] != 0:
        raise ValueError("Unrecorded bytes precede the first joined source group")
    for i, (group_start, content_start, part) in enumerate(layout):
        end = layout[i + 1][0] if i + 1 < len(layout) else len(joined)
        if not group_start < content_start <= end:
            raise ValueError("Joined source groups overlap or are out of order")
        content = joined[content_start:end]
        if not content.endswith(b"\n\n") or hashlib.sha256(content[:-2]).hexdigest() != part["selected_sha256"]:
            raise ValueError("Actual joined part differs from its recorded projection")
    return {"parts": len(layout), "preludes": sum("recovery_prelude" in p for p in parts),
            "body_hashes_preserved": True, "translation_success_checked": False}


def accept_machine(note: dict, stem: str, exports: list[str], stage: Path, producer: Path,
                   producer_hash: str, canonical: dict) -> tuple[list[Path], list[Path]]:
    if type(note.get("exit")) is not int or note["exit"] != 0 or note.get("status") not in (None, "SUCCEEDED"):
        raise ValueError("no completed exit=0 receipt")
    if note.get("producer") != str(producer) or note.get("producer_sha256") != producer_hash:
        raise ValueError("producer differs from the pinned recovery producer")
    if note.get("target") != "default" or note.get("cwd") != str(stage / "src") or note.get("exports") != exports:
        raise ValueError("target/cwd/export contract differs")
    expected_parts = [stage / "src/l2src" / (stem + ".lm2"), stage / "src/l2src/convert.lm2", stage / "src/l2src/primitive.lm2"]
    parts = note.get("parts", [])
    if [p.get("source") for p in parts] != [str(p) for p in expected_parts]:
        raise ValueError("source part order differs")
    supports = []
    for path, part in zip(expected_parts, parts):
        expected = canonical[str(path.relative_to(stage))]
        if part.get("canonical_source_sha256", part.get("source_sha256")) != expected or digest(path) != expected:
            raise ValueError("canonical input hash differs: " + str(path))
        for support in part.get("generated_support", []):
            target, artifact = Path(support["path"]), Path(support["artifact"])
            if target != stage / "src" / canonical_name(support["relative_path"]):
                raise ValueError("support file is outside its recorded stage path")
            if digest(target) != support["sha256"] or digest(artifact) != support["sha256"]:
                raise ValueError("generated support bytes changed")
            supports.extend((target, artifact))
    outputs = [stage / "src/l2src" / (stem + suffix) for suffix in (".h.lm1", ".lm1")]
    recorded = {entry["path"]: entry.get("sha256") for entry in note.get("outputs", [])}
    if set(recorded) != {str(p) for p in outputs}:
        raise ValueError("both exact module outputs were not recorded")
    for path in outputs:
        if not path.is_file() or digest(path) != recorded[str(path)]:
            raise ValueError("output/header hash differs: " + str(path))
    argv = note.get("argv", [])
    if len(argv) < 2:
        raise ValueError("producer command is missing")
    joined_path = Path(argv[-2])
    expected_argv = [str(producer), "--library", *[item for name in exports for item in ("--machine", name)],
                     "--header", str(outputs[0]), str(joined_path), str(outputs[1])]
    if argv != expected_argv or joined_path.name != "joined.lm2" or joined_path.parent.parent != stage / "recovery-logs":
        raise ValueError("not the exact explicit machine/header command")
    check_joined_layout(joined_path.read_bytes(), parts)
    supports.append(joined_path)
    return outputs, supports


def l1_dependencies(path: Path, stage: Path) -> list[Path]:
    stream = [t for t in tokens(path.read_bytes().decode("utf-8")) if t.kind not in ("space", "comment")]
    found = []
    for i in range(len(stream) - 2):
        if stream[i].text not in ("predef", "import") or stream[i + 1].text != ":":
            continue
        token = stream[i + 2]
        if token.kind != "string":
            raise ValueError("Nonliteral generated L1 dependency in " + str(path))
        name = json.loads(token.text)
        if not name.endswith(".lm1"):
            raise ValueError("Unexpected generated L1 dependency: " + name)
        if "/" not in name:
            target = path.parent / name
        elif name.startswith(("l1src/", "l2src/")):
            target = stage / "src" / name
        else:
            raise ValueError("Review relative generated L1 dependency: " + name)
        found.append(target)
    return found


def prepare(args) -> dict:
    stage, base, repo = args.stage.resolve(strict=True), args.base.resolve(strict=True), args.repo.resolve(strict=True)
    previous_fe = (args.previous_fe or stage / "producer/l2trans.exe").absolute()
    backend = previous_fe.with_name("l1trans.exe")
    tool = args.tool.absolute()
    for executable in (previous_fe, backend, tool):
        if not executable.is_file() or not os.access(executable, os.X_OK):
            raise ValueError("Missing executable: " + str(executable))
    if not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*", args.label) or (stage / args.label).exists():
        raise ValueError("The resumed build needs a new, simple label")
    out = args.out.resolve()
    if out.exists() or out.is_relative_to(stage):
        raise ValueError("Manifest output must be a new directory outside the stage")
    canonical_rows = package_inputs(base)
    original = json.loads((stage / "recovery-inputs.json").read_bytes())
    original = original if isinstance(original, list) else original["files"]
    original_rows = [(p["path"], p["sha256"]) for p in original]
    canonical = dict(canonical_rows)
    if len(dict(original_rows)) != len(original_rows) or dict(original_rows) != canonical:
        raise ValueError("Stage inventory differs from the current canonical package")
    inventory_order_equal = original_rows == canonical_rows
    pinned = {}
    def pin(path: Path, expected: str | None = None):
        path = path.absolute()
        actual = digest(path)
        if expected is not None and actual != expected:
            raise ValueError("Input bytes changed: " + str(path))
        if path in pinned and pinned[path] != actual:
            raise ValueError("Stage changed while preparing resume: " + str(path))
        pinned[path] = actual
    for name, expected in canonical_rows:
        pin(stage / canonical_name(name), expected)
    recipe_path = base / "tools/build.lm2"
    recipe_text = recipe_path.read_bytes().decode("utf-8")
    order, modules, abi_names = recipe(recipe_text)
    tool_receipt = tool.with_name("receipt.json")
    tool_note = json.loads(tool_receipt.read_bytes())
    if (tool_note.get("status") != "RECOVERY_DRIVER_BUILT"
            or "bld_frontend_selected" not in tool_note.get("driver_closure", {}).get("roots", [])):
        raise ValueError("The supplied driver has no successful selected-frontend build receipt")
    for projection in tool_note.get("projections", []):
        source = repo / projection["source"]
        expected = projection["source_sha256"]
        if source == recipe_path and "runtime_recipe" in tool_note:
            expected = tool_note["runtime_recipe"]["source_sha256"]
        pin(source, expected)
    artifacts = {Path(item["path"]): item["sha256"] for item in tool_note.get("artifacts", [])}
    if artifacts.get(tool) != digest(tool):
        raise ValueError("Driver executable differs from its successful build receipt")
    for path, expected in artifacts.items():
        pin(path, expected)
    pin(tool_receipt)
    initial_record = stage / args.initial_label / "record.txt"
    record_text = initial_record.read_text()
    abi = {}
    for name in abi_names:
        path = stage / name
        value = digest(path)
        if value + "  " + str(path) not in record_text.splitlines():
            raise ValueError("Declaration does not match the initial successful write: " + name)
        abi[path] = value
        pin(path, value)
    config_path = previous_fe.with_name("config.json")
    config = json.loads(config_path.read_bytes())
    producer = Path(config["producer"]).resolve(strict=True)
    producer_hash = digest(producer)
    logs = Path(config["log_root"]).resolve(strict=True)
    if logs != stage / "recovery-logs":
        raise ValueError("Recovery log root must belong to this stage")
    accepted, rejected = {}, []
    receipts = sorted(logs.glob("*/receipt.json"))
    for receipt_path in receipts:
        note = json.loads(receipt_path.read_bytes())
        sources = note.get("parts", [])
        stem = Path(sources[0].get("source", "")).stem if sources else ""
        if stem not in modules:
            continue
        try:
            artifacts, support = accept_machine(note, stem, modules[stem], stage, producer, producer_hash, canonical)
        except (ValueError, KeyError, OSError, IndexError) as exc:
            rejected.append({"receipt": str(receipt_path), "module": stem, "reason": str(exc)})
            continue
        accepted.setdefault(stem, {"receipt": receipt_path, "outputs": artifacts, "support": support})
    prefix = None
    if "p0_parser" in accepted:
        from primitive_profile import project
        source = stage / "src/l2src/primitive.lm2"
        target = stage / "src/l2src/lmx_primitive_profile.lm1"
        prefix_text, prefix_note = project(source.read_bytes().decode("utf-8"), str(source))
        prefix_hash = hashlib.sha256(prefix_text.encode("utf-8")).hexdigest()
        for path in receipts:
            item = json.loads(path.read_bytes())
            if (item.get("status") == "RECOVERY_PREFIX_REQUIRES_CANONICAL_COMPARISON"
                    and item.get("source") == str(source) and item.get("source_sha256") == digest(source)
                    and item.get("output") == str(target) and item.get("output_sha256") == prefix_hash
                    and target.is_file() and digest(target) == prefix_hash):
                prefix = {"receipt": path, "output": target, "status": item["status"]}
                break
        command = "$ " + " ".join(map(str, (previous_fe, "--primitive-profile", source, target)))
        blocks = record_text.split("\n$ ")
        success = any((block if block.startswith("$ ") else "$ " + block).splitlines()[0] == command
                      and re.search(r"^  kind 0 exit 0 log ", block, re.M) for block in blocks)
        if prefix is None or "lmx_language_words" not in accepted or not success:
            rejected.append({"module": "p0_parser", "reason": "primitive prefix/language_words dependency proof is incomplete"})
            accepted.pop("p0_parser")
    complete = [name for name in order if name in accepted]
    only = [name for name in order if name not in complete]
    if not only:
        raise ValueError("This helper is for a partial initial frontend; no unfinished frontend selector remains")
    selected_modules = set(only)
    if "p0_parser" in selected_modules:
        selected_modules.add("lmx_language_words")
    excluded = {stage / "src/l2src" / (name + suffix) for name in selected_modules for suffix in (".lm1", ".h.lm1")}
    if "p0_parser" in selected_modules:
        excluded.add(stage / "src/l2src/lmx_primitive_profile.lm1")
    pending, proof, support_targets = [], [], set()
    for name in complete + (["lmx_language_words"] if "p0_parser" in complete else []):
        item = accepted[name]
        pin(item["receipt"])
        for path in item["support"]:
            pin(path)
            support_targets.add(path)
        pending.extend(item["outputs"])
        proof.append({"module": name, "receipt": str(item["receipt"]), "outputs": [str(p) for p in item["outputs"]]})
    if "p0_parser" in complete:
        pin(prefix["receipt"])
        pending.append(prefix["output"])
    closure, regenerated_dependencies = set(), set()
    while pending:
        path = pending.pop()
        if path in excluded:
            regenerated_dependencies.add(str(path))
            continue
        if path in closure:
            continue
        if path.name.startswith("lmx_recovery_") and path not in support_targets:
            raise ValueError("Recovery L1 dependency lacks a matching generated_support receipt: " + str(path))
        pin(path)
        closure.add(path)
        pending.extend(l1_dependencies(path, stage))
    for path in (previous_fe, backend, producer, config_path, tool, initial_record,
                 recipe_path, stage / "recovery-inputs.json", base / "inputs.sha256", base / "inputs.list"):
        pin(path)
    # These small recovery inputs are an explicit superset; none is a generated
    # selected module. Pin reviewed helper templates as well as Python/contracts.
    for directory in (Path(__file__).parent, RECOVERY):
        for path in directory.iterdir():
            if path.is_file() and path.suffix in (".py", ".json", ".lm1", ".patch"):
                pin(path)
    cc = shutil.which(args.cc)
    if cc is None:
        raise ValueError("C compiler is missing: " + args.cc)
    pin(Path(cc))
    pin(Path(sys.executable))
    if excluded.intersection(pinned):
        raise ValueError("A selected partial output entered the reuse manifest")
    reuse_lines = []
    for path, checksum in sorted(pinned.items()):
        name = os.path.relpath(path, stage)
        if any(ord(c) < 32 for c in name):
            raise ValueError("Control character in manifest path")
        reuse_lines.append(f"{checksum}  {name}\n")
    abi_lines = [f"{value}  {path.relative_to(stage).as_posix()}\n" for path, value in abi.items()]
    argv = [str(tool), "build-frontend-part", str(repo), str(stage), str(base), str(previous_fe),
            args.label, ",".join(only), str(out / "reuse.sha256"), str(out / "abi.sha256")]
    for path, checksum in pinned.items():
        if digest(path) != checksum:
            raise ValueError("Input changed before manifests were written: " + str(path))
    out.mkdir(parents=True, exist_ok=False)
    (out / "reuse.sha256").write_text("".join(reuse_lines))
    (out / "abi.sha256").write_text("".join(abi_lines))
    (out / "only.txt").write_text(",".join(only) + "\n")
    note = {"status": "INITIAL_FRONTEND_RESUME_PREPARED", "stage": str(stage), "requires_quiescent_stage": True,
            "source_inventory_order_equal": inventory_order_equal,
            "source_inventory_match": "unique path-to-SHA equality and actual file bytes; ordering is not semantic",
            "ordered_selectors": order, "completed": complete, "selected": only, "completion_proof": proof,
            "rejected_receipts": rejected, "reuse_files": len(pinned), "abi_files": len(abi),
            "abi_after_regeneration": "The maintained recipe must verify these same 12 hashes again before backend/build continuation",
            "l1_closure": sorted(str(p) for p in closure), "regenerated_dependencies": sorted(regenerated_dependencies),
            "excluded_selected_outputs": sorted(str(p) for p in excluded), "reuse_bundle": None,
            "argv": argv, "cwd": str(stage / "work"), "env_overrides": {"LM_CC": cc, "L2_OS_TARGET": "default"},
            "primitive_prefix_requires_canonical_comparison": "p0_parser" in complete,
            "manifests": {p.name: digest(p) for p in (out / "reuse.sha256", out / "abi.sha256")}}
    (out / "receipt.json").write_text(json.dumps(note, indent=2) + "\n")
    command = "#!/bin/sh\nset -eu\nexport LM_CC=" + shlex.quote(cc) + "\nexport L2_OS_TARGET=default\ncd " + shlex.quote(note["cwd"]) + "\nexec " + shlex.join(argv) + "\n"
    (out / "resume.sh").write_text(command)
    (out / "resume.sh").chmod(0o755)
    return note


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT)
    parser.add_argument("--base", type=Path, default=ROOT / "selfbuild")
    parser.add_argument("--stage", type=Path, required=True)
    parser.add_argument("--tool", type=Path, required=True)
    parser.add_argument("--previous-fe", type=Path)
    parser.add_argument("--initial-label", required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cc", default=os.environ.get("LM_CC") or os.environ.get("CC") or "gcc")
    args = parser.parse_args()
    note = prepare(args)
    print(json.dumps({key: note[key] for key in ("status", "completed", "selected", "reuse_files", "abi_files")}, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as exc:
        print("prepare resume: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
