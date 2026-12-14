#!/usr/bin/env python3
"""Generate current source rows and semantic contracts; never fabricate a dump.

The adjacent .expected files are historical receipts tied to their old source.
Kernel-3 must supply and review a new serialization before native golden tests
can run. Source regeneration cannot promote a pending result to PASS.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
HERE=ROOT/'tests/required_actual'


def generate():
    pending=json.loads((HERE/'expectations.pending.json').read_text())
    unit=(HERE/'required_actual.lm2').read_bytes()
    if hashlib.sha256(unit).hexdigest()!=pending['sha256']:
        raise ValueError('Review required_actual source and its pending observations')
    out=HERE/'rows'
    out.mkdir(exist_ok=True)
    rows=[]
    for case in pending['cases']:
        cid=case['id']
        if case['execution']!='NOT_RUN':
            raise ValueError('Changed source cannot inherit an execution receipt')
        pointer=cid=='explicit_null'
        place='SeenPtr' if pointer else 'Seen'
        member='pointer' if pointer else 'value'
        declaration='pointer :@ nil' if pointer else 'value :int -1'
        wrapper=f'\n{place}:\n    {declaration}\n\nWrap:\n    five:\n        {place}\\{member} := {case["entry"]}()\n'
        source=unit.decode()+wrapper
        path=out/(cid+'.lm2')
        path.write_text(source,encoding='utf-8',newline='\n')
        rows.append({'id':cid,'source':path.relative_to(ROOT).as_posix(),
            'source_sha256':hashlib.sha256(source.encode()).hexdigest(),
            'entry':'Wrap\\five','expected':case['expected'],
            'expectation_status':'PENDING_KERNEL3','execution':'NOT_RUN',
            'historical_stdout':{'path':f'tests/required_actual/rows/{cid}.expected',
                'source_revision':'c2ae59ed5577b1efef62b5d1340e9891d4e80a65',
                'use_as_current_oracle':False}})
    (out/'rows.pending.json').write_text(json.dumps({'revision':'2026-12-14',
        'schema':'lmx-required-current-rows-v2','cases':rows},ensure_ascii=False,indent=2)+'\n')
    (out/'rows.tsv').write_text('name\tkind\tsource\tpin\tentry\texpectation_status\n'+''.join(
        f'{row["id"]}\tgraph\t{row["source"]}\tNOT_RUN\t{row["entry"]}\tPENDING_KERNEL3\n'
        for row in rows))
    return len(rows)


if __name__=='__main__':
    print('current source rows:',generate(),'; native serialization and execution: NOT_RUN')
