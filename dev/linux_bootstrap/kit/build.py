#!/usr/bin/env python3
"""Build a verified Linux/x86_64 C seed kit with Python 3 and a native GCC driver."""

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import struct
import subprocess
import sys
import time


FORMAT = "lmx-c-kit-1"
TARGET = {"os": "linux", "arch": "x86_64"}
CONTROL = "_kit"
PATH_OPTIONS = ("-I", "-iquote", "-isystem", "-include", "-imacros", "-o", "-MF")
VALUE_OPTIONS = {"-x", "-std", "--param", "-D", "-U", "-march", "-mtune", "-mcpu"}


class KitError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise KitError(message)


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def relative(value, label):
    require(isinstance(value, str) and value, label + " must be a relative path")
    require(not any(ord(c) < 32 for c in value), label + " contains a control character")
    require("\\" not in value and ":" not in value, label + " must use relative POSIX spelling")
    require(all(p not in ("", ".", "..") for p in value.split("/")), label + " contains an absolute, empty or traversal component")
    return value


def paths(value, label, nonempty=True):
    require(isinstance(value, list) and (value or not nonempty), label + " must be a list")
    result = [relative(p, label) for p in value]
    require(len(set(result)) == len(result), label + " contains duplicates")
    return result


def regular(path, label):
    require(stat.S_ISREG(path.lstat().st_mode), label + " is not a regular file (symlinks are refused)")


def register_output(name, outputs):
    require(name.split("/")[0] != CONTROL, "output uses the reserved _kit directory")
    require(name not in outputs, "an output is produced more than once: " + name)
    require(not any(name.startswith(p + "/") or p.startswith(name + "/") for p in outputs), "output paths overlap as file and directory")
    outputs.add(name)


def no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def read_manifest(kit, name):
    relative(name, "manifest")
    manifest_path = kit / name
    regular(manifest_path, "manifest")
    for parent in manifest_path.relative_to(kit).parents:
        require(not (kit / parent).is_symlink(), "manifest has a symlink parent")
    with manifest_path.open(encoding="utf-8") as stream:
        data = json.load(stream, object_pairs_hook=no_duplicate_keys)
    require(isinstance(data, dict), "manifest must be an object")
    required = {"format", "target", "files", "sources", "header_roots", "steps", "executables"}
    require(required <= set(data) and set(data) - required <= {"copies"}, "manifest has missing or unknown fields")
    require(data["format"] == FORMAT, "unsupported manifest format")
    require(data["target"] == TARGET, "only the linux/x86_64 target is supported")
    require(isinstance(data["files"], dict) and data["files"], "files must map every payload path to its SHA-256")
    for name_in_kit, expected in data["files"].items():
        relative(name_in_kit, "files key")
        require(name_in_kit != name, "the manifest cannot hash itself")
        require(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected), "invalid SHA-256 for " + name_in_kit)
    data["sources"] = paths(data["sources"], "sources")
    data["header_roots"] = paths(data["header_roots"], "header_roots", nonempty=False)
    require(set(data["sources"]) <= set(data["files"]), "every source must be pinned in files")
    data["executables"] = paths(data["executables"], "executables")
    require(isinstance(data["steps"], list) and data["steps"], "steps must be a nonempty list")
    names, outputs, step_outputs = set(), set(), set()
    data.setdefault("copies", [])
    require(isinstance(data["copies"], list), "copies must be a list")
    for copy in data["copies"]:
        require(isinstance(copy, dict) and set(copy) == {"source", "target"}, "each copy needs exactly source and target")
        relative(copy["source"], "copy source")
        relative(copy["target"], "copy target")
        require(copy["source"] in data["files"], "copy source is not pinned in files: " + copy["source"])
        register_output(copy["target"], outputs)
    for step in data["steps"]:
        require(isinstance(step, dict) and set(step) == {"name", "argv", "outputs"}, "each step needs exactly name, argv and outputs")
        name_in_plan = step["name"]
        require(isinstance(name_in_plan, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", name_in_plan), "invalid step name")
        require(name_in_plan not in names, "duplicate step name: " + name_in_plan)
        names.add(name_in_plan)
        require(isinstance(step["argv"], list) and step["argv"] and all(isinstance(a, str) and a and "\0" not in a for a in step["argv"]), "argv must be a nonempty list of nonempty strings")
        require(step["argv"][0] == "@CC@", "every step must invoke @CC@ directly")
        step["outputs"] = paths(step["outputs"], "step outputs")
        for output in step["outputs"]:
            register_output(output, outputs)
            step_outputs.add(output)
    require(set(data["executables"]) <= step_outputs, "every executable must be a declared compiler step output")
    return data, manifest_path


def verify_payload(kit, manifest_name, data):
    actual = set()
    for root, dirs, files in os.walk(kit, followlinks=False):
        for name in dirs:
            path = Path(root) / name
            require(stat.S_ISDIR(path.lstat().st_mode), "kit directory is a symlink or special file: " + str(path))
        for name in files:
            path = Path(root) / name
            regular(path, "kit file " + str(path))
            actual.add(path.relative_to(kit).as_posix())
    expected = set(data["files"]) | {manifest_name}
    require(actual == expected, "kit inventory mismatch; missing=" + repr(sorted(expected - actual)) + "; unlisted=" + repr(sorted(actual - expected)))
    for name, expected_hash in data["files"].items():
        require(digest(kit / name) == expected_hash, "SHA-256 mismatch: " + name)
    for name in data["header_roots"]:
        require((kit / name).is_dir(), "missing header root: " + name)


def expand_plan(data, kit, out, compiler):
    """Accept only declared kit inputs, prior outputs and explicit compiler options."""
    produced = {copy["target"] for copy in data["copies"]}
    used_sources, plan = set(), []
    for step in data["steps"]:
        current, writes, argv = set(step["outputs"]), set(), [compiler]
        previous = ""
        for item in step["argv"][1:]:
            require("@CC@" not in item, "@CC@ is only valid as argv[0]")
            mapping = re.fullmatch(r"-f(?:file|debug|macro)-prefix-map=@(KIT|OUT)@=[A-Za-z0-9_.-]+", item)
            if mapping:
                argv.append(item.replace("@KIT@", str(kit)).replace("@OUT@", str(out)))
            elif "@KIT@" in item or "@OUT@" in item:
                markers = item.count("@KIT@") + item.count("@OUT@")
                require(markers == 1, "one path placeholder per argv item is required: " + item)
                marker = "@KIT@" if "@KIT@" in item else "@OUT@"
                prefix, suffix = item.split(marker)
                require(prefix in ("",) + PATH_OPTIONS and suffix.startswith("/"), "unsupported path argument: " + item)
                name = relative(suffix[1:], "argv path")
                option = prefix or previous
                if marker == "@KIT@":
                    require(option not in ("-o", "-MF"), "a compiler output cannot overwrite the kit")
                    if option in ("-I", "-iquote", "-isystem"):
                        require(name in data["header_roots"], "include path is not a declared header root: " + name)
                    else:
                        require(name in data["files"], "input is not pinned in files: " + name)
                        if name in data["sources"]:
                            used_sources.add(name)
                    argv.append(prefix + str(kit / name))
                else:
                    if option in ("-o", "-MF"):
                        require(name in current, "write is not a declared step output: " + name)
                        writes.add(name)
                    else:
                        require(prefix == "" and name in produced, "output input was not produced by an earlier step: " + name)
                    argv.append(prefix + str(out / name))
            else:
                require("/" not in item and "\\" not in item and "@" not in item, "literal paths and response files are refused: " + item)
                require(item not in ("-m32", "-mx32", "-E", "-S"), "the kit builds native x86_64 objects and executables: " + item)
                require(not item.startswith(("-B", "-wrapper", "-fplugin", "-specs", "--specs", "--sysroot", "-isysroot", "-fuse-ld", "-Xlinker")), "external toolchain redirection is refused: " + item)
                require(not any(item.startswith(option) and item != option for option in PATH_OPTIONS), "path options must use a KIT/OUT placeholder: " + item)
                require(item.startswith("-") or previous in VALUE_OPTIONS, "bare input or unrecognized option value: " + item)
                argv.append(item)
            previous = item
        require(writes == current, "each declared output must be named by -o or -MF: " + step["name"])
        require(any(a == "-o" or a.startswith("-o@OUT@/") for a in step["argv"]), "step needs an explicit -o output: " + step["name"])
        plan.append({"name": step["name"], "argv": argv, "outputs": step["outputs"]})
        produced.update(current)
    require(used_sources == set(data["sources"]), "some declared translation-unit sources are unused")
    return plan


def select_compiler():
    selection, requested = "default", "gcc"
    for variable in ("LM_CC", "CC"):
        if os.environ.get(variable):
            selection, requested = variable, os.environ[variable]
            break
    found = shutil.which(requested)
    require(found is not None, selection + " does not name one executable: " + repr(requested))
    # Keep the selected basename/symlink spelling: compiler drivers may inspect argv[0].
    path = Path(os.path.abspath(found))
    require(path.is_file() and os.access(path, os.X_OK), "compiler is not an executable file: " + str(path))
    return {"selection": selection, "requested": requested, "path": str(path), "realpath": str(path.resolve()), "sha256": digest(path)}


def check_output_location(kit, requested):
    raw = Path(requested).absolute()
    require(not raw.is_symlink(), "output directory cannot be a symlink")
    out = raw.resolve()
    require(out != kit and kit not in out.parents and out not in kit.parents, "--out must be separate from the kit")
    if out.exists():
        require(out.is_dir() and not any(out.iterdir()), "--out must be a new or empty directory")
    return out


def output_file(out, name):
    path = out / name
    for parent in path.relative_to(out).parents:
        require(not (out / parent).is_symlink(), "output has a symlink parent: " + name)
    regular(path, "output " + name)
    return path


def elf_executable(path):
    require(os.access(path, os.X_OK), "expected executable lacks execution permission: " + str(path))
    with path.open("rb") as stream:
        header = stream.read(64)
    require(len(header) == 64 and header[:7] == b"\x7fELF\x02\x01\x01", "expected an ELF64 little-endian executable: " + str(path))
    kind, machine, version = struct.unpack_from("<HHI", header, 16)
    require(kind in (2, 3) and machine == 62 and version == 1, "executable is not x86_64 ELF: " + str(path))


def save_receipt(out, receipt):
    temporary = out / CONTROL / "receipt.tmp"
    temporary.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(out / CONTROL / "receipt.json")


def command(out, receipt, name, argv, environment):
    stdout = out / CONTROL / "logs" / (name + ".stdout")
    stderr = out / CONTROL / "logs" / (name + ".stderr")
    record = {"name": name, "argv": argv, "cwd": str(out), "started_at": stamp(), "exit": None}
    receipt["commands"].append(record)
    save_receipt(out, receipt)
    before = time.monotonic()
    try:
        with stdout.open("wb") as output, stderr.open("wb") as errors:
            completed = subprocess.run(argv, cwd=out, env=environment, stdin=subprocess.DEVNULL, stdout=output, stderr=errors, shell=False, check=False)
        record["exit"] = completed.returncode
    finally:
        record["elapsed_seconds"] = round(time.monotonic() - before, 6)
        for label, path in (("stdout", stdout), ("stderr", stderr)):
            if path.is_file():
                record[label] = {"path": path.relative_to(out).as_posix(), "sha256": digest(path)}
        save_receipt(out, receipt)
    require(record["exit"] == 0, name + " failed; see " + str(stderr))
    return record, stdout


def build(args):
    kit = Path(args.kit).resolve(strict=True)
    require(kit.is_dir(), "--kit must be a directory")
    data, manifest_path = read_manifest(kit, args.manifest)
    require(platform.system() == "Linux" and platform.machine().lower() in ("x86_64", "amd64"), "this builder supports a Linux/x86_64 host only")
    out = check_output_location(kit, args.out)
    verify_payload(kit, args.manifest, data)
    compiler = select_compiler()
    plan = expand_plan(data, kit, out, compiler["path"])
    out.mkdir(parents=True, exist_ok=True)
    (out / CONTROL / "logs").mkdir(parents=True)
    (out / CONTROL / "tmp").mkdir()
    environment = {"PATH": os.environ.get("PATH", os.defpath), "LC_ALL": "C", "LANG": "C", "TZ": "UTC", "SOURCE_DATE_EPOCH": "0", "TMPDIR": str(out / CONTROL / "tmp")}
    receipt = {"format": "lmx-c-kit-receipt-1", "status": "running", "started_at": stamp(), "target": TARGET, "kit": str(kit), "output": str(out), "manifest": args.manifest, "manifest_sha256": digest(manifest_path), "builder": {"path": str(Path(__file__).resolve()), "sha256": digest(Path(__file__))}, "python": sys.version, "compiler": compiler, "environment": environment, "verified_files": data["files"], "copies": [], "commands": [], "artifacts": {}}
    save_receipt(out, receipt)
    try:
        for copy in data["copies"]:
            destination = out / copy["target"]
            require(not destination.exists() and not destination.is_symlink(), "copy target already exists: " + copy["target"])
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(kit / copy["source"], destination)
            destination.chmod(0o644)
            copied_hash = digest(output_file(out, copy["target"]))
            require(copied_hash == data["files"][copy["source"]], "copy differs from its pinned source: " + copy["source"])
            receipt["copies"].append({"source": copy["source"], "target": copy["target"], "sha256": copied_hash, "mode": "0644", "bytes": destination.stat().st_size})
            receipt["artifacts"][copy["target"]] = copied_hash
            save_receipt(out, receipt)
        _, version_output = command(out, receipt, "compiler-version", [compiler["path"], "--version"], environment)
        compiler["version_text"] = version_output.read_text(encoding="utf-8", errors="replace")
        _, target_output = command(out, receipt, "compiler-target", [compiler["path"], "-dumpmachine"], environment)
        compiler["target"] = target_output.read_text(encoding="utf-8", errors="strict").strip()
        require(re.fullmatch(r"x86_64-(?:[a-z0-9_]+-)?linux(?:-[a-z0-9_]+)*", compiler["target"]), "compiler does not target Linux/x86_64: " + compiler["target"])
        for step in plan:
            for name in step["outputs"]:
                path = out / name
                require(not path.exists() and not path.is_symlink(), "output already exists before its producing step: " + name)
                path.parent.mkdir(parents=True, exist_ok=True)
            print("BUILD " + step["name"], flush=True)
            record, _ = command(out, receipt, "step-" + step["name"], step["argv"], environment)
            record["outputs"] = {name: digest(output_file(out, name)) for name in step["outputs"]}
            receipt["artifacts"].update(record["outputs"])
            save_receipt(out, receipt)
        for name in data["executables"]:
            elf_executable(output_file(out, name))
        for copy in receipt["copies"]:
            destination = output_file(out, copy["target"])
            require(digest(destination) == copy["sha256"] and stat.S_IMODE(destination.stat().st_mode) == 0o644, "copied data changed during the build: " + copy["target"])
        verify_payload(kit, args.manifest, data)
        require(digest(manifest_path) == receipt["manifest_sha256"], "manifest changed during the build")
        require(digest(Path(compiler["path"])) == compiler["sha256"], "compiler changed during the build")
        receipt["executables"] = {name: digest(out / name) for name in data["executables"]}
        receipt["status"] = "passed"
        print("PASS " + str(out / CONTROL / "receipt.json"), flush=True)
    except (Exception, KeyboardInterrupt) as error:
        receipt["status"] = "failed"
        receipt["error"] = str(error) or type(error).__name__
        raise
    finally:
        receipt["finished_at"] = stamp()
        save_receipt(out, receipt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", default=str(Path(__file__).resolve().parent), help="kit root (default: directory containing this builder)")
    parser.add_argument("--manifest", default="manifest.json", help="manifest path relative to the kit")
    parser.add_argument("--out", required=True, help="new or empty output directory, separate from the kit")
    args = parser.parse_args()
    try:
        build(args)
    except (KitError, OSError, ValueError) as error:
        print("REFUSED: " + str(error), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("INTERRUPTED; partial outputs and receipt were retained", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
