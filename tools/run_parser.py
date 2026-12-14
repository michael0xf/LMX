"""Run exact P0 contracts; pending repair contracts never become exit-only PASS.

Exit 2 means the suite contains unexecuted pending cases. Archived stdout is
evidence for its original source revision, not an oracle for migrated input.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]

def pending_reason(expect, source_record=None, profile='current'):
    status=expect.get('expectation_status','')
    if status.startswith(('PENDING', 'NOT_RUN')):
        return status
    if profile!='current' and source_record and source_record.get('revised_by'):
        return 'HISTORICAL_SOURCE_REVISED'
    if not any(key in expect for key in ('stdout_exact','stdout_file','diagnostic','stdout_contains')):
        return 'MISSING_EXACT_EXPECTATION'
    return None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--parser',type=Path,required=True)
    ap.add_argument('--profile',choices=['historical','previous-l1','current'],default='historical')
    ap.add_argument('--output',type=Path,default=ROOT/'build/parser')
    args=ap.parse_args()
    exe=args.parser.resolve(strict=True)
    records=json.loads((ROOT/'provenance/parser-tests.json').read_text(encoding='utf-8'))['files']
    records_by_path={record['path']:record for record in records}
    def lookup(stage,path):
        matches=[r for r in records if any(o['stage']==stage and o['path']==path for o in r['origins'])]
        if len(matches)!=1:raise ValueError(f'Expected one source for {stage}:{path}, found {len(matches)}')
        return ROOT/matches[0]['path']
    env=os.environ.copy()
    args.output.mkdir(parents=True,exist_ok=True)
    report={'profile':args.profile,'parser':str(exe),'parser_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'cases':[]}
    divergences={}
    if args.profile=='previous-l1':
        div_path=ROOT/'tests/parser/previous-l1/divergences.json'
        if div_path.exists():
            for entry in json.loads(div_path.read_text(encoding='utf-8')):
                name=entry['name'].replace('\\','/')
                if name in divergences:
                    raise ValueError(f'Duplicate divergence map entry: {name}')
                divergences[name]=entry
    if args.profile=='current':
        inputs=json.loads((ROOT/'tests/parser/current/expectations.json').read_text(encoding='utf-8'))
    else:
        inputs=[]
        manifest=lookup('03-l1','tests/l1/legacy_p0_manifest.txt').read_text(encoding='utf-8-sig')
        for line in manifest.splitlines():
            if not line.strip() or line.startswith('#'):continue
            path,exitcode,*tail=line.split(maxsplit=2)
            note=tail[0] if tail else ''
            path=path.replace('\\','/')
            key=path.replace('/','_')
            base='tests/l1/goldens/printTree.lm0/'+key
            expected_exit=int(exitcode)
            golden_exit=int(lookup('03-l1',base+'.exit').read_text(encoding='utf-8-sig').strip())
            if golden_exit!=expected_exit:raise ValueError(f'Imported golden/manifest disagree: {path}')
            expectation={'path':str(lookup('03-l1',path).relative_to(ROOT)),'exit':expected_exit,'name':path}
            override=re.search(r'root_exit=(\d+)',note)
            if args.profile=='previous-l1' and override:
                expectation['exit']=int(override.group(1))
                diag=re.search(r'root_diag=(\d+@\d+:\d+)',note)
                expectation['diagnostic']=diag.group(1) if diag else '32@'
            elif expected_exit==0:
                expectation['stdout_file']=str(lookup('03-l1',base+'.stdout').relative_to(ROOT))
            else:
                expectation['diagnostic']=lookup('03-l1',base+'.p0').read_text(encoding='utf-8-sig').strip()
            if args.profile=='previous-l1' and path in divergences:
                if 'stdout_file' not in expectation:
                    raise ValueError(f'Divergence map name not a stdout case in manifest: {path}')
                entry=divergences[path]
                imported=ROOT/expectation['stdout_file']
                diverged=ROOT/entry['stdout_file']
                if diverged.read_bytes()==imported.read_bytes():
                    raise ValueError(f'Stale divergence golden byte-equal to imported: {path}')
                expectation['stdout_file']=str(Path(entry['stdout_file']))
                expectation['diverged']=True
            inputs.append(expectation)
        if args.profile=='previous-l1':
            manifest_names={e['name'].replace('\\','/') for e in inputs}
            for name in divergences:
                if name not in manifest_names:
                    raise ValueError(f'Divergence map name not in manifest: {name}')
    for i,expect in enumerate(inputs):
        source=ROOT/expect['path']
        case={'name':expect.get('name',expect['path']),'expected_exit':expect['exit']}
        pending=pending_reason(expect,records_by_path.get(expect['path']),args.profile)
        if pending:
            case.update(status=pending,passed=None,executed=False)
            report['cases'].append(case)
            continue
        if expect.get('diverged'):
            case['diverged']=True
        try:
            expected_hash=expect.get('source_sha256')
            if expected_hash and hashlib.sha256(source.read_bytes()).hexdigest()!=expected_hash:
                case.update(passed=False,status='SOURCE_HASH_MISMATCH',executed=False)
                report['cases'].append(case)
                continue
            run=subprocess.run([str(exe),str(source)],cwd=ROOT,env=env,capture_output=True,timeout=15)
            case['executed']=True
            case['exit']=run.returncode
            (args.output/f'{i:04d}.stdout').write_bytes(run.stdout)
            (args.output/f'{i:04d}.stderr').write_bytes(run.stderr)
            ok=run.returncode==expect['exit']
            if 'stdout_file' in expect:
                # Line endings are not part of the golden: C stdout in text mode emits CRLF on Windows, the
                # repository is LF everywhere (author, 2026-09-27); compare both sides normalised.
                ok=ok and run.stdout.replace(b'\r\n',b'\n')==(ROOT/expect['stdout_file']).read_bytes().replace(b'\r\n',b'\n')
            if 'diagnostic' in expect:
                match=re.search(rb'P0 parse error (\d+) at (\d+):(\d+)',run.stderr)
                diagnostic=(match[1]+b'@'+match[2]+b':'+match[3]).decode() if match else ''
                case['diagnostic']=diagnostic
                ok=ok and (diagnostic==expect['diagnostic'] or (expect['diagnostic']=='32@' and diagnostic.startswith('32@')))
            for text in expect.get('stdout_contains',[]):
                ok=ok and text.encode('utf-8') in run.stdout
            if 'stdout_exact' in expect:
                actual=run.stdout.decode('utf-8').replace('\r\n','\n')
                ok=ok and actual==expect['stdout_exact']
            case['passed']=bool(ok)
            case['status']='PASS' if ok else 'FAIL'
        except subprocess.TimeoutExpired:
            case.update(passed=False,status='FAIL',executed=True,error='timeout')
        report['cases'].append(case)
    report['passed']=sum(c['passed'] is True for c in report['cases'])
    report['failed']=sum(c['passed'] is False for c in report['cases'])
    report['pending']=sum(c['passed'] is None for c in report['cases'])
    report['diverged']=sum(1 for c in report['cases'] if c.get('passed') and c.get('diverged'))
    (args.output/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    if args.profile=='previous-l1':
        print(f'{args.profile}: {report["passed"]} passed ({report["diverged"]} diverged as recorded), {report["failed"]} failed, {report["pending"]} pending')
        for case in report['cases']:
            if case.get('passed') and case.get('diverged'):
                print('DIVERGED', case['name'])
    else:
        print(f'{args.profile}: {report["passed"]} passed, {report["failed"]} failed, {report["pending"]} pending')
    for case in report['cases']:
        if case['passed'] is False:print('FAIL',case['name'],case.get('exit'),case.get('diagnostic',''))
    if report['pending']:
        print('Pending cases were not executed; report.json records the reason for every case.')
    raise SystemExit(1 if report['failed'] else 2 if report['pending'] else 0)

if __name__=='__main__':main()
