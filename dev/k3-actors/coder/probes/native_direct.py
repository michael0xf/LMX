"""A development probe, not the service: the native kernel-3 syntax checker of the machine (the binary the service's pin
names) run directly on files, whatever the state of the pin in their checkout.

Usage: native_direct.py <file> [<file> ...]
The service refuses its native route while the pin of the checkout is stale (a file of the checker's closure or the
translator changed); while a kernel file is being edited that is always so. The binary built from main stays the
reference for the SYNTAX of a file under development; this probe reads it and says which binary answered.
"""
import hashlib
from pathlib import Path
import subprocess
import sys

WSL, DISTRO, BINARY = "wsl.exe", "Ubuntu", "/opt/apps/lmx-syntax/syntax_check_kernel3"


def wsl_path(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


done = subprocess.run([WSL, "-d", DISTRO, "--exec", "sha256sum", BINARY], capture_output=True, text=True, timeout=60)
print("binary:", (done.stdout.split() or ["?"])[0][:16], BINARY)
for name in sys.argv[1:]:
    path = Path(name).resolve()
    done = subprocess.run([WSL, "-d", DISTRO, "--exec", "env", f"LMX_SYNTAX_FILE={wsl_path(path)}", BINARY],
                          capture_output=True, timeout=120)
    out = done.stdout.decode("utf-8", "replace").strip().replace("\r", "")
    print("%-52s exit %s  %s" % (path.name, done.returncode, out[:400].replace("\n", " | ")))
