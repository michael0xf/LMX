#!/usr/bin/env python3
"""Check paired examples and optionally compile, link and execute their C99 sources."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

from worked_examples import check_rendered, load_examples


def run_native(project, examples, output, compiler="cc"):
    output.mkdir(parents=True, exist_ok=True)
    objects = {}
    cmake_profiles = {}
    results = []

    def checked(command, directory, timeout, environment=None):
        result = subprocess.run(command, cwd=directory, text=True, capture_output=True, timeout=timeout,
                                env=None if environment is None else dict(os.environ, **environment))
        if result.returncode:
            raise ValueError("Command failed: " + shlex.join(command) + "\n" + result.stdout + result.stderr)
        return result

    for example in examples:
        recipe = example["build"]
        example_compiler = recipe.get("compiler", compiler)
        cmake_includes = []
        cmake_archives = []
        preparation = []
        profile = recipe.get("cmake")
        if profile:
            # Generated C99 views and configuration headers belong to a fresh
            # private build. Reuse it only within this invocation, and build
            # only the targets requested by the selected worked examples.
            key = json.dumps([profile["source_dir"], profile.get("options", []), example_compiler])
            if key not in cmake_profiles:
                directory = Path(tempfile.mkdtemp(prefix="cmake-", dir=output))
                command = ["cmake", "-S", str(project / profile["source_dir"]),
                           "-B", str(directory), "-DCMAKE_BUILD_TYPE=Release",
                           "-DCMAKE_C_COMPILER=" + example_compiler,
                           *profile.get("options", [])]
                checked(command, project, 180)
                cmake_profiles[key] = {"directory": directory, "targets": set(),
                                       "commands": [command]}
            state = cmake_profiles[key]
            directory = state["directory"]
            pending = [name for name in profile.get("targets", []) if name not in state["targets"]]
            if pending:
                command = ["cmake", "--build", str(directory), "--parallel", "2", "--target", *pending]
                checked(command, project, 600)
                state["targets"].update(pending)
                state["commands"].append(command)
            preparation = list(state["commands"])
            cmake_includes = [str(directory / name) for name in profile.get("include_dirs", [])]
            cmake_archives = [str(directory / name) for name in profile.get("archives", [])]
            for name in cmake_includes:
                if not Path(name).is_dir():
                    raise ValueError("Missing CMake include directory: " + name)
            for name in cmake_archives:
                if not Path(name).is_file():
                    raise ValueError("Missing CMake archive: " + name)
        common = ["-std=c99", "-UNDEBUG", *recipe.get("cflags", [])]
        common += ["-I" + str(project / name) for name in recipe.get("include_dirs", [])]
        common += ["-I" + name for name in cmake_includes]
        for name in recipe.get("system_include_dirs", []):
            common += ["-isystem", str(project / name)]
        common += ["-D" + value for value in recipe.get("defines", [])]
        linked = []
        commands = preparation
        for name in recipe.get("sources", []):
            source = project / name
            key = hashlib.sha256(json.dumps([example_compiler, str(source), common]).encode() + source.read_bytes()).hexdigest()
            target = output / (key + ".o")
            command = [example_compiler, *common, "-c", str(source), "-o", str(target)]
            # This cache is confined to one invocation: edited headers cannot
            # reuse an object left over from a previous run.
            if key not in objects:
                checked(command, project, 180)
                objects[key] = target
            linked.append(str(objects[key]))
            commands.append(command)
        executable = output / example["id"]
        command = [example_compiler, *common, "-pedantic-errors", "-Wall", "-Wextra",
                   "-Werror=implicit-function-declaration", "-Werror=incompatible-pointer-types",
                   str(project / example["c99"]), "-x", "none", *linked, *cmake_archives, *recipe.get("ldflags", []),
                   *("-l" + library for library in recipe.get("libraries", [])), "-o", str(executable)]
        checked(command, project, 180)
        commands.append(command)
        with tempfile.TemporaryDirectory(prefix=example["id"] + "-", dir=output) as directory:
            result = checked([str(executable)], directory, 20, recipe.get("run_environment"))
        if result.stdout != example["stdout"]:
            raise ValueError("Unexpected native result for " + example["id"] + ": " + repr(result.stdout))
        results.append({"id": example["id"], "status": "PASS", "stdout": result.stdout,
                        "stderr": result.stderr, "commands": commands,
                        "run_environment": recipe.get("run_environment", {})})
        print(example["id"] + ": PASS", flush=True)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--run-c99", action="store_true")
    parser.add_argument("--native-only", action="store_true", help="execute C99 before documentation has been generated")
    parser.add_argument("--only", action="append", default=[], help="select a scenario ID; may be repeated")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--cc", default="cc")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    project = args.root.resolve()
    examples = load_examples(project / "docs/core_catalog")
    if args.only:
        unknown = set(args.only) - {example["id"] for example in examples}
        if unknown:
            parser.error("Unknown example IDs: " + ", ".join(sorted(unknown)))
        examples = [example for example in examples if example["id"] in args.only]
    report = {"examples": len(examples)}
    if not args.native_only:
        report.update(check_rendered(project, examples))
    if args.run_c99 or args.native_only:
        if args.output_dir:
            report["native"] = run_native(project, examples, args.output_dir.resolve(), args.cc)
        else:
            with tempfile.TemporaryDirectory(prefix="lmx-c99-examples-") as directory:
                report["native"] = run_native(project, examples, Path(directory), args.cc)
    if args.report:
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in report.items() if key != "native"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
