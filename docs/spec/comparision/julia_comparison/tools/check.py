#!/usr/bin/env python3
"""Ограниченная текстовая проверка и независимый oracle ожиданий; не runtime."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import copy, hashlib, json, re, shutil
from functools import reduce

def check_lmx(path):
    """Bounded format checks; DATA/CODE dedents need no explicit closer."""
    errors=[];stack=[];quote=None;escaped=False
    for number,line in enumerate(path.read_text().splitlines(),1):
        if '\t' in line:errors.append(f'{number}: tab indentation')
        if not line.strip():
            continue
        body=[];i=0
        while i<len(line):
            char=line[i]
            if quote:
                if escaped:escaped=False
                elif char=='\\' and quote!='`':escaped=True
                elif char==quote:
                    if quote=='`' and i+1<len(line) and line[i+1]=='`':i+=1
                    else:quote=None
                body.append(' ')
            elif char=='#':break
            elif char in ('"',"'",'`'):
                quote=char;body.append(' ')
            else:
                body.append(char)
                if char in '([{':stack.append((char,number))
                elif char in ')]}':
                    if not stack or stack[-1][0]!={')':'(',']':'[','}':'{'}[char]:errors.append(f'{number}: unmatched {char}')
                    else:stack.pop()
            i+=1
        code=''.join(body).rstrip()
        if not code.strip():continue
        indent=len(line)-len(line.lstrip())
        if indent%4:errors.append(f'{number}: indentation {indent}')
    if stack:errors.append('unclosed brackets '+repr(stack))
    if quote:errors.append('unclosed literal '+quote)
    return errors

def logical(ident,a):
    if ident=='J01':
        if a[2]==0:raise ValueError('zero_step')
        return list(range(*a))
    if ident=='J02':
        xs,lo,hi=a
        if not 0<=lo<=hi<=len(xs):raise ValueError('bounds')
        return xs[lo:hi]
    if ident=='J03':return list(dict.fromkeys(a[0][::-1]))
    if ident=='J04':
        if len(a[0])!=len(a[1]):raise ValueError('shape')
        return [x for x,m in zip(*a) if m!=0]
    if ident=='J05':return sum((x-a[1])**2 for x in a[0])
    if ident=='J06':return list(dict.fromkeys(x for x in a[0] if x%2!=0))
    if ident=='J07':return reduce(lambda balance,amount:max(balance-amount,0),a[0],a[1])
    if ident=='J08':
        out=[a[1]]
        for x in a[0]:out.append(out[-1]+x)
        return [balance for balance in out if balance<0]
    if ident=='J09':return sum(max(required-available,0) for required,available in zip(*a))
    if ident=='J10':
        if len(a[0])!=len(a[1]):raise ValueError('shape')
        return [score for x,y in zip(a[0],a[1]) if (score:=2*x+y*y)>=a[2]]
    if ident=='J11':return list(dict.fromkeys(y for x in a[0] for y in (x-1,x,x+1) if y>=0))
    if ident=='J12':
        out={}
        for x in dict.fromkeys(a[0]):out.setdefault('true' if x%2 else 'false',[]).append(x)
        return out
    if ident=='J13':return any(x>a[1] and y>a[1] for x,y in zip(a[0],a[0][1:]))
    if ident=='J14':return len(a[0])==len(a[1]) and all(0<required<=available for required,available in zip(*a))
    if ident=='J15':
        for i,x in enumerate(a[0]):
            if x>a[1]:return {'present':True,'value':i}
        return {'present':False}
    if ident=='J16':return 1000*sum(a[1]<=x<=a[2] for x in a[0])//len(a[0]) if a[0] else 0
    if ident=='J17':
        a[0].extend(a[1])
        drop=len(a[0])-a[2]
        if drop>0:del a[0][:drop]
        return {'returned':a[0],'target':a[0],'same_target':True}
    if ident=='J18':
        target,lo,hi,values=a
        if not 0<=lo<=hi<=len(target):raise ValueError('bounds')
        removed=target[lo:hi];target[lo:hi]=values
        return {'removed':removed,'target':target}
    if ident=='J19':return [sum(value-a[1] for value in column) for column in zip(*a[0])]
    if ident=='J20':return sorted(a[0],key=lambda x:x['key'])[:a[1]]
    if ident=='J21':return list(dict.fromkeys(value for part in a[0] for value in part))
    if ident=='J22':return ''.join(c for c in a[0] if '0'<=c<='9')[-4:]
    if ident=='J23':return [value for part in a[0] for value in part][::-1]
    if ident=='J24':return [[x,y] for x in a[0] for y in a[1] if x+y<=a[2]]
    if ident=='J25':
        xs,gain,bias,limit=a
        calibrated=[gain*x+bias for x in xs]
        return [x for x in calibrated if x>=limit]
    if ident=='J26':
        values,count,newest_first=a
        if count<0:raise ValueError('negative_count')
        n=min(count,len(values))
        window=values[len(values)-n:]
        return window[::-1] if newest_first!=0 else window
    if ident=='J27':
        values,next_value=a
        previous=list(values)
        values[1:]=previous[:-1]
        if values:values[0]=next_value
        return {'mask':[int(x==old) for x,old in zip(values,previous)],'values':values}
    raise AssertionError(ident)

def main():
    from rebuild import metrics, production, closure, COMPONENTS, R
    from lmx_style_variants import get_variants, validate_variants
    data=json.loads((R/'examples.json').read_text());errors=[];checks=[];expectations=[]
    assert len(data['examples'])==data.get('expected_client_count',24) and len(data['implementations'])==4
    current=production()
    stats=json.loads((R/'statistics.json').read_text());by_stats={(x['id'],x['language']):x for x in stats['rows']}
    by_style={(x['id'],x['style']):x for x in stats['comparison_rows']}
    for item in data['examples']+data['implementations']:
        for language,key in [('LMX','lmx'),('Julia','foreign')]:
            before = len(errors)
            path=R/item['source_files'][key]
            if path.read_text()!=item[key]:errors.append(item['id']+' source mismatch '+language)
            for metric,value in metrics(item[key]).items():
                if by_stats[item['id'],language][metric]!=value:errors.append(item['id']+' metric mismatch '+metric)
            checks.append({'id':item['id'],'language':language,'check':'source_json_statistics_equal',
                           'status':'PASS' if len(errors) == before else 'FAIL'})
        if 'production_definitions' in item:
            for owner in item['production_definitions']:
                if hashlib.sha256(current[owner['name']]['code'].encode()).hexdigest()!=owner['sha256']:errors.append('Production source drift '+owner['name'])
        else:
            errors.extend(item['id']+': '+error for error in validate_variants(item,R))
            markdown=(R/(item['id']+'_comparision.md')).read_text()
            if hashlib.sha256(item['foreign'].encode()).hexdigest() != item['foreign_sha256']:
                errors.append(item['id'] + ': stale Julia SHA-256')
            for style,variant in get_variants(item):
                before = len(errors)
                if hashlib.sha256(variant['code'].encode()).hexdigest() != variant['source_sha256']:
                    errors.append(item['id'] + ': ' + style + ' stale LMX SHA-256')
                row=by_style.get((item['id'],style),{})
                for metric,value in variant['metrics'].items():
                    if row.get(metric)!=value:errors.append(item['id']+': '+style+' full-source statistic '+metric)
                if '```lmx\n'+variant['code']+'```' not in markdown:
                    errors.append(item['id']+': '+style+' Markdown source mismatch')
                checks.append({'id':item['id'],'style':style,'source':variant['source_file'],
                               'check':'paired_source_json_md_metrics','runtime_execution':'NOT_RUN',
                               'status':'PASS' if len(errors) == before else 'FAIL'})
            for name in item['core_functions']:
                if not (R/item['implementation_links'][name]).is_file():errors.append(item['id']+' uncovered core '+name)
            if re.search(r'Julia(?:Ordered|Array|Mutation|OrderGroup)Reference|include\(|library_comparisons',item['foreign']):errors.append(item['id']+' custom library imported by client')
            if item['alternatives']:errors.append(item['id']+' unreviewed alternative')
            cases=[{'inputs':list(item['inputs'].values()),'expected':item['expected']}]+item['semantic_cases']
            for number,case in enumerate(cases):
                try:
                    observed=logical(item['id'],copy.deepcopy(case['inputs']))
                    okay='error' not in case and observed==case['expected']
                except ValueError as err:
                    observed={'error':str(err)};okay=str(err)==case.get('error')
                if not okay:errors.append(item['id']+' expectation mismatch '+str(number))
                expectations.append({'example':item['id'],'case':number,'status':'PASS' if okay else 'FAIL','observed':observed})
    dep_report=json.loads((R/'validation/implementation_dependencies.json').read_text())
    for definition in dep_report['definitions']:
        name=definition['name']
        if name not in current or hashlib.sha256(current[name]['code'].encode()).hexdigest()!=definition['sha256']:
            errors.append('Shared production source drift '+name)
    lmx_paths=list((R/'source/lmx').rglob('*.lm3'))+list((R/'library_comparisons').glob('*.lmx'))
    for path in sorted(lmx_paths):
        found=check_lmx(path)
        errors.extend(str(path.relative_to(R))+': '+x for x in found)
        checks.append({'source':path.relative_to(R).as_posix(),'check':'literal_bracket_indent','status':'FAIL' if found else 'PASS','errors':found})
    cases_json=json.loads((R/'validation/semantic_cases.json').read_text())
    if len(cases_json['cases'])!=len(expectations):errors.append('Cases count mismatch')
    # Check the two test drivers against all declared clients and libraries.
    clients = (R/'validation/run_clients.jl').read_text()
    libraries = (R/'validation/run_implementations.jl').read_text()
    if re.findall(r'@testset "(J[0-9]+)" begin', clients) != [item['id'] for item in data['examples']]:
        errors.append('Julia test driver differs from client list')
    if clients.count('Base.invokelatest(call, args...)') != len(expectations):
        errors.append('Julia test driver case count differs')
    for item in data['implementations']:
        source = Path(item['source_files']['foreign'])
        if f'include(joinpath(COMPARE, "{source.name}"))' not in libraries:
            errors.append(item['id'] + ': missing Julia test module')
    # Check concrete local links.
    for path in R.rglob('*.md'):
        text=path.read_text()
        for target in re.findall(r'\]\(([^)]+)\)',text):
            if '://' in target or target.startswith('#'):continue
            plain=target.split('#')[0]
            if not (path.parent/plain).exists():errors.append(str(path.relative_to(R))+': missing local link '+plain)
    report={'status':'FAIL' if errors else 'PASS','edition':'2026-12-13','scope':'Static source/metrics/provenance checks plus Python logical expectation oracle; not Julia/LMX execution or P0.','checks':checks,'errors':errors,'logical_cases_checked':len(expectations),'lmx_source_files_checked':len(lmx_paths),'lmx_parser_execution_for_changed_sources':'NOT_RUN','julia_executable':shutil.which('julia'),'julia_execution':'NOT_RUN','lmx_execution':'NOT_RUN'}
    (R/'validation/check_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    (R/'validation/python_expectation_check.json').write_text(json.dumps({'status':'PASS' if all(x['status']=='PASS' for x in expectations) else 'FAIL','kind':'logical expectations in Python, not language execution','cases':expectations},ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':report['status'],'checks':len(checks),'cases':len(expectations),'errors':errors},ensure_ascii=False))
    if errors:raise SystemExit(1)
if __name__=='__main__':main()
