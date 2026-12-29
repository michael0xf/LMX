"""Check the assembled L2 source tree, including newly added components."""
import re
import sys
from pathlib import Path

# Ignore comments and quoted data, including test sources inside the translator.
quoted = re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*')
rules = (
    (re.compile(r'\bMailGate\b'), {'mail_gate.lm2', 'post.lm2'}),
    (re.compile(r'\bmail_(?:bytes|native|native_until|pair|word_delta)\b'),
     {'mail_gate.lm2', 'platform.lm2'}),
    (re.compile(r'\b(?:pthread_(?:mutex|cond)\w*|\w*SRWLock\w*|\w*ConditionVariable\w*|'
                r'WaitOnAddress|WakeByAddress\w+|InterlockedExchangeAdd)\b', re.I),
     {'platform.lm2'}),
    (re.compile(r'\b__atomic_fetch_add_4\b'), {'platform.lm2', 'atomic_doors.lm2'}),
)


def violations(name, content):
    for number, line in enumerate(content.splitlines(), 1):
        code = quoted.sub(' ', line)
        for pattern, allowed in rules:
            match = pattern.search(code)
            if match and name not in allowed:
                yield f'{name}:{number}: {match.group(0)} outside {", ".join(sorted(allowed))}'


def check(kernel):
    failed = False
    for unit in ('post.lm2', 'platform.lm2', 'mail_gate.lm2'):
        if not (kernel / unit).is_file():
            print(f'missing {kernel / unit}', file=sys.stderr)
            failed = True
    files = sorted(kernel.rglob('*.lm2'))
    for source in files:
        for error in violations(source.relative_to(kernel).as_posix(), source.read_text(encoding='utf8')):
            print(error, file=sys.stderr)
            failed = True
    if not failed:
        print(f'mail boundary: {len(files)} L2 files PASS')
    return int(failed)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('usage: python3 check-boundary.py PATH/TO/kernel')
    sys.exit(check(Path(sys.argv[1])))
