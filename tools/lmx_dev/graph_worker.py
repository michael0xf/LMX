"""Fresh-process reader of bootstrap graphs; no LMX or C program execution."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def diagnostic(error, file, phase):
    return {'file':file,'line':getattr(error,'line',1),'column':getattr(error,'column',1),
            'message':getattr(error,'message',str(error)),'code':'bootstrap','phase':phase}


def os_targets(sources,primary):
    """The targets, besides the primary one, that choose the os: branches the sources name.

    A target chooses the branch with its own name; every target that names no branch chooses the default
    branch, so the default is added only when the primary target is itself a branch name.
    """
    from syntax import parse_source
    names=set()
    def walk(statements):
        for stmt in statements:
            tokens=stmt.tokens
            if len(tokens)==2 and tokens[0].text=='os' and tokens[1].text==':':
                for branch in stmt.children:
                    if len(branch.tokens)==2 and branch.tokens[1].text==':':names.add(branch.tokens[0].text)
            walk(stmt.children)
    for name,text in sources:walk(parse_source(text,name))
    return sorted(n for n in names if n!=primary and (n!='default' or primary in names))


def build(request):
    from catalogue import export_graph
    from syntax import BootstrapError, parse_source
    from bootstrap import read_source_files
    sources, raw_hashes = read_source_files([(name,Path(request['root'],name)) for name in request['sources']])
    phase=request.get('phase','syntax'); errors=[]; trees={}; program=backend=None; programs=[]
    if phase!='syntax':
        try:
            from compiler import Backend
            from flow import validate_entry
            from model import Scope,analyze,resolve
            from numeric import NumericABI
            abi=NumericABI.for_model(request['data_model'])
            program=analyze(sources,abi=abi,entry=request['entry'],target_os=request['target_os'],
                            source_raw_hashes=raw_hashes)
            programs=[program]
            entries=[]
            for root in program.roots:
                try:
                    found=resolve(root,request['entry'],program)
                    if isinstance(found,Scope) and found.is_method and found not in entries:entries.append(found)
                except BootstrapError:pass
            if len(entries)!=1:raise ValueError('The explicit entry must identify exactly one supported method body')
            validate_entry(program,entries[0])
            backend=Backend(program,abi)
            backend.compile(entries[0],[],capture_graph=True)
        except (BootstrapError,ValueError) as error:
            errors.append(diagnostic(error,getattr(error,'source',sources[0][0]),phase))
            program=backend=None; programs=[]
        # This operation projects only the completed primary translation.
        # Other targets have independent physical graphs and need their own
        # translation/result; analysis alone must not inherit these slots.
    if program is None:
        for name,text in sources:
            try:trees[name]=parse_source(text,name)
            except BootstrapError as error:errors.append(diagnostic(error,name,'syntax'))
    export=export_graph(sources,program,backend,trees=None if program else trees,diagnostics=errors,
                        phase=phase if program is not None else 'syntax',programs=programs if program is not None else None)
    result={'result':'rejected' if errors else 'passed','export':export,'diagnostics':errors}
    if program is not None:
        # The export and receipt share the evidence generated from the same
        # completed GraphBuildResult; no pair is inferred from the request.
        result['targetCoverage'] = export['targetCoverage']
    return result


def blocks(text):
    anchor=''; fence=None; body=[]; start=0; found=[]
    for line_number,line in enumerate(text.splitlines(keepends=True),1):
        if fence is not None:
            if re.match(r'^ {0,3}'+re.escape(fence[0])+r'{'+str(fence[1])+r',}\s*$',line):
                if fence[2] in ('lmx','lm2','lm3'):
                    found.append({'line':start,'anchor':anchor,'language':fence[2], 'text':''.join(body)})
                fence=None;body=[]
            else:
                body.append(line)
            continue
        explicit=re.search(r'<a\s+(?:id|name)=["\']([^"\']+)["\']\s*>',line)
        if explicit:anchor=explicit[1]
        heading=re.match(r'^#{1,6}\s+(.+?)\s*#*\s*$',line)
        if heading and not explicit:
            # Explicit anchors immediately above headings remain authoritative.
            if line_number==1 or not re.search(r'<a\s+(?:id|name)=',text.splitlines()[line_number-2]):
                anchor=re.sub(r'[^\w\- ]','',heading[1].lower()).replace(' ','-')
        opening=re.match(r'^ {0,3}(`{3,}|~{3,})\s*([^\s`]*)[^\n]*$',line)
        if opening:
            fence=(opening[1][0],len(opening[1]),opening[2].lower());start=line_number+1;body=[]
    return found


def examples(request):
    from syntax import BootstrapError,parse_source
    root=Path(request['root']); items=[]
    exceptions_path=root/'tools/lmx_dev/doc_examples.json'
    exceptions=json.loads(exceptions_path.read_text(encoding='utf-8')) if exceptions_path.is_file() else {'examples':[]}
    listed=exceptions.get('examples',[]) if isinstance(exceptions,dict) else exceptions
    used=set()
    for name in request['sources']:
        text=(root/name).read_text(encoding='utf-8-sig')
        for block in blocks(text):
            body=block.pop('text');sha=hashlib.sha256(body.encode()).hexdigest()
            item=dict(block,file=name,sha256=sha,diagnostics=[])
            expected=next((i for i,r in enumerate(listed) if r.get('file')==name and r.get('anchor')==block['anchor'] and r.get('sha256')==sha),None)
            try:
                parse_source(body,name)
                item['status']='accepted'
            except BootstrapError as error:
                item['status']='refused'
                diag=diagnostic(error,name,'syntax');diag['line']+=block['line']-1;item['diagnostics']=[diag]
            if expected is not None:
                used.add(expected)
                declared=listed[expected]
                wanted=declared.get('expected','refused')
                message=declared.get('messageContains','')
                item['expected']=wanted
                item['matchesExpectation']=(item['status']==wanted and (not message or any(message in d['message'] for d in item['diagnostics'])))
            else:item['matchesExpectation']=item['status']=='accepted'
            items.append(item)
    stale=[dict(entry,issue='Exception does not match a current block hash') for i,entry in enumerate(listed) if i not in used and entry.get('file') in request['sources']]
    return {'result':'passed' if not stale and all(i['matchesExpectation'] for i in items) else 'rejected',
            'items':items,'staleExceptions':stale,'coverage':'Syntax of fenced lmx/lm2/lm3 examples only; text fences are ignored. No execution or full semantic admission.'}


def read_revision(root,rev,name):
    environment=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
    result=subprocess.run(['git','cat-file','blob',rev+':'+name],cwd=root,capture_output=True,env=environment)
    if result.returncode:
        check=subprocess.run(['git','ls-tree','--name-only',rev,'--',name],cwd=root,capture_output=True,env=environment)
        if check.returncode==0 and not check.stdout.strip():return None
        raise ValueError('Cannot read '+rev+':'+name)
    return result.stdout.decode('utf-8-sig')


def graph_changes(left,right,file):
    def paths(nodes):
        mapping={n['id']:n for n in nodes};result={};pathbyid={}
        for n in nodes:
            parent=pathbyid.get(n['parent'],())
            segment=(n['head'] if n['head'] else '['+n['type']+']',n['idx'])
            path=parent+(segment,);pathbyid[n['id']]=path;result[path]=n
        return result,pathbyid,mapping
    a,ap,am=paths(left); b,bp,bm=paths(right);changes=[]
    removed=set(a)-set(b);added=set(b)-set(a)
    def signature(node,mapping):
        children=sorted((n for n in mapping.values() if n['parent']==node['id']),key=lambda n:n['idx'])
        return (node['kind'],node['head'],node['type'],node['value'],tuple(signature(c,mapping) for c in children))
    def readable(path):return '/'.join(label+'['+str(index)+']' for label,index in path)
    # Named written Structures are the useful move units. Descendants move
    # with that occurrence and are not reported as independent moves.
    for old in sorted(removed,key=lambda p:(len(p),p)):
        if old not in removed or not a[old]['head']:continue
        key=signature(a[old],am)
        candidates=[new for new in added if b[new]['head']==a[old]['head'] and signature(b[new],bm)==key]
        if len(candidates)!=1:continue
        new=candidates[0]
        changes.append({'change':'moved','file':file,'head':a[old]['head'],'from':readable(old),'to':readable(new),
                        'oldParent':readable(old[:-1]),'newParent':readable(new[:-1]),'oldLine':a[old]['line'],'newLine':b[new]['line']})
        removed={p for p in removed if p[:len(old)]!=old};added={p for p in added if p[:len(new)]!=new}
    for path in sorted(set(a)&set(b)):
        old,new=a[path],b[path]
        if (old['kind'],old['type'],old['value'],old['head'])!=(new['kind'],new['type'],new['value'],new['head']):
            changes.append({'change':'changed','file':file,'path':readable(path),'oldValue':old['value'],'newValue':new['value'],
                            'oldType':old['type'],'newType':new['type'],'oldLine':old['line'],'newLine':new['line']})
    for name,remaining,mapping in [('removed',removed,a),('added',added,b)]:
        for path in sorted(remaining):
            if path[:-1] in remaining:continue
            node=mapping[path]
            changes.append({'change':name,'file':file,'path':readable(path),'head':node['head'],'value':node['value'],'line':node['line']})
    return changes


def difference(request):
    from catalogue import export_graph
    from syntax import BootstrapError,parse_source
    changes=[];diagnostics=[]
    for name in request['sources']:
        exports=[]
        for rev in (request['revA'],request['revB']):
            text=read_revision(request['root'],rev,name)
            if text is None:exports.append([]);continue
            try:
                tree=parse_source(text,name)
                exports.append(export_graph([(name,text)],trees={name:tree})['files'][0]['nodes'])
            except BootstrapError as error:
                diag=diagnostic(error,name,'syntax');diag['revision']=rev;diagnostics.append(diag);exports.append(None)
        if None not in exports:changes.extend(graph_changes(*exports,name))
    return {'result':'rejected' if diagnostics else 'passed','items':changes,'diagnostics':diagnostics,
            'coverage':'Structural source comparison using the current bootstrap parser in both revisions; refused files have diagnostics, not guessed graph differences.'}


def main():
    request=json.loads(Path(sys.argv[1]).read_bytes())
    sys.path.insert(0,str(Path(request['root'])/'lmx-dev/bootstrap'))
    functions={'catalogue_build':build,'check_doc_examples':examples,'graph_diff':difference}
    from bootstrap import catalogue_artifact, publish_json
    artifact = Path(request['output']).parent / 'catalogue.json'
    created = False
    try:
        result = functions[request['operation']](request)
        if request['operation'] == 'catalogue_build' and result.get('export') is not None:
            if artifact.exists() or artifact.is_symlink():
                raise ValueError('catalogue artifact already exists')
            export = result.pop('export')
            if result.get('targetCoverage') != export.get('targetCoverage'):
                raise ValueError('catalogue result and export evidence differ')
            result['items'] = [{'file': row['path'], 'phase': row['phase'], 'nodes': len(row['nodes']),
                                'declarations': len(row['decls']), 'references': len(row['refs']),
                                'cSymbols': len(row['csym']), 'diagnostics': len(row['diagnostics'])}
                               for row in export['files']]
            publish_json(artifact, export)
            created = True
            result['catalogueArtifact'] = catalogue_artifact(artifact)
    except Exception as error:
        if created:
            artifact.unlink(missing_ok=True)
            created = False
        result = {'result':'indeterminate', 'message':str(error), 'items':[]}
    try:
        publish_json(Path(request['output']), result)
    except BaseException:
        if created:
            artifact.unlink(missing_ok=True)
        raise
    return 0 if result['result'] in ('passed','rejected') else 2

if __name__=='__main__':sys.exit(main())
