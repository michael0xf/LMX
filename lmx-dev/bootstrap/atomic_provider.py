"""Pinned GNU libatomic inspection for explicit Linux TinyCC acceptance.

``ldd`` checks loader resolution in the supplied environment at the time of
the check. It is not a process-mapping observation or a guarantee against a
file or loader configuration changing between the check and execution.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import struct
import subprocess
import sys


MARKER = b"/* LMX atomic operations used by this translation unit. */"
SYSTEM_PRELOAD = Path("/etc/ld.so.preload")
_HASH = re.compile(r"[0-9a-fA-F]{64}\Z")
_SONAME = re.compile(r"libatomic\.so\.[0-9]+(?:\.[0-9]+)*\Z")
_DYNAMIC = re.compile(r"\((NEEDED|SONAME|RPATH|RUNPATH)\)\s+[^\n]*?\[([^\]]*)\]")
_MACHINES = {"x86_64": 62, "amd64": 62, "aarch64": 183, "arm64": 183,
             "riscv64": 243, "ppc64le": 21, "s390x": 22}


def _unsafe_loader_path(path: Path) -> bool:
    return any(character in str(path) for character in (":", "\n", "\r"))


def _digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            result.update(chunk)
    return result.hexdigest()


def inspect_c(path: str | Path, expected_sha: str | None = None) -> dict:
    """Stream C bytes and match the marker as an entire LF or CRLF line."""
    if expected_sha is not None and not _HASH.fullmatch(expected_sha):
        raise ValueError("Expected C SHA-256 must contain 64 hexadecimal digits")
    digest = hashlib.sha256()
    candidate = bytearray()
    overflow = False
    count = 0
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            digest.update(chunk)
            parts = chunk.split(b"\n")
            for index, part in enumerate(parts):
                if not overflow:
                    if len(candidate) + len(part) <= len(MARKER) + 1:
                        candidate.extend(part)
                    else:
                        candidate.clear()
                        overflow = True
                if index != len(parts) - 1:
                    if not overflow and bytes(candidate) in (MARKER, MARKER + b"\r"):
                        count += 1
                    candidate.clear()
                    overflow = False
    if not overflow and bytes(candidate) in (MARKER, MARKER + b"\r"):
        count += 1
    actual = digest.hexdigest()
    if expected_sha is not None and actual.lower() != expected_sha.lower():
        raise ValueError("C input differs from its recorded SHA-256")
    return {"marker": count != 0, "markerCount": count, "sha256": actual}


def _elf64(path: Path, shared: bool) -> dict:
    if not path.is_file():
        raise ValueError(f"ELF file is not a regular file: {path}")
    with path.open("rb") as source:
        header = source.read(20)
    if len(header) < 20 or header[:4] != b"\x7fELF" or header[4] != 2 or header[6] != 1:
        raise ValueError(f"Expected an ELF64 file: {path}")
    encoding = {1: "little", 2: "big"}.get(header[5])
    if encoding is None or encoding != sys.byteorder:
        raise ValueError(f"ELF byte order does not match this host: {path}")
    machine_name = platform.machine().lower()
    expected = _MACHINES.get(machine_name)
    actual = int.from_bytes(header[18:20], encoding)
    kind = int.from_bytes(header[16:18], encoding)
    if expected is None or actual != expected:
        raise ValueError(f"ELF machine {actual} does not match host {machine_name}: {path}")
    if shared and kind != 3:
        raise ValueError(f"Provider is not an ELF shared object: {path}")
    if not shared and kind not in (2, 3):
        raise ValueError(f"Expected an ELF executable: {path}")
    return {"format": "ELF64", "byteOrder": encoding, "machine": machine_name,
            "machineCode": actual, "objectType": kind}


def _run(tool: str, arguments: list[str], environment: dict | None = None) -> tuple[list[str], str]:
    executable = shutil.which(tool)
    if not executable:
        raise ValueError(f"Required ELF inspection tool is unavailable: {tool}")
    argv = [os.path.abspath(executable), *arguments]
    env = dict(os.environ if environment is None else environment)
    env["LC_ALL"] = "C"
    try:
        result = subprocess.run(argv, capture_output=True, text=True, errors="replace", env=env, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise ValueError(f"Could not run {tool}: {error}") from error
    if result.returncode != 0:
        raise ValueError(f"{tool} failed with {result.returncode}: {(result.stdout + result.stderr)[:1200]}")
    return argv, result.stdout


def _dynamic(path: Path) -> dict:
    argv, text = _run("readelf", ["-d", str(path)])
    result = {"needed": [], "soname": [], "rpath": [], "runpath": [], "readelfArgv": argv}
    for tag, value in _DYNAMIC.findall(text):
        result[tag.lower()].append(value)
    return result


def resolve_provider(path: str | Path, expected_sha: str) -> dict:
    """Pin an explicit host ELF provider and inspect its SONAME and generic exports."""
    if platform.system() != "Linux" or struct.calcsize("P") != 8 or struct.calcsize("l") != 8:
        raise ValueError("GNU libatomic provider requires a Linux LP64 host")
    if not isinstance(expected_sha, str) or not _HASH.fullmatch(expected_sha):
        raise ValueError("Provider SHA-256 must contain 64 hexadecimal digits")
    requested = Path(path)
    if not requested.is_absolute():
        raise ValueError("Atomic provider path must be absolute")
    try:
        actual = requested.resolve(strict=True)
    except OSError as error:
        raise ValueError(f"Atomic provider is unavailable: {error}") from error
    if _unsafe_loader_path(actual):
        raise ValueError("Atomic provider path cannot contain a colon or newline")
    abi = _elf64(actual, shared=True)
    identity = _digest(actual)
    if identity.lower() != expected_sha.lower():
        raise ValueError("Atomic provider differs from the expected SHA-256")
    dynamic = _dynamic(actual)
    if len(dynamic["soname"]) != 1 or not _SONAME.fullmatch(dynamic["soname"][0]):
        raise ValueError("Atomic provider must declare one safe libatomic.so SONAME")
    argv, text = _run("nm", ["-D", "--defined-only", str(actual)])
    required = ("__atomic_load", "__atomic_store", "__atomic_exchange")
    exports = {}
    for line in text.splitlines():
        fields = line.split()
        if fields:
            symbol = fields[-1]
            name = symbol.split("@", 1)[0]
            if name in required:
                exports[name] = symbol
    if set(exports) != set(required):
        missing = ", ".join(name for name in required if name not in exports)
        raise ValueError(f"Atomic provider lacks generic exports: {missing}")
    result = {"path": str(actual), "requestedPath": str(requested), "sha256": identity,
              "realFileName": actual.name, "soname": dynamic["soname"][0],
              "abi": abi, "exports": exports, "readelfArgv": dynamic["readelfArgv"], "nmArgv": argv,
              "providerKind": "gnu-libatomic-generic"}
    check_provider(result)
    return result


def check_provider(provider: dict) -> None:
    """Refuse a replaced, missing, renamed or modified provider."""
    if not isinstance(provider, dict) or not isinstance(provider.get("path"), str) or not isinstance(
            provider.get("sha256"), str) or not _HASH.fullmatch(provider["sha256"]):
        raise ValueError("Invalid pinned atomic provider identity")
    try:
        raw = Path(provider["path"])
        if not raw.is_absolute() or raw.resolve(strict=True) != raw or not stat.S_ISREG(raw.stat().st_mode):
            raise ValueError("Atomic provider path no longer names the pinned real file")
        if _digest(raw).lower() != provider["sha256"].lower():
            raise ValueError("Atomic provider changed since it was pinned")
    except OSError as error:
        raise ValueError(f"Pinned atomic provider is unavailable: {error}") from error


def inspect_elf(executable: str | Path, soname: str, required: bool) -> dict:
    """Require or forbid the atomic DT_NEEDED entry and record search paths."""
    if not _SONAME.fullmatch(soname):
        raise ValueError("Invalid atomic provider SONAME")
    path = Path(executable)
    abi = _elf64(path, shared=False)
    dynamic = _dynamic(path)
    matching = [name for name in dynamic["needed"] if name == soname]
    other = [name for name in dynamic["needed"] if name.startswith("libatomic.so") and name != soname]
    if other:
        raise ValueError("ELF requests an unexpected libatomic SONAME")
    if required and len(matching) != 1:
        raise ValueError("ELF does not request exactly the pinned atomic SONAME")
    if not required and matching:
        raise ValueError("Unmarked ELF unexpectedly requests the atomic SONAME")
    return {"abi": abi, "needed": dynamic["needed"], "rpath": dynamic["rpath"],
            "runpath": dynamic["runpath"], "readelfArgv": dynamic["readelfArgv"]}


def _system_preload() -> dict:
    preload = SYSTEM_PRELOAD
    try:
        contents = preload.read_bytes()
    except FileNotFoundError:
        contents = None
    except OSError as error:
        raise ValueError(f"Cannot inspect system loader preload: {error}") from error
    if contents is not None and contents.strip():
        raise ValueError("Nonempty /etc/ld.so.preload prevents a pinned provider check")
    return {"path": str(preload), "present": contents is not None,
            "sha256": hashlib.sha256(contents).hexdigest() if contents is not None else None}


def _check_loader_directory(directory: Path, link: Path, provider: dict) -> None:
    if {entry.name for entry in directory.iterdir()} != {provider["soname"]}:
        raise ValueError("Atomic loader directory contains unexpected entries")
    if not link.is_symlink() or link.resolve(strict=True) != Path(provider["path"]):
        raise ValueError("Atomic loader link does not name the pinned provider")


def loader_preflight(executable: str | Path, provider: dict, case_dir: str | Path,
                     environment: dict) -> tuple[dict, dict]:
    """Return the full controlled env and an ldd resolution receipt for one ELF.

    The caller must pass the returned environment directly to the real process,
    and repeat the check after it runs. Merging it over os.environ is unsafe.
    """
    check_provider(provider)
    dynamic = inspect_elf(executable, provider["soname"], required=True)
    directory = Path(case_dir).resolve(strict=True) / "atomic-provider"
    if _unsafe_loader_path(directory):
        raise ValueError("Atomic loader directory cannot contain a colon or newline")
    directory.mkdir(exist_ok=True)
    if not directory.is_dir() or directory.is_symlink():
        raise ValueError("Atomic loader directory must be a real directory")
    link = directory / provider["soname"]
    if any(entry.name != provider["soname"] for entry in directory.iterdir()):
        raise ValueError("Atomic loader directory contains unexpected entries")
    if not link.exists() and not link.is_symlink():
        try:
            link.symlink_to(provider["path"])
        except FileExistsError:
            pass
    _check_loader_directory(directory, link, provider)
    preload = _system_preload()
    removed = sorted(key for key in environment if key.startswith("LD_") or key == "GLIBC_TUNABLES")
    controlled = {key: value for key, value in environment.items() if key not in removed}
    controlled.update(LD_LIBRARY_PATH=str(directory), LC_ALL="C")
    argv, output = _run("ldd", [str(executable)], controlled)
    lines = [line.strip() for line in output.splitlines() if line.strip().startswith(provider["soname"] + " => ")]
    if len(lines) != 1:
        raise ValueError("ldd did not resolve the pinned atomic SONAME exactly once")
    target = lines[0].split(" => ", 1)[1].rsplit(" (0x", 1)[0].strip()
    if target == "not found" or not Path(target).is_absolute():
        raise ValueError("ldd could not resolve the pinned atomic provider")
    try:
        resolved = Path(target).resolve(strict=True)
    except OSError as error:
        raise ValueError(f"ldd resolved an unavailable atomic provider: {error}") from error
    if resolved != Path(provider["path"]) or _digest(resolved).lower() != provider["sha256"].lower():
        raise ValueError("Loader resolved a different atomic provider")
    _check_loader_directory(directory, link, provider)
    check_provider(provider)
    receipt = {"lddArgv": argv, "resolvedPath": str(resolved),
               "resolvedSha256": provider["sha256"], "dynamic": dynamic,
               "loaderEnvironment": {"LD_LIBRARY_PATH": str(directory), "LC_ALL": "C",
                                     "LD_PRELOAD": None, "LD_AUDIT": None,
                                     "otherLDVariables": "unset", "GLIBC_TUNABLES": None},
               "systemPreload": preload,
               "scope": "ldd preflight only; not a process mapping or a guarantee against later changes"}
    return controlled, receipt
