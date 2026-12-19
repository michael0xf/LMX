"""Fresh-process reader of bootstrap graphs; no LMX or C program execution."""
from __future__ import annotations
import json
import os
from pathlib import Path
import subprocess
import sys

if __package__:
    from .bootstrap_worker import unsupported_message
else:
    from bootstrap_worker import unsupported_message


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
    unsupported = bool(errors) and all(unsupported_message(row['message']) for row in errors)
    result={'result':'notRun' if unsupported else 'rejected' if errors else 'passed',
            'export':export,'diagnostics':errors}
    if unsupported:
        result.update(execution='unavailable', message=errors[0]['message'],
                      coverage='The requested phase needs unsupported bootstrap lowering; only syntax facts are available.')
    if program is not None:
        # The export and receipt share the evidence generated from the same
        # completed GraphBuildResult; no pair is inferred from the request.
        result['targetCoverage'] = export['targetCoverage']
    return result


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
    functions={'catalogue_build':build,'graph_diff':difference}
    try: result=functions[request['operation']](request)
    except Exception as error:result={'result':'indeterminate','message':str(error),'items':[]}
    Path(request['output']).write_text(json.dumps(result,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    return 0 if result['result'] in ('passed','rejected') else 2

if __name__=='__main__':sys.exit(main())
