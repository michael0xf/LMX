#!/usr/bin/env python3
"""Package an explicitly accepted normal LMX tuple; never recover or build it.

`plan` reads the named generation, follows its local C/L1 dependencies and
checks the normal builder's records. `assemble` requires a separate acceptance
receipt for that exact plan. Neither command invokes a compiler or executable.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import stat
import struct
import sys


TARGET = {"os": "linux", "arch": "x86_64"}
PLAN_FORMAT = "lmx-c-kit-plan-1"
ACCEPTANCE_FORMAT = "lmx-c-kit-acceptance-1"
SHA = r"[0-9a-f]{64}"
LAUNCH = b"0 entry 0 --\n"
ROOT_NAMES = ("stage", "frontend", "runtime", "tool")
GRAPH_EXPORTS = {
    "lmx_clock": ("lmx_clock_now", "lmx_clock_ticks", "lmx_clock_since",
                  "lmx_clock_word", "lmx_clock_half", "lmx_deadline_passed", "lmx_deadline_wait"),
    "lmx_process_deadline": ("lmx_process_deadline_arm", "lmx_process_deadline_disarm",
                             "lmx_process_deadline_body"),
    "lmx_schedule": ("lmx_schedule_init", "lmx_schedule_wait", "lmx_schedule_tick", "lmx_schedule_state"),
}
CHECK_FILES = ("check.py", "check_inputs/smoke.lm2", "check_inputs/smoke_main.c",
               "check_inputs/README.md")
CHECK_PROFILES = ("convert.lm2", "primitive.lm2")
RECORDS = {
    "frontend": ("frontend", "record.txt"),
    "frontend-link": ("frontend", "link-record.txt"),
    "frontend-headers": ("frontend", "headers/record.txt"),
    "runtime": ("runtime", "record.txt"),
    "runtime-headers": ("runtime", "headers/record.txt"),
    "tool": ("tool", "record.txt"),
}
HOOKS = [
    "-Dmain=l2_generated_main",
    "-Dlmx_root_launch=l2_driver_root_launch",
    "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped",
    "-Dlmx_merge_owned=l2_driver_merge_owned",
    "-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned",
    "-Dlmx_merge_used_owned=l2_driver_merge_used_owned",
    "-Dlmx_service_post=l2_driver_service_post",
]
POSIX = ["-D_POSIX_C_SOURCE=200809L", "-D_DEFAULT_SOURCE", "-pthread"]
WARNINGS = [
    "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
    "-Werror=implicit-int", "-Werror=incompatible-pointer-types",
    "-Werror=discarded-qualifiers",
]
GC = ["--param", "ggc-min-heapsize=16384", "--param", "ggc-min-expand=20"]


class AssemblyError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise AssemblyError(message)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def json_read(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream, object_pairs_hook=no_duplicates)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def relative(value):
    require(isinstance(value, str) and value, "empty relative path")
    require(not any(ord(c) < 32 for c in value), "control character in path")
    require("\\" not in value and ":" not in value, "non-POSIX relative path: " + value)
    require(all(p not in ("", ".", "..") for p in value.split("/")), "absolute/traversal path: " + value)
    return value


def absolute(value, directory=False):
    require(isinstance(value, str) and value and Path(value).is_absolute(), "input paths must be absolute: " + repr(value))
    require(not any(ord(c) < 32 for c in value), "control character in input path")
    path = Path(value)
    require(".." not in path.parts, "input path contains traversal: " + value)
    for part in (path,) + tuple(path.parents):
        require(not part.is_symlink(), "symlink input or parent: " + str(part))
    mode = path.stat().st_mode
    require(stat.S_ISDIR(mode) if directory else stat.S_ISREG(mode), "input has wrong file type: " + value)
    return path


def file_ref(path):
    path = absolute(str(path))
    return {"path": str(path), "sha256": digest(path)}


def checked_ref(value):
    require(isinstance(value, dict) and set(value) == {"path", "sha256"}, "file reference needs exactly path and sha256")
    require(isinstance(value["sha256"], str) and re.fullmatch(SHA, value["sha256"]), "invalid file reference SHA-256")
    path = absolute(value["path"])
    require(digest(path) == value["sha256"], "changed input: " + str(path))
    return path


def record_read(path):
    """Read bld_step_t's unquoted record without pretending it is argv JSON.

    File rows have an unambiguous fixed hash prefix, so spaces in paths survive.
    Raw `$` lines are retained as evidence; their words are never shell-split.
    """
    path = absolute(str(path))
    steps, notes, current = [], {}, None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        if line.startswith("$ "):
            current = {"command": line[2:], "in": {}, "out": {}, "line": number}
            steps.append(current)
            continue
        match = re.fullmatch("(" + SHA + r")  (.+)", line)
        if match:
            notes[match[2]] = match[1]
            continue
        match = re.fullmatch(r"  (in|out|log) (" + SHA + r") (.+)", line)
        if match and current is not None:
            if match[1] == "log":
                require("log" not in current, "duplicate step log in " + str(path))
                current["log"] = {"path": match[3], "sha256": match[2]}
            else:
                require(match[3] not in current[match[1]], "duplicate step file row in " + str(path))
                current[match[1]][match[3]] = match[2]
            continue
        match = re.fullmatch(r"  kind (\d+) exit (-?\d+) log (.+)", line)
        if match and current is not None:
            require("result" not in current, "duplicate step result in " + str(path))
            current["result"] = [int(match[1]), int(match[2])]
            current["log_path"] = match[3]
            continue
        match = re.fullmatch(r"  exe (" + SHA + ")", line)
        if match and current is not None:
            require("exe" not in current, "duplicate step executable hash in " + str(path))
            current["exe"] = match[1]
            continue
        raise AssemblyError("not a complete normal record: " + str(path) + ":" + str(number) + ": " + line[:160])
    require(steps, "record has no steps: " + str(path))
    for step in steps:
        require(step.get("result") == [0, 0], "failed/incomplete step: " + str(path) + ":" + str(step["line"]))
        require("exe" in step and "log" in step and step["log"]["path"] == step["log_path"], "missing step evidence: " + str(path))
        checked_ref(step["log"])
    return {"file": file_ref(path), "steps": steps, "notes": notes}


def recorded(records, path, sha):
    name = str(path)
    return any(rec["notes"].get(name) == sha or any(s[k].get(name) == sha for s in rec["steps"] for k in ("in", "out")) for rec in records.values())


def producing_step(record, path, sha):
    matches = [s for s in record["steps"] if s["out"].get(str(path)) == sha]
    require(len(matches) == 1, "expected one recorded producer: " + str(path))
    return matches[0]


def graph_translation_step(record, src, stem):
    """Identify this exact normal graph translation, including unchanged G2 bytes.

    bld_step_t records an existing unchanged output as `in`, not `out`.
    Such a row proves regeneration only together with this complete command
    suffix and its actual raw source/table inputs, never as an arbitrary read.
    Other C/object producers continue to require producing_step's `out` row.
    """
    require(stem in GRAPH_EXPORTS, "unsupported normal graph module: " + stem)
    output = src / "l2src" / (stem + ".lm1")
    output_ref = file_ref(output)
    inputs = [src / "l2src" / (stem + ".lm2"),
              src / "l2src/convert.lm2", src / "l2src/primitive.lm2"]
    input_refs = {str(path): file_ref(path)["sha256"] for path in inputs}
    arguments = ["0", "entry", "0", "--", "--graph", "--library"]
    for name in GRAPH_EXPORTS[stem]:
        arguments.extend(("--machine", name))
    arguments.extend(str(path) for path in inputs)
    arguments.append(str(output))
    suffix = " " + " ".join(arguments)
    matches = [step for step in record["steps"]
               if step.get("result") == [0, 0]
               and step["command"].endswith(suffix)
               and all(step["in"].get(name) == sha for name, sha in input_refs.items())
               and step["out"].get(str(output), step["in"].get(str(output))) == output_ref["sha256"]]
    require(len(matches) == 1, "expected one exact recorded graph translation: " + str(output))
    command_evidence(matches[0], arguments)
    return matches[0]


def normal_input_evidence(records, path, sha):
    """Identify an actual successful normal consumer of a raw check profile.

    A loose hash note or an output row does not prove that this version of a
    maintained table was an input to the generation being packaged.
    """
    for name, record in records.items():
        for step in record["steps"]:
            if step["in"].get(str(path)) == sha and step.get("result") == [0, 0]:
                return {"record": name, "step_line": step["line"],
                        "executable_sha256": step["exe"], "log": step["log"]}
    raise AssemblyError("raw check profile was not consumed by a successful normal step: " + str(path))


def add_check_payload(scripts, src, records, add):
    """Pin the separate check runner and the exact stage profiles it reads."""
    for name in CHECK_FILES:
        add(name, scripts / name)
    profiles = {}
    for name in CHECK_PROFILES:
        path = src / "l2src" / name
        ref = file_ref(path)
        evidence = normal_input_evidence(records, path, ref["sha256"])
        target = "check_inputs/" + name
        add(target, path)
        profiles[target] = {"source": ref, "consumed_by": evidence}
    return {"runner": "check.py", "fixture_files": list(CHECK_FILES[1:]),
            "profiles": profiles, "compiled_or_run_by_assembler": False}


def elf(path, executable):
    with path.open("rb") as stream:
        header = stream.read(64)
    require(len(header) == 64 and header[:7] == b"\x7fELF\x02\x01\x01", "not a Linux/x86_64 ELF input: " + str(path))
    kind, machine, version = struct.unpack_from("<HHI", header, 16)
    require(machine == 62 and version == 1 and kind in ((2, 3) if executable else (1,)), "wrong ELF input kind: " + str(path))
    require(not executable or os.access(path, os.X_OK), "normal tuple executable is not executable: " + str(path))


def c_directives(path):
    """Conservative literal-include closure, including conditional branches.

    A small lexer drops comments but preserves quoted text and newlines; it is
    not a preprocessor. Computed includes and include_next are refused.
    """
    text = path.read_text(encoding="utf-8").replace("\\\n", "")
    token = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)
    text = token.sub(lambda m: "".join("\n" if c == "\n" else " " for c in m[0]) if m[0].startswith(("/*", "//")) else m[0], text)
    local, system = [], []
    for match in re.finditer(r"(?m)^\s*#\s*(include\w*|import|embed)\b([^\n]*)", text):
        require(match[1] == "include", "unsupported include directive in " + str(path))
        item = match[2].strip()
        if re.fullmatch(r'"[^"\\]+"', item):
            local.append(relative(item[1:-1]))
        elif re.fullmatch(r"<[^<>]+>", item):
            system.append(relative(item[1:-1]))
        else:
            raise AssemblyError("nonliteral include in " + str(path) + ": " + item)
    return local, system


def c_closure(sources, headers):
    visited, systems, pending = {}, set(), list(sources)
    while pending:
        path = pending.pop()
        local, system = c_directives(path)
        systems.update(system)
        for name in local:
            nearby = path.parent / name
            # Ordinary quotes first inspect the including file's directory.
            # That route is accepted only inside this stage's generated root.
            if nearby.exists():
                require(headers in nearby.parents, "local include escapes the generated-header root: " + str(nearby))
                selected = nearby
            else:
                selected = headers / name
            selected = absolute(str(selected))
            require(headers in selected.parents, "include escapes the generated-header root")
            rel = selected.relative_to(headers).as_posix()
            relative(rel)
            require(rel.endswith(".lm1.h"), "expected a generated L1 C header: " + rel)
            if rel not in visited:
                visited[rel] = selected
                pending.append(selected)
    return visited, sorted(systems)


def l1_closure(roots, source_root):
    visited, pending = dict(roots), list(roots.values())
    while pending:
        path = pending.pop()
        for line in path.read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\s*(predef|import):", line):
                continue
            match = re.fullmatch(r'\s*(?:predef|import):\s*"([^"\\]+)"\s*(?:#.*)?', line)
            require(match is not None, "nonliteral or multiple L1 import in " + str(path) + ": " + line[:160])
            name = relative(match[1])
            require(name.endswith(".lm1"), "L1 closure depends on a non-L1 file: " + name)
            if "/" not in name and source_root in path.parents:
                selected = path.parent / name
            else:
                selected = source_root / name
            selected = absolute(str(selected))
            require(source_root in selected.parents, "L1 import escapes the explicit stage")
            rel = selected.relative_to(source_root).as_posix()
            target = "l1/" + relative(rel)
            if target not in visited:
                visited[target] = selected
                pending.append(selected)
    return visited


def flags(opt, hooks=False, observe=0):
    result = ["-pipe", "-std=c99", "-H"] + POSIX + opt + ["-DLMX_OBSERVE_WALK=" + str(observe)] + WARNINGS
    return result + ["-I", "@KIT@/headers"] + GC + (HOOKS if hooks else [])


def manifest_recipe():
    steps = []

    def compile_unit(name, source, output, cflags):
        steps.append({"name": name, "argv": ["@CC@"] + cflags + ["-c", "@KIT@/c/" + source, "-o", "@OUT@/" + output], "outputs": [output]})

    def link(name, inputs, output, strip=False):
        steps.append({"name": name, "argv": ["@CC@"] + ["@OUT@/" + p for p in inputs] + ["-pthread"] + (["-Wl,--strip-debug"] if strip else []) + ["-o", "@OUT@/" + output], "outputs": [output]})

    # bld_backend's one GCC compile+link is split into equivalent driver steps.
    backend_flags = ["-pipe", "-std=c99", "-O0"] + WARNINGS + GC + ["-I", "@KIT@/headers"] + POSIX
    compile_unit("backend-object", "backend.c", "obj/backend.o", backend_flags)
    link("backend-link", ["obj/backend.o"], "frontend/l1trans.exe")
    compile_unit("libc-object", "l2_libc.c", "frontend/l2_libc.o", flags(["-O2", "-fstrict-aliasing"]))
    compile_unit("runtime-object", "driver.c", "runtime/driver.o", flags(["-O2", "-fstrict-aliasing"]))
    compile_unit("runtime-observe-object", "driver.c", "runtime/driver-observe.o", flags(["-O2", "-fstrict-aliasing"], observe=1))
    compile_unit("frontend-object", "l2trans.c", "obj/l2trans.o", flags(["-O2", "-fno-strict-aliasing"], hooks=True))
    link("frontend-link", ["obj/l2trans.o", "runtime/driver.o", "frontend/l2_libc.o"], "frontend/l2trans.exe", strip=True)
    compile_unit("tool-object", "lmxtool.c", "obj/lmxtool.o", flags(["-O0"], hooks=True))
    link("tool-link", ["obj/lmxtool.o", "runtime/driver.o", "frontend/l2_libc.o"], "tool/lmxtool-tool.exe", strip=True)
    return {
        "format": "lmx-c-kit-1", "target": TARGET,
        "sources": ["c/" + p for p in ("backend.c", "l2_libc.c", "driver.c", "l2trans.c", "lmxtool.c")],
        "header_roots": ["headers"],
        "copies": [{"source": "data/launch.txt", "target": "frontend/launch.txt"}],
        "steps": steps,
        "executables": ["frontend/l1trans.exe", "frontend/l2trans.exe", "tool/lmxtool-tool.exe"],
    }


def command_evidence(step, arguments):
    # bld_note does not quote argv, so never parse its whitespace. The recipe
    # already supplies the exact ordered arguments; compare that whole suffix.
    suffix = " " + " ".join(str(a) for a in arguments)
    require(step["command"].endswith(suffix), "recorded command differs from the supported normal recipe at line " + str(step["line"]))
    executable = step["command"][:-len(suffix)]
    require(executable.startswith("/") and "\0" not in executable, "recorded executable path is not absolute")


def make_plan(roots, license_path, recipe_path):
    roots = {name: absolute(roots[name], directory=True) for name in ROOT_NAMES}
    headers = absolute(str(roots["stage"] / "headers"), directory=True)
    src = absolute(str(roots["stage"] / "src"), directory=True)
    records = {name: record_read(roots[root] / rel) for name, (root, rel) in RECORDS.items()}
    payload = {}

    def add(target, path, recorded_input=False):
        relative(target)
        ref = file_ref(path)
        require(target not in payload or payload[target]["sha256"] == ref["sha256"], "payload name collision: " + target)
        if recorded_input:
            require(recorded(records, path, ref["sha256"]), "input hash absent from normal records: " + str(path))
        # Identical logs (in particular empty logs) share one content-addressed
        # payload file; the original records still retain every source path.
        payload.setdefault(target, ref)
        return ref

    unit_specs = {
        "backend": (roots["frontend"] / "backend.c", roots["frontend"] / "backend-source.lm1", "frontend"),
        "libc": (roots["frontend"] / "l2_libc.c", src / "l2src/l2_libc.lm1", "frontend"),
        "runtime": (roots["runtime"] / "driver.c", src / "l2_eternal_driver.lm1", "runtime"),
        "frontend": (roots["frontend"] / "l2trans.c", roots["frontend"] / "l2trans.lm1", "frontend-link"),
        "tool": (roots["tool"] / "lmxtool.c", roots["tool"] / "lmxtool.lm1", "tool"),
    }
    l1_roots, units = {}, {}
    for role, (cfile, lm1, record_name) in unit_specs.items():
        cref = add("c/" + cfile.name, cfile, True)
        lref = file_ref(lm1)
        produced = producing_step(records[record_name], cfile, cref["sha256"])
        require(produced["in"].get(str(lm1)) == lref["sha256"], "C producer did not read the selected L1: " + role)
        command_evidence(produced, [lm1, cfile])
        target = "l1/" + lm1.relative_to(src).as_posix() if src in lm1.parents else "l1/roots/" + role + ".lm1"
        l1_roots[target] = lm1
        units[role] = cref

    c_headers, system_headers = c_closure([Path(r["path"]) for r in units.values()], headers)
    require(c_headers, "generated C has no generated header closure")
    for rel, path in c_headers.items():
        add("headers/" + rel, path, True)
        abi_rel = rel[:-len(".lm1.h")] + ".h.lm1"
        abi = src / abi_rel
        abi_ref = file_ref(abi)
        # Regenerating an identical header leaves an `in` row and no `out`
        # row: bld_step_t only reports output files whose bytes changed.
        translated = [s for r in records.values() for s in r["steps"] if (s["out"].get(str(path)) or s["in"].get(str(path))) == payload["headers/" + rel]["sha256"] and s["in"].get(str(abi)) == abi_ref["sha256"] and s["command"].endswith(" " + str(abi) + " " + str(path))]
        require(translated, "header is not a recorded translation of its current L1 ABI: " + rel)
        l1_roots["l1/" + abi_rel] = abi
    for target, path in l1_closure(l1_roots, src).items():
        add(target, path, True)

    for stem in GRAPH_EXPORTS:
        graph_translation_step(records["runtime"], src, stem)

    artifact_specs = {
        "backend": (roots["frontend"] / "l1trans.exe", "frontend", True, "backend"),
        "libc": (roots["frontend"] / "l2_libc.o", "frontend", False, "libc"),
        "runtime": (roots["runtime"] / "driver.o", "runtime", False, "runtime"),
        "runtime-observe": (roots["runtime"] / "driver-observe.o", "runtime", False, "runtime"),
        "frontend-object": (roots["frontend"] / "l2trans.o", "frontend-link", False, "frontend"),
        "tool-object": (roots["tool"] / "lmxtool.o", "tool", False, "tool"),
    }
    artifacts = {}
    for role, (path, record_name, executable, unit) in artifact_specs.items():
        ref = file_ref(path)
        elf(path, executable)
        step = producing_step(records[record_name], path, ref["sha256"])
        require(step["in"].get(units[unit]["path"]) == units[unit]["sha256"], "compiled artifact did not use the selected C: " + role)
        if role == "backend":
            actual_flags = ["-pipe", "-std=c99", "-O0"] + WARNINGS + GC + ["-I", str(headers)]
            arguments = actual_flags + [units[unit]["path"], "-o", str(path)] + POSIX + ["-pthread"]
        else:
            opt = ["-O0"] if role == "tool-object" else ["-O2", "-fno-strict-aliasing" if role == "frontend-object" else "-fstrict-aliasing"]
            actual_flags = [a.replace("@KIT@/headers", str(headers)) for a in flags(opt, hooks=role in ("frontend-object", "tool-object"), observe=int(role == "runtime-observe"))]
            arguments = actual_flags + ["-c", units[unit]["path"], "-o", str(path)]
        command_evidence(step, arguments)
        artifacts[role] = ref

    for role, filename, recname, objrole in (("frontend", "l2trans-host.exe", "frontend-link", "frontend-object"), ("tool", "lmxtool-tool.exe", "tool", "tool-object")):
        path = roots[role] / filename
        ref = file_ref(path)
        elf(path, True)
        step = producing_step(records[recname], path, ref["sha256"])
        for dependency in (objrole, "runtime"):
            dep = artifacts[dependency]
            require(step["in"].get(dep["path"]) == dep["sha256"], "linked artifact used a different " + dependency + ": " + role)
        # bld_program_k links libc beside previous_fe. It may be a different
        # pathname, but it must be byte-identical to the libc being packaged.
        libcs = {name: sha for name, sha in step["in"].items() if Path(name).name == "l2_libc.o"}
        require(len(libcs) == 1 and next(iter(libcs.values())) == artifacts["libc"]["sha256"], "linked libc differs from the selected source bundle: " + role)
        command_evidence(step, [artifacts[objrole]["path"], artifacts["runtime"]["path"], next(iter(libcs)), "-pthread", "-Wl,--strip-debug", "-o", str(path)])
        artifacts[role] = ref

    frontend = roots["frontend"] / "l2trans.exe"
    frontend_ref = file_ref(frontend)
    elf(frontend, True)
    require(frontend_ref["sha256"] == artifacts["frontend"]["sha256"], "hosted frontend promotion changed bytes")
    require(recorded(records, frontend, frontend_ref["sha256"]), "promoted frontend absent from normal records")
    artifacts["frontend-host-image"] = artifacts["frontend"]
    artifacts["frontend"] = frontend_ref
    launch = roots["frontend"] / "launch.txt"
    require(absolute(str(launch)).read_bytes() == LAUNCH, "hosted frontend launch.txt has the wrong bytes")
    add("data/launch.txt", launch, True)
    add("LICENSE", absolute(license_path))
    recipe_ref = add("provenance/build-recipe.lm2", absolute(recipe_path))
    staged_recipe = src.parent / "tools/build.lm2"
    require(file_ref(staged_recipe)["sha256"] == recipe_ref["sha256"] and recorded({"tool": records["tool"]}, staged_recipe, recipe_ref["sha256"]), "recipe differs from the staged source that built the normal tool")
    add("provenance/host-methods.lm2", src.parent / "tools/lmxtool_methods.lm2", True)
    scripts = Path(__file__).absolute().parent
    for name in ("build.py", "SPEC.md", "assemble.py", "ASSEMBLY.md"):
        add(name, scripts / name)
    new_host_check = add_check_payload(scripts, src, records, add)
    for name, rec in records.items():
        add("provenance/records/" + name + ".txt", Path(rec["file"]["path"]))
        for step in rec["steps"]:
            add("provenance/logs/" + step["log"]["sha256"] + ".log", Path(step["log"]["path"]))

    return {
        "format": PLAN_FORMAT, "target": TARGET, "status": "awaiting-acceptance",
        "roots": {name: str(path) for name, path in roots.items()},
        "license": str(absolute(license_path)), "recipe": str(absolute(recipe_path)),
        "payload": payload, "artifacts": artifacts,
        "new_host_check": new_host_check,
        "system_headers": system_headers,
        "records": {name: {"file": rec["file"], "steps": len(rec["steps"])} for name, rec in records.items()},
        "manifest_recipe": manifest_recipe(),
        "limits": "A complete recorded build is not semantic acceptance. This plan requires a separate receipt for the exact hosted frontend and tool. Original binaries/objects are evidence only and will not be copied.",
    }


def acceptance_read(path, plan_path, plan):
    path = absolute(str(path))
    value = json_read(path)
    require(isinstance(value, dict) and set(value) == {"format", "status", "target", "plan_sha256", "checks"}, "acceptance has missing or unknown fields")
    require(value["format"] == ACCEPTANCE_FORMAT and value["status"] == "passed" and value["target"] == TARGET, "normal tuple acceptance is not passed for this target")
    require(value["plan_sha256"] == digest(plan_path), "acceptance names a different plan")
    require(isinstance(value["checks"], list) and value["checks"], "acceptance must contain actual command checks")
    covered, evidence, names = set(), {}, set()
    for check in value["checks"]:
        require(isinstance(check, dict) and set(check) == {"name", "role", "argv", "cwd", "exit_code", "stdout", "stderr"}, "acceptance check has missing or unknown fields")
        name, role = check["name"], check["role"]
        require(isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", name) and name not in names, "invalid/duplicate acceptance check name")
        names.add(name)
        require(role in ("frontend", "tool"), "acceptance role must identify frontend or tool")
        argv = check["argv"]
        require(isinstance(argv, list) and len(argv) >= 6 and all(isinstance(a, str) and "\0" not in a for a in argv), "invalid acceptance argv")
        require(argv[0] == plan["artifacts"][role]["path"] and argv[1:5] == ["0", "entry", "0", "--"], "acceptance did not invoke the selected normal hosted image")
        require(type(check["exit_code"]) is int and check["exit_code"] == 0, "acceptance check did not pass")
        require(isinstance(check["cwd"], str) and Path(check["cwd"]).is_absolute(), "acceptance needs its actual absolute working directory")
        for channel in ("stdout", "stderr"):
            log = checked_ref(check[channel])
            evidence["provenance/acceptance-logs/" + name + "." + channel + ".log"] = file_ref(log)
        covered.add(role)
    require(covered == {"frontend", "tool"}, "acceptance must cover the actual hosted frontend and tool")
    return value, evidence


def output_path(requested):
    path = Path(requested).absolute()
    require(".." not in path.parts, "output path contains traversal: " + str(path))
    for parent in (path,) + tuple(path.parents):
        require(not parent.is_symlink(), "output has a symlink parent")
    return path


def separate_output(requested, inputs):
    path = output_path(requested)
    for source in inputs:
        source = Path(source)
        require(path != source and path not in source.parents and source not in path.parents, "output overlaps an input: " + str(source))
    require(not path.exists() or path.is_dir() and not any(path.iterdir()), "output must be new or empty")
    return path


def assemble(plan_path, acceptance_path, requested):
    plan_path = absolute(str(plan_path))
    plan = json_read(plan_path)
    require(isinstance(plan, dict) and plan.get("format") == PLAN_FORMAT and plan.get("status") == "awaiting-acceptance", "not an assembler plan")
    # Recompute all closure and normal-recipe checks, not just the saved hashes.
    fresh = make_plan(plan["roots"], plan["license"], plan["recipe"])
    require(fresh == plan, "plan no longer matches the explicit generation or assembler")
    acceptance_path = absolute(str(acceptance_path))
    _, logs = acceptance_read(acceptance_path, plan_path, plan)
    payload = dict(plan["payload"])
    payload.update(logs)
    payload["provenance/plan.json"] = file_ref(plan_path)
    payload["provenance/acceptance.json"] = file_ref(acceptance_path)
    inputs = list(plan["roots"].values()) + [ref["path"] for ref in payload.values()] + [str(Path(__file__).absolute().parent)]
    out = separate_output(requested, inputs)
    for ref in payload.values():
        checked_ref(ref)
    out.mkdir(parents=True, exist_ok=True)
    for name, ref in payload.items():
        target = out / relative(name)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ref["path"], target)
        target.chmod(0o644)
        require(digest(target) == ref["sha256"], "copy changed bytes: " + name)
    manifest = dict(plan["manifest_recipe"])
    manifest["files"] = {name: ref["sha256"] for name, ref in sorted(payload.items())}
    (out / "manifest.json").write_bytes(json_bytes(manifest))
    # Reuse the shipped builder's exact validation without invoking its main,
    # querying a compiler, writing bytecode, or compiling anything.
    api = runpy.run_path(str(out / "build.py"), run_name="kit_contract_only")
    try:
        data, _ = api["read_manifest"](out, "manifest.json")
        api["verify_payload"](out, "manifest.json", data)
        api["expand_plan"](data, out, out.parent / (out.name + ".validation-only-output"), "/compiler-not-invoked")
    except api["KitError"] as error:
        raise AssemblyError("shipped builder refused the assembled manifest: " + str(error)) from error
    for ref in payload.values():
        checked_ref(ref)
    for ref in plan["artifacts"].values():
        checked_ref(ref)
    return {"status": "assembled", "path": str(out), "manifest_sha256": digest(out / "manifest.json"), "files": len(payload), "compiler_steps": len(manifest["steps"]), "compiled_or_run": False}


def description():
    return {
        "plan_command": "assemble.py plan --stage ABS --frontend ABS --runtime ABS --tool ABS --license ABS --recipe ABS --output ABS_JSON",
        "assemble_command": "assemble.py assemble --plan ABS_JSON --acceptance ABS_JSON --out ABS_EMPTY_DIR",
        "required_records": {name: root + "/" + rel for name, (root, rel) in RECORDS.items()},
        "required_units": {"frontend": ["backend.c", "backend-source.lm1", "l2_libc.c", "l2trans.c", "l2trans.lm1"], "runtime": ["driver.c"], "tool": ["lmxtool.c", "lmxtool.lm1"]},
        "new_host_check": {
            "command": "check.py --kit ABS_KIT --bundle ABS_REBUILT_OUTPUT --out ABS_NEW_OUTPUT",
            "packaged_files": list(CHECK_FILES),
            "stage_profiles": ["src/l2src/" + name for name in CHECK_PROFILES],
            "profile_evidence": "Exact source hashes must occur in successful normal step input rows.",
            "execution": "Separate explicit command after build.py; neither assembler nor builder runs it.",
        },
        "acceptance_shape_not_a_receipt": {
            "format": ACCEPTANCE_FORMAT, "status": "NOT_RUN", "target": TARGET,
            "plan_sha256": "SHA256_OF_EXACT_PLAN_FILE",
            "checks": [{"name": "ACTUAL_CHECK_NAME", "role": "frontend OR tool", "argv": ["ABS_ACCEPTED_EXECUTABLE", "0", "entry", "0", "--", "ACTUAL_ARGUMENTS"], "cwd": "ABS_ACTUAL_CWD", "exit_code": None, "stdout": {"path": "ABS_LOG", "sha256": "ACTUAL_SHA256"}, "stderr": {"path": "ABS_LOG", "sha256": "ACTUAL_SHA256"}}],
        },
        "manifest_recipe": manifest_recipe(),
        "limits": "Description only. No available production payload or LMX acceptance is asserted. The acceptance receipt is a maintainer assertion backed by retained logs, not a cryptographic signature or a check executed by this assembler.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("describe", help="print required inputs and the unfilled receipt shape")
    plan_parser = sub.add_parser("plan", help="check explicit normal inputs and write a pending-acceptance snapshot")
    for name in ROOT_NAMES + ("license", "recipe", "output"):
        plan_parser.add_argument("--" + name, required=True)
    assembly_parser = sub.add_parser("assemble", help="package a still-current plan and separately accepted tuple")
    for name in ("plan", "acceptance", "out"):
        assembly_parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    try:
        if args.command == "describe":
            result = description()
        elif args.command == "plan":
            output = output_path(args.output)
            plan = make_plan({name: getattr(args, name) for name in ROOT_NAMES}, args.license, args.recipe)
            require(not output.exists(), "plan output already exists; use a fresh filename")
            require(not any(Path(root) == output or output in Path(root).parents or Path(root) in output.parents for root in plan["roots"].values()), "plan output must be outside the generation roots")
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("xb") as stream:
                stream.write(json_bytes(plan))
            result = {"status": "awaiting-acceptance", "plan": str(output), "sha256": digest(output), "payload_files": len(plan["payload"]), "compiled_or_run": False}
        else:
            result = assemble(args.plan, args.acceptance, args.out)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
        return 0
    except (AssemblyError, OSError, UnicodeError, ValueError, KeyError) as error:
        print("REFUSED: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
