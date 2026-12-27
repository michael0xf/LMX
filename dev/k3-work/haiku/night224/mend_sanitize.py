"""Mend 4 of night224 (haiku, 27 December 2026; the order of Opus): sanitizer runs with ASLR off, and a FATAL line as ERROR.

(a) cases.run: the sanitized runs of the instrument (translator, program, self-translation) go through `setarch x86_64 -R`. The sanitizers of
    this gcc and clang refuse the random addresses of the newer Linux («FATAL: ThreadSanitizer: unexpected memory mapping»), so the thread
    section checked nothing. The switch is a module variable cases.ASLR_OFF, set by the instrument only: the layouts section (continue_layouts.py,
    which calls the same run) keeps its own layouts (its non-fixed layouts must stay random; Opus, 27 December).
(b) instrument.one: a diagnostic line «FATAL: ... Sanitizer» means the sanitizer did not run: the status is ERROR, never REPORT.

Version 2 (27 December, after the first version went into the copies): it migrates the first version's cases.run block to the variable.
Usage: python3 -B mend_sanitize.py /tmp/k3-night224/scripts   (the night's own copies; a second run changes nothing).
"""
import sys
from pathlib import Path

CASES_ORIGINAL = (
    "def run(cmd, cwd, e, timeout=180):\n"
    "    try:\n"
)
CASES_V1 = (
    "def run(cmd, cwd, e, timeout=180):\n"
    "    # night224 (27 December): with WATCH_NO_ASLR=1 a run goes with ASLR off (setarch -R); TSan and MSan refuse the random mapping\n"
    "    if os.environ.get('WATCH_NO_ASLR') == '1':\n"
    "        cmd = ['setarch', 'x86_64', '-R'] + list(cmd)\n"
    "    try:\n"
)
CASES_V2 = (
    "# night224 (27 December): the sanitized runs of the instrument go with ASLR off (setarch -R); the instrument sets this, the layouts do not\n"
    "ASLR_OFF = False\n"
    "\n"
    "\n"
    "def run(cmd, cwd, e, timeout=180):\n"
    "    if ASLR_OFF:\n"
    "        cmd = ['setarch', 'x86_64', '-R'] + list(cmd)\n"
    "    try:\n"
)
INSTR_OLD = "        row['status'] = 'REPORT' if row['diagnostics'] else verdict\n"
INSTR_NEW = (
    "        # night224 (27 December): a FATAL line of a sanitizer means the sanitizer did not run: an ERROR, never a REPORT\n"
    "        fatal = any(str(m).lstrip().startswith('FATAL') and 'Sanitizer' in str(m)\n"
    "                    for ph in row['phases'].values() for m in ph.get('diagnostics', []))\n"
    "        row['status'] = 'ERROR' if fatal else ('REPORT' if row['diagnostics'] else verdict)\n"
)
MAIN_OLD = "def main():\n"
MAIN_NEW = (
    "def main():\n"
    "    # night224 (27 December): the sanitized runs go with ASLR off when the night says so (WATCH_NO_ASLR=1)\n"
    "    cases.ASLR_OFF = os.environ.get('WATCH_NO_ASLR') == '1'\n"
)


def replace_once(path, old, new):
    text = path.read_text(encoding='utf-8')
    count = text.count(old)
    if count != 1:
        return False, count
    path.write_text(text.replace(old, new, 1), encoding='utf-8')
    return True, 1


def mend_cases(path):
    text = path.read_text(encoding='utf-8')
    if 'ASLR_OFF = False' in text:
        return path.name + ': already applied (version 2)'
    if CASES_V1 in text:
        ok, count = replace_once(path, CASES_V1, CASES_V2)
        return path.name + ': version 1 migrated to version 2' if ok else path.name + ': version 1 anchor found ' + str(count) + ' times'
    ok, count = replace_once(path, CASES_ORIGINAL, CASES_V2)
    return path.name + ': applied (version 2)' if ok else path.name + ': anchor found ' + str(count) + ' times; nothing changed'


def mend_instrument(path):
    text = path.read_text(encoding='utf-8')
    out = []
    if 'a FATAL line of a sanitizer' in text:
        out.append('FATAL rule already applied')
    else:
        ok, count = replace_once(path, INSTR_OLD, INSTR_NEW)
        out.append('FATAL rule applied' if ok else 'FATAL anchor found ' + str(count) + ' times')
    text = path.read_text(encoding='utf-8')
    if 'cases.ASLR_OFF = os.environ' in text:
        out.append('ASLR switch already in main')
    else:
        ok, count = replace_once(path, MAIN_OLD, MAIN_NEW)
        out.append('ASLR switch added to main' if ok else 'main anchor found ' + str(count) + ' times')
    return path.name + ': ' + '; '.join(out)


def main(folder):
    d = Path(folder)
    print(mend_cases(d / 'cases.py'))
    print(mend_instrument(d / 'instrument.py'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
