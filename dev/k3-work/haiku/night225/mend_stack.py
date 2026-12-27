"""Mend 6 of night225 (haiku, 27 December 2026; Opus's order): the memory section runs with an unlimited stack.

A frame under MemorySanitizer is several times larger, and the translator's walk is deep (Opus, 27 December). Only the instrument's memory
mode sets cases.STACK_UNLIMITED; the thread, address and layouts sections keep the normal 8 MB, since a deep stack there is a finding of its own.
The stack wrapper is applied before the ASLR wrapper, so the final command is: setarch x86_64 -R sh -c 'ulimit -s unlimited && exec ...' ...

Usage: python3 -B mend_stack.py <scripts folder>   (the night's own copies; a second run changes nothing).
"""
import sys
from pathlib import Path

CASES_OLD = "ASLR_OFF = False\n\n\ndef run(cmd, cwd, e, timeout=180):\n    if ASLR_OFF:\n"
CASES_NEW = (
    "ASLR_OFF = False\n"
    "# night225 (27 December, Opus): the memory section runs with an unlimited stack (a frame under MemorySanitizer is several times larger)\n"
    "STACK_UNLIMITED = False\n"
    "\n"
    "\n"
    "def run(cmd, cwd, e, timeout=180):\n"
    "    if STACK_UNLIMITED:\n"
    "        cmd = ['sh', '-c', 'ulimit -s unlimited && exec \"$@\"', 'sh'] + list(cmd)\n"
    "    if ASLR_OFF:\n"
)
INSTR_OLD = "    a = p.parse_args()\n"
INSTR_NEW = INSTR_OLD + "    cases.STACK_UNLIMITED = a.mode == 'memory'  # night225 (27 December): only the memory section\n"


def replace_once(path, old, new):
    text = path.read_text(encoding='utf-8')
    count = text.count(old)
    if count != 1:
        return False, count
    path.write_text(text.replace(old, new, 1), encoding='utf-8')
    return True, 1


def mend_cases(path):
    text = path.read_text(encoding='utf-8')
    if 'STACK_UNLIMITED = False' in text:
        return path.name + ': already applied'
    ok, count = replace_once(path, CASES_OLD, CASES_NEW)
    return path.name + (': applied' if ok else ': anchor found ' + str(count) + ' times; nothing changed')


def mend_instrument(path):
    text = path.read_text(encoding='utf-8')
    if 'cases.STACK_UNLIMITED = a.mode' in text:
        return path.name + ': already applied'
    ok, count = replace_once(path, INSTR_OLD, INSTR_NEW)
    return path.name + (': applied' if ok else ': anchor found ' + str(count) + ' times; nothing changed')


def main(folder):
    d = Path(folder)
    print(mend_cases(d / 'cases.py'))
    print(mend_instrument(d / 'instrument.py'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
