"""The one place of the service that answers how a phase is started on this machine and how a path is written for it.

Windows: the shell phases and the native programs run in the WSL VM, through `wsl.exe -d Ubuntu --exec`, with the paths of
the VM (/mnt/<drive>/...) and the toolchain of the VM. Linux and macOS: they run on the machine itself, started directly,
with the paths as they are and the toolchain of the machine. What differs inside the shell phases is in host.sh.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import sys
from pathlib import Path

WSL = "wsl.exe"
DISTRO = "Ubuntu"

# The toolchain of the WSL VM, the same files on a Linux machine: the pinned TinyCC 0.9.27 (Ubuntu 22.04, LP64).
LINUX_TOOLCHAIN = {
    "tcc": "/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc",
    "tcc_sha256": "fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89",
    "tcc_libdir": "/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc",
    "libatomic": "/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0",
    "libatomic_sha256": "d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36",
    "binary": "/opt/apps/lmx-syntax/syntax_check_kernel3",
    "tool": "/home/mtk/k3-tool/lmx",
}


def windows() -> bool:
    return os.name == "nt"


def macos() -> bool:
    return sys.platform == "darwin"


def wsl_path(windows_path: Path | str) -> str:
    """The /mnt path of a Windows path with a drive letter."""
    match = re.match(r"^([A-Za-z]):[/\\](.*)$", str(windows_path))
    if not match:
        raise ValueError(f"not a Windows path with a drive letter: {windows_path}")
    return f"/mnt/{match.group(1).lower()}/{match.group(2).replace(chr(92), '/')}"


def path(value: Path | str) -> str:
    """A path of this machine as a phase reads it."""
    return wsl_path(value) if windows() else str(value)


def command(program: str, *arguments: str) -> list[str]:
    """The argv that starts a program of a phase: a name the phase's system finds, or a path of that system."""
    if windows():
        return [WSL, "-d", DISTRO, "--exec", program, *arguments]
    return [program, *arguments]


def found(argv: list[str]) -> list[str] | None:
    """The argv with its program by its full path (the process runner starts nothing else), or None where this machine has
    no such program."""
    program = shutil.which(argv[0])
    return [program, *argv[1:]] if program else None


def sha256_command(*files: str) -> list[str]:
    """The SHA-256 of files of the phase's system, one `<hash>  <file>` line each. macOS has no sha256sum before 15."""
    return command("shasum", "-a", "256", *files) if macos() else command("sha256sum", *files)


def where() -> str:
    """Where the phases run, in words."""
    return "in WSL" if windows() else "on this machine"


def toolchain() -> dict:
    """The compiler and the places of the phases' system. On macOS no SHA-256 of a TinyCC is recorded by the project: the one
    of the file that is there is taken and named in the pin, and libatomic is not a file (TinyCC's own libtcc1 holds it)."""
    if not macos():
        return dict(LINUX_TOOLCHAIN)
    home = Path.home()
    tcc = Path(os.environ.get("LMX_TCC") or home / ".local/opt/lmx-tcc-mac/bin/tcc")
    return {
        "tcc": str(tcc),
        "tcc_sha256": hashlib.sha256(tcc.read_bytes()).hexdigest() if tcc.is_file() else "",
        "tcc_libdir": "",
        "libatomic": "",
        "libatomic_sha256": "",
        "binary": str(home / ".cache/lmx-dev/syntax/syntax_check_kernel3"),
        "tool": str(home / ".local/opt/lmx-mac-tool/lmx"),
    }
