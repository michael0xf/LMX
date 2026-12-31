LMX ABI 1 for embedded MicroPython on FreeDOS

This example embeds MicroPython v1.24.1 in a DJGPP program, linked to
the adjacent LIBLMX.A. It provides a limited Python dialect and an LMX
data adapter. It does not require a system Python on the DOS machine.
In the LMX directory use GET PYTHON and PYTEST to install and run
the prebuilt interpreter and adapter. To build your own version on
Linux, use a private copy of the upstream MIT-licensed sources.

https://github.com/micropython/micropython/archive/refs/tags/v1.24.1.tar.gz
SHA-256 a291173de1d680786a66dd2381805b6d134defaecea670a560dc7e7d8de540ad

In ABI/MPY run with GNU make, host Python 3 and the DJGPP cross tools
on PATH (i586-pc-msdosdjgpp-gcc 12.2).

    sh BUILD.SH /path/to/micropython-1.24.1

Copy LMXMP.EXE and CHECK.PY to DOS. Supply DPMI, e.g. CWSDPMI.EXE on
PATH. Run LMXMP CHECK.PY. Expected output includes count 42. Preserve
the upstream MicroPython license when distributing your linked host.
No interpreter sources or executables from third parties are in MPY.

LMXMP FILE.PY runs one local script under 65536 bytes. HOST.C shows how
to register the global lmx object in your own host. Pass strings to
lmx.get_long(document, key) and lmx.put_long(document, key, integer).
The latter returns a new document. Missing or non-integer reads raise
ValueError. Integer range is limited by the MicroPython configuration.
