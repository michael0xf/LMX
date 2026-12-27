"""Morning report of the night on kernel 224 (haiku, 26 Dec 2026; the order of Opus, 26 Dec).

How long each section really ran, by sections, beside what it found. night224_all.sh writes it to MORNING.txt at the end;
by hand: python3 -B morning224.py /tmp/k3-night224 (Python 3.10 in WSL: nothing newer is used here).
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

MODES = ('layouts', 'thread', 'memory', 'address')


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def number(folder):
    found = re.search(r'-(\d+)$', folder.name)
    return int(found.group(1)) if found else 0


def detail(inv, mode, case):
    base = inv / mode
    if not case or not base.exists():
        return 'no case folder'
    for path in base.rglob(str(case) + '.json'):
        data = load(path)
        if data is None:
            continue
        diagnostics = data.get('diagnostics') or []
        text = 'result ' + str(data.get('result', data.get('status')))
        text += ', diagnostics ' + str(len(diagnostics))
        if diagnostics:
            text += ': ' + str(diagnostics[0])[:200]
        return text
    return 'no case file'


def main(root):
    lines = []
    say = lines.append
    log = root / 'all.log'
    log_lines = log.read_text(encoding='utf-8', errors='replace').splitlines() if log.exists() else []
    say('night224 morning report (' + str(root) + ')')
    say('')
    say('## Start, end and the trial')
    for line in log_lines:
        if line.startswith('night224_all'):
            say('  ' + line)
    tries = {int(m.group(1)) for m in (re.match(r'trial (\d+):', line) for line in log_lines) if m}
    gate = sum(1 for line in log_lines if 'gate closed (75)' in line)
    say('  trial tries: ' + str(len(tries)) + '; refused by the gate (75): ' + str(gate))
    for line in log_lines:
        if re.match(r'trial \d+: (verdict|no verdict)', line):
            say('  ' + line)
    for trial in sorted(root.glob('trial-*'), key=number):
        case = load(trial / 'memory' / 'cases' / '@self.json')
        if case is not None:
            say('  ' + trial.name + ': status ' + str(case.get('status')) + ', result ' + str(case.get('result'))
                + ', seconds ' + str(case.get('seconds')) + ', diagnostics ' + str(len(case.get('diagnostics') or [])))
    say('')
    say('## The cycle, by sections (time is the checks that ran; refusals by the gate are counted apart)')
    seconds = defaultdict(float)
    statuses = defaultdict(Counter)
    refused = Counter()
    findings = []
    invocations = 0
    span = 0.0
    for inv in sorted((root / 'nights').glob('night-*'), key=lambda p: p.name):
        records = load(inv / 'night.json') or []
        if not records:
            continue
        invocations += 1
        previous = 0.0
        for rec in records:
            mode = str(rec.get('mode', '?'))
            status = str(rec.get('status', '?'))
            elapsed = float(rec.get('elapsed') or 0.0)
            statuses[mode][status] += 1
            if status == 'BUSY':
                refused[mode] += 1
            else:
                seconds[mode] += max(0.0, elapsed - previous)
            if status not in ('PASS', 'BUSY'):
                findings.append((inv.name, mode, str(rec.get('case')), status, detail(inv, mode, rec.get('case'))))
            previous = elapsed
        span += previous
    say('  invocations with records: ' + str(invocations) + '; the time of their checks: ' + str(round(span)) + ' s')
    for mode in MODES + tuple(sorted(set(statuses) - set(MODES))):
        if mode not in statuses:
            continue
        counts = ', '.join(str(k) + ' ' + str(v) for k, v in sorted(statuses[mode].items()))
        say('  ' + mode + ': ' + str(round(seconds[mode])) + ' s; statuses: ' + counts + '; refused by the gate: ' + str(refused[mode]))
    say('')
    say('## What it found (every check whose status is not PASS or BUSY)')
    if not findings:
        say('  none')
    for inv_name, mode, case, status, text in findings:
        say('  ' + inv_name + ' ' + mode + ' ' + case + ': ' + status + '; ' + text)
    say('')
    say('end of report')
    print('\n'.join(lines))


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/tmp/k3-night224'))
