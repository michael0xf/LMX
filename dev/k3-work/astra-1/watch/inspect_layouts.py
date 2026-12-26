"""Read a live or completed table. Exit 0 means the evidence is consistent."""
from collections import Counter
from pathlib import Path
import re
import argparse
import json
import cases


def read(path):
    return json.loads(path.read_text())


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def verify(entry, details):
    if entry['exit'] == 0:
        for name in ('lmx.c','lmx.lmx'):
            require(len(entry[name]) == 64 and bytes.fromhex(entry[name]),details)
    else:
        require('refusal' in entry,details)


def same_diagnostic_at_source(old, observed, src):
    """Only match an absolute TemporaryDirectory source prefix on line starts."""
    if old.get('exit',0) <= 0 or old.get('exit') != observed.get('exit'):
        return False
    old_msg=old.get('refusal','')
    # The legacy driver uses tmpXXXXXXXX. The serial runner uses work-XXXXXXXX.
    prefix=r'^(/[^\n:]*?/(?:tmp|work-)[a-z0-9_]{8}/s/)'
    match=re.search(prefix,old_msg,flags=re.M)
    if not match or not re.fullmatch(r'/[^\n:]*/tmp[a-z0-9_]{8}/s/',src+'/'):
        return False
    projected=re.sub('^'+re.escape(match[1]),lambda m:src+'/',old_msg,flags=re.M)
    return projected==observed.get('refusal')


def verified_pair(ref, check):
    if check['observed']==ref['baseline']:
        return True
    same=check.get('same_source',{})
    return (same.get('runs')==len(check.get('comparison_layouts',[]))==5
            and same.get('status')=='PASS' and same.get('different')=={}
            and same.get('baseline')==check['observed']
            and same_diagnostic_at_source(ref['baseline'],check['observed'],check['src']))


def summarize(out, extra):
    plan=read(out/'plan.json')
    order=plan['cases']
    require(len(set(order))==len(order),'duplicate case in plan')
    if extra:
        require(read(extra/'plan.json')['source']==plan,'different plan for spacing')
    done,spaced=Counter(),Counter()
    pending=[]
    mismatch=[]
    for name in order:
        p=out/'cases'/(name+'.json')
        if not p.exists():
            pending.append(name)
            continue
        row=read(p)
        require(row['case']==name and row['runs']==len(plan['layouts']),name)
        verify(row['baseline'],name)
        if row['status']=='PASS':
            require(not row['different'] and row.get('generated',{}).get('status','PASS')=='PASS',name)
        else:
            mismatch.append(name)
        done[row['status']]+=1
        if not extra: continue
        q=extra/'cases'/p.name
        if not q.exists(): continue
        check=read(q)
        require(check['case']==name and check['reference']==cases.sha(p),name)
        require(check['calls']>0,name)
        verify(check['observed'],name)
        if check['status']=='PASS':
            require(verified_pair(row,check),name)
            if 'same_source' in check:
                require(check['comparison_layouts']==plan['layouts'],name)
            if 'generated' in row:
                require(check['generated']['observed']==row['generated']['baseline'],name)
        else:
            mismatch.append(name)
        spaced[check['status']]+=1
    return dict(total=len(order), primary=dict(done), remaining=len(pending),next=pending[:1],
                spacing=dict(spaced),spacing_remaining=len(order)-sum(spaced.values()),
                differences=sorted(set(mismatch)))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    parser.add_argument('extra',type=Path,nargs='?')
    args=parser.parse_args()
    print(json.dumps(summarize(args.out,args.extra),indent=2))
