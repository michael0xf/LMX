"""Lets a test of the Windows route (wsl.exe, /mnt paths) run on any system: the command built is the one of Windows."""
import re
from unittest import mock

from tools.lmx_dev import host, native_syntax


def as_windows(case) -> None:
    """For the rest of the test host.py answers as on Windows. On Windows itself nothing differs. Elsewhere a temporary root
    has no drive letter, so an absolute POSIX path stands in for one; what is not absolute is refused as before."""
    real = host.wsl_path

    def mapped(value):
        text = str(value)
        return "/mnt/stand-in" + text if text.startswith("/") else real(text)

    for target, name, value in ((host, "windows", lambda: True), (host, "macos", lambda: False),
                                (host, "wsl_path", mapped), (native_syntax, "wsl_path", mapped)):
        patch = mock.patch.object(target, name, value)
        patch.start()
        case.addCleanup(patch.stop)
