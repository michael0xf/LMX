#!/usr/bin/env python3
"""Prepare the required cases for Astra, without reusing legacy printer snapshots."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def prepare():
    tests = json.loads((HERE / 'expectations.pending.json').read_bytes())
    original = (HERE / 'required_actual.lm2').read_bytes()
    digest = hashlib.sha256(original).hexdigest()
    if digest != tests['sha256']:
        raise ValueError('Review the incoming required_actual source and pending observations')
    code = original.decode('utf-8')
    replacements = [
        ('(2026-12-05)', '(Astra)', 1),
        ('int: entered 0', 'int: entered := 0', 1),
        ('int: value 9', 'int: value := 9', 3),
        ('int: value 21', 'int: value := 21', 1),
        ('int: source 20', 'int: source := 20', 1),
        ('int: member 1', 'int: member := 1', 1),
        (r'Observed\entered', r'Observed\int\entered', 10),
    ]
    # 17 is the outer parameter. An explicit 31 belongs to the first callee.
    # The second invocation has no actual of its own.
    for owner in ('RequiredCode', 'OrdinaryLexical'):
        replacements.append((rf'int: first {owner}\read(value := 17)',
                             'value := 17\n        ' + rf'int: first := {owner}\read(value := 31)', 1))
    for old, new, count in replacements:
        if code.count(old) != count:
            raise ValueError('Review required_actual fixture at ' + old)
        code = code.replace(old, new)

    tests.update(source='required_actual.lm2', revision='2026-12-13',
                 incoming_sha256=digest, sha256=hashlib.sha256(code.encode()).hexdigest())
    notes = {
        'retained_missing': 'The outer value 17 does not meet required on the second call.',
        'ordinary_lexical_retained': 'The second call obtains 17 from the active lexical owner. The first call received its own 31.'
    }
    for case in tests['cases']:
        if case['execution'] != 'NOT_RUN':
            raise ValueError('A changed source cannot inherit an execution result')
        if case['id'] in notes:
            case['note'] = notes[case['id']]
        outcome = case['expected']
        if r'Observed\entered' in outcome:
            outcome[r'Observed\int\entered'] = outcome.pop(r'Observed\entered')
        owner, method = case['entry'].split('\\')
        if f'\n{owner}:\n' not in code or f'\n    {method}:\n' not in code.split(f'\n{owner}:\n')[1].split('\n\n')[0]:
            raise ValueError('Missing entry ' + case['entry'])
    tests['validation'] = {'static': 'Reviewed substitutions, input digest and named entries.',
                           'runtime': 'NOT_RUN'}
    return code, tests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='new directory for the source and pending observations')
    args = parser.parse_args()
    code, tests = prepare()
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
        (args.output / tests['source']).write_bytes(code.encode())
        (args.output / 'expectations.pending.json').write_bytes(
            (json.dumps(tests, ensure_ascii=False, indent=2) + '\n').encode())
    print(json.dumps({'cases': len(tests['cases']), 'sha256': tests['sha256'], 'runtime': 'NOT_RUN'}))


if __name__ == '__main__':
    main()
