"""A stand-in for the pinned native syntax checker: it answers from the files it is asked to check, without the VM.

The service asks for one file (native_syntax.check: `wsl.exe --exec <binary> <path>`) or for a list of
files in one call (native_syntax.check_many: `wsl.exe --exec sh syntax_many_wsl.sh <list> <sha>`). The stand-in takes the
place of subprocess.run, reads the files it is pointed to and prints what the checker prints: `### <n> <exit>` and then
`producer: kernel-3 reader` with, for a refused file, `line:column: <message>`.
"""
from __future__ import annotations

from pathlib import Path
import re


class Done:
    """What subprocess.run returns."""

    def __init__(self, returncode=0, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


def windows(path_in_vm: str) -> str:
    if path_in_vm.startswith("/mnt/stand-in/"):  # as_windows.py: a root of a system without drive letters
        return path_in_vm[len("/mnt/stand-in"):]
    match = re.match(r"^/mnt/([a-z])/(.*)$", path_in_vm)
    if match is None:
        raise ValueError("not a path of the VM: " + path_in_vm)
    return f"{match.group(1).upper()}:/{match.group(2)}"


class Checker:
    """The stand-in. It refuses a file that holds `refused_in` anywhere and accepts the rest. Each call is recorded with the
    files it read (their paths in the VM, their text)."""

    def __init__(self, refused_in: str = "item.length", binary_sha: str | None = None, on_exit=None, unreadable=(), unwritten=()):
        self.refused_in, self.binary_sha, self.on_exit = refused_in, binary_sha, on_exit
        self.unreadable = set(unreadable)  # the numbers, from 1, of the files of a list it cannot read (exit 1)
        self.unwritten = set(unwritten)  # the numbers of the files of a list with a form the Reader does not write yet (3)
        self.calls = []

    @staticmethod
    def _refusal(text: str, refused_in: str) -> str:
        for number, line in enumerate(text.split("\n"), 1):
            column = line.find(refused_in)
            if column >= 0:
                return f"{number}:{column + 1}: unexpected dot\n"
        return "1:1: refused\n"

    def _many(self, argv):
        listing = Path(windows(argv[-2]))
        if self.binary_sha is not None and argv[-1] != self.binary_sha:
            return Done(3, b"", b"binary sha256 differs from the pinned one; nothing run\n")
        if not listing.is_file():
            return Done(4, b"", b"no list of files\n")
        files = []
        for name in (line for line in listing.read_text(encoding="utf-8").split("\n") if line):
            path = Path(windows(name))
            files.append((name, path.read_text(encoding="utf-8") if path.is_file() else None))
        self.calls.append({"argv": argv, "files": files, "listing": str(listing)})
        out = []
        for number, (_name, text) in enumerate(files, 1):
            if text is None or number in self.unreadable:
                out += [f"### {number} 1", "cannot read the file"]
            elif number in self.unwritten:
                out += [f"### {number} 3", "producer: kernel-3 reader", "1:1: form not written yet: a sign of no width"]
            elif self.refused_in in text:
                out += [f"### {number} 2", "producer: kernel-3 reader", self._refusal(text, self.refused_in).rstrip("\n")]
            else:
                out += [f"### {number} 0", "producer: kernel-3 reader"]
        return Done(0, ("\n".join(out) + "\n").encode("utf-8"))

    def __call__(self, argv, **kwargs):
        if argv[:5] == ["wsl.exe", "-d", "Ubuntu", "--exec", "sh"]:
            return self._many(argv)
        if self.on_exit is not None:
            answer = self.on_exit(argv)
            if answer is not None:
                return answer
        if argv[4] == "sha256sum":
            said = self.binary_sha or "0" * 64
            return Done(0, "".join(f"{said}  {name}\n" for name in argv[5:]).encode())  # the binary and its text
        name = argv[5]  # [wsl.exe, -d, Ubuntu, --exec, <binary>, <the file>]
        text = Path(windows(name)).read_text(encoding="utf-8")
        self.calls.append({"argv": argv, "files": [(name, text)]})
        if self.refused_in in text:
            return Done(0, ("### 1 2\nproducer: kernel-3 reader\n" + self._refusal(text, self.refused_in)).encode("utf-8"))
        return Done(0, b"### 1 0\nproducer: kernel-3 reader\n")
