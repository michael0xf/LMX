#!/usr/bin/env python3
"""Prepare the already repaired required cases without historical substitutions."""
import argparse
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def prepare():
    cases=json.loads((HERE/'expectations.pending.json').read_text())
    source=(HERE/'required_actual.lm2').read_text()
    if hashlib.sha256(source.encode()).hexdigest()!=cases['sha256']:
        raise ValueError('Review source and pending contract hashes before preparing cases')
    for case in cases['cases']:
        if case['execution']!='NOT_RUN':
            raise ValueError('A current source cannot inherit a historical execution receipt')
        owner,method=case['entry'].split('\\')
        if f'\n{owner}:\n' not in source or f'\n    {method}:\n' not in source:
            raise ValueError('Missing entry '+case['entry'])
    return source,cases


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    source,cases=prepare()
    if args.output:
        args.output.mkdir(parents=True,exist_ok=False)
        (args.output/'required_actual.lm2').write_text(source)
        copy=dict(cases,source='required_actual.lm2')
        (args.output/'expectations.pending.json').write_text(json.dumps(copy,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'cases':len(cases['cases']),'sha256':cases['sha256'],
        'source_profile':'repair-2026-12-14','runtime':'NOT_RUN'}))


if __name__=='__main__':
    main()
