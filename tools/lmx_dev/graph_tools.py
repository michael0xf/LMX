"""Locked, source-only graph tooling around fresh bootstrap worker processes."""
from __future__ import annotations
import hashlib
from itertools import chain
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
import uuid

from .catalogue_export import open_export
from .new_sources import CATALOGUE_WAIT_SECONDS,source_set,settings,run_slot,work_key
from .process import execute
from .runner import Runner,Unavailable,machine_lock,refusal,sha,snapshot,write_json
from .source_catalogue import SourceCatalogue,producer_hash,page
from .tree_selection import DEFAULT_TREE,DRAFT_TREE,select_tree


class ScopeConflict(ValueError):
    def __init__(self, reason, message, **options):
        super().__init__(message)
        self.reason=reason
        self.options=options


class GraphTools:
    def __init__(self,root:Path,config:Path|None=None,cancel=None):
        self.root=Path(root).resolve()
        self.runner=Runner(self.root,config or self.root/'build/lmx_dev/config.json')
        self.catalogue=SourceCatalogue(self.root)
        self.cancel=cancel or threading.Event()

    def _path(self,value,exists=True):
        if not isinstance(value,str) or not value or '\0' in value:raise ValueError('Expected a project-relative path')
        path=(self.root/value).resolve()
        if not path.is_relative_to(self.root):raise ValueError('Path escapes the project')
        if exists and not path.exists():raise ValueError('Path does not exist: '+value)
        return path

    def _revision(self,value='HEAD'):
        if not isinstance(value,str) or value.startswith('-') or '\0' in value:raise ValueError('Invalid git revision')
        environment=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
        result=subprocess.run(['git','rev-parse','--verify',value+'^{commit}'],cwd=self.root,stdin=subprocess.DEVNULL,capture_output=True,text=True,env=environment)
        if result.returncode:raise ValueError('Unknown git revision: '+value)
        return result.stdout.strip()

    def _scope(self,scope,tree_root=DEFAULT_TREE,entry_override='',require_entry=True):
        return self._selection(scope,tree_root,entry_override,require_entry)[:4]

    def _selection(self,scope,tree_root=DEFAULT_TREE,entry_override='',require_entry=True):
        """The one reading of a scope: its sources, the entry asked for (none where require_entry is False), the profile, the manifests,
        and `claimed`, the one entry that these manifests name, whether or not the phase asks for an entry; '' where they name none or
        several. A syntax inventory runs no entry, but the entry that the manifests give it is the key a kept semantic result is
        compared by; it comes from the same reading as the sources and the profile, never from a second one."""
        tree=select_tree(self.root,tree_root,require_exists=(tree_root != DEFAULT_TREE))
        kernel2=self.root/DRAFT_TREE
        values=[scope] if isinstance(scope,str) else list(scope or ([tree.name] if tree.name == DRAFT_TREE else ['src/','lmx-dev/']))
        files=set();entries=set();named=set();model={'data_model':'lp64','target_os':'linux'}; manifests=[];profiles=set()
        for value in values:
            lexical=Path(os.path.abspath(self.root/value)) if isinstance(value,str) else self.root
            path=self._path(value)
            if tree.name == DRAFT_TREE and (not lexical.is_relative_to(tree.path) or not path.is_relative_to(tree.path)):
                raise ValueError('Catalogue scope must stay in the selected tree')
            if tree.name == DEFAULT_TREE and (lexical.is_relative_to(kernel2) or path.is_relative_to(kernel2)):
                raise ValueError('Select kernel-draft explicitly to index its sources')
            manifest=path if path.name=='bootstrap-check.json' else path/'bootstrap-check.json' if path.is_dir() else None
            if manifest and manifest.is_file():
                if tree.name == DRAFT_TREE and (manifest != tree.manifest or manifest.resolve() != tree.manifest):
                    raise ValueError('The selected tree must use its own bootstrap-check manifest')
                data=json.loads(manifest.read_text(encoding='utf-8-sig'))
                candidates=[]
                for item in data.get('inputs',[]):
                    p=(manifest.parent/item).resolve()
                    if not p.is_relative_to(self.root):raise ValueError('Manifest input escapes project')
                    candidates.extend(sorted(p.rglob('*.lm2')) if p.is_dir() else [p])
                if not candidates:raise ValueError('Manifest has no source inputs')
                selected=source_set(self.root,candidates[0],entry_override if require_entry else '',
                                    manifest_override=manifest)
                files.update(Path(p) for p in selected['sources']);model={'data_model':selected['data_model'],'target_os':selected['target_os']};profiles.add((selected['data_model'],selected['target_os']));manifests.append(manifest)
                if selected['entry']:
                    named.add(selected['entry'])
                    if require_entry:entries.add(selected['entry'])
            elif path.is_dir():
                files.update(p for p in path.rglob('*') if p.is_file() and p.suffix.lower() in ('.lm2','.lm3','.lmx','.lm1')
                             and not (tree.name == DEFAULT_TREE and (p.is_relative_to(kernel2) or p.resolve().is_relative_to(kernel2))))
            else:files.add(path)
        if not files:raise ValueError('No source files in scope')
        if len(profiles)>1:
            available=[{'dataModel':model,'targetOs':target_os} for model,target_os in sorted(profiles)]
            raise ScopeConflict('mixedProfiles','Catalogue scope combines different data_model/target_os profiles',
                                availableProfiles=available)
        if require_entry and not entry_override and len(entries)>1:
            raise ScopeConflict('multipleEntries','Catalogue scope names different entries; choose one entry explicitly',
                                availableEntries=sorted(entries))
        entry=entry_override if require_entry and entry_override else next(iter(entries),'') if require_entry else ''
        names=[]
        for path in sorted(files):
            actual=self._path(path.relative_to(self.root).as_posix())
            if tree.name == DRAFT_TREE and not actual.is_relative_to(tree.path):
                raise ValueError('Catalogue input escapes the selected tree')
            if tree.name == DEFAULT_TREE and actual.is_relative_to(kernel2):
                raise ValueError('Another kernel tree requires its own catalogue')
            names.append(actual.relative_to(self.root).as_posix())
        return names,entry,model,manifests,next(iter(named)) if len(named)==1 else ''

    def ingest_export(self,path,request,wait=CATALOGUE_WAIT_SECONDS):
        """Write one export into the catalogue under the catalogue's own exclusive lock.

        The lock is waited for up to `wait` seconds; a catalogue that stays busy refuses with Unavailable and the
        caller decides what that means for its own verdict."""
        from .runner import Unavailable
        mapping=request.get('sourceMapping',{})
        hashes={}
        for name,value in request.get('sourceHashes',{}).items():
            p=Path(name)
            if p.is_absolute():p=p.resolve().relative_to(self.root)
            hashes[p.as_posix()]=value
        producer=request.get('producer')
        if not producer or producer!=producer_hash(self.root):raise ValueError('Bootstrap producer changed before catalogue publication')
        selected=request.get('treeRoot',DEFAULT_TREE)
        catalogue=self.catalogue if selected == DEFAULT_TREE else SourceCatalogue(self.root,selected)
        catalogue.path.parent.mkdir(parents=True,exist_ok=True)
        with machine_lock(catalogue.path.with_name(catalogue.path.name+'.lock.d'),[],wait):
            return self._ingest(catalogue,path,request,mapping,hashes,producer)

    def _ingest(self,catalogue,path,request,mapping,hashes,producer):
        with open_export(Path(path)) as export:
            files = iter(export["files"])
            try:
                first = next(files)
            except StopIteration:
                phase = request.get("phase", "syntax")
            else:
                phase = first["phase"]
                files = chain((first,), files)
                del first
            return catalogue.ingest({**export, "files": files}, mapping, hashes, producer, phase, request)

    def _work(self,operation,sources,extra=None,watch_extra=(),cancel=None,offset=0,limit=100,first=None):
        page([],offset,limit)
        config=settings(self.runner)
        run_dir=None
        try:
            # One slot of the machine for the worker (slots.py), announcing the peak the receipts of the same work measured;
            # the catalogue, when the operation writes it, keeps its own exclusive lock in ingest_export.
            key=work_key(self.root,sources,operation,(extra or {}).get('phase',''),(extra or {}).get('treeRoot',''))
            slot=run_slot(config,operation,False,str(len(sources))+' sources',self.root,key=key,
                          folders=[self.root/'build/lmx_dev/graph_runs'])
            with slot:
                if any(Path(p).exists() for p in config.get('busy_markers',[])):raise Unavailable('The existing docs/timing pipeline marker is present.')
                producer=producer_hash(self.root)
                watched=[self._path(name) for name in sources] if operation!='graph_diff' else []
                watched+=list((self.root/'lmx-dev/bootstrap').glob('*.py'))+list((self.root/'tools/lmx_dev').glob('*.py'))+list(watch_extra)
                ledger=None
                if operation=='catalogue_build':
                    selected=select_tree(self.root,(extra or {}).get('treeRoot',DEFAULT_TREE),require_exists=False)
                    ledger=selected.member(selected.ledger)
                    watched.append(ledger)
                if self.runner.config.is_file():watched.append(self.runner.config)
                before=snapshot(watched)
                run_dir=self.root/'build/lmx_dev/graph_runs'/(time.strftime('%Y%m%d-%H%M%S-')+uuid.uuid4().hex[:12])
                run_dir.mkdir(parents=True)
                request={'root':str(self.root),'operation':operation,'sources':sources,'producer':producer,
                         'sourceHashes':{name:sha(self.root/name) for name in sources} if operation!='graph_diff' else {},
                         'sourceMapping':{name:name for name in sources},'output':str(run_dir/'result.json'),**(extra or {})}
                if ledger is not None:
                    request['ledgerHash']=before[str(ledger)]
                write_json(run_dir/'request.json',request);write_json(run_dir/'inputs-before.json',before)
                observer=slot.observer()
                state,code=execute([sys.executable,'-B',str(Path(__file__).with_name('graph_worker.py')),str(run_dir/'request.json')],
                    self.root,dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),run_dir/'output.log',config['_bootstrap_timeout'],
                    cancel or self.cancel,config.get('memory_floor_mb',0),observer)
                watched=list(set(watched+list((self.root/'lmx-dev/bootstrap').glob('*.py'))+list((self.root/'tools/lmx_dev').glob('*.py'))))
                after=snapshot(watched);write_json(run_dir/'inputs-after.json',after)
                membership_changed=False
                if operation=='catalogue_build' and request.get('scope') is not None:
                    # The selection is read again, with the entry the caller gave (not the entry computed from it) and compared with the first
                    # one as a whole: the same sources, entry, profile and claimed entry. A manifest edited between the two readings, before the
                    # snapshot above was taken, shows only here.
                    try:
                        again=self._selection(request['scope'],request.get('treeRoot',DEFAULT_TREE),
                                              request.get('entry','') if first is None else first['override'],request.get('phase')!='syntax')
                        membership_changed=again[0]!=sources or (first is not None and
                                                                  (again[1],again[2],again[4])!=(first['entry'],first['model'],first['claimed']))
                    except (ValueError,OSError):membership_changed=True
                result={'operation':operation,'execution':state,'exitCode':code,'result':'indeterminate','executesProgram':False,
                        'producer':producer,'revision':self._revision(),'stale':before!=after or membership_changed,
                        'runDirectory':run_dir.relative_to(self.root).as_posix(),'slot':slot.number,'peakRssMiB':observer.peak_mb,
                        'workKey':key}
                if ledger is not None:
                    result.update(treeRoot=request['treeRoot'],ledgerHash=request['ledgerHash'])
                if state=='completed' and code in (0,2) and (run_dir/'result.json').is_file():
                    payload=json.loads((run_dir/'result.json').read_bytes())
                    if result['stale']:result['message']='Inputs changed during the graph operation; no current catalogue was published.'
                    else:
                        if operation=='catalogue_build' and payload.get('export'):
                            export=payload.pop('export');write_json(run_dir/'catalogue.json',export)
                            result['catalogue']=self.ingest_export(run_dir/'catalogue.json',{**request,'catalogueResult':payload.get('result')})
                            payload['items']=[{'file':r['path'],'phase':r['phase'],'nodes':len(r['nodes']),'declarations':len(r['decls']),
                                'references':len(r['refs']),'cSymbols':len(r['csym']),'diagnostics':len(r['diagnostics'])} for r in export['files']]
                        result.update(payload)
                write_json(run_dir/'receipt.json',result)
                items=result.pop('items',[])
                result.update(page(items,offset,limit))
                return result
        except (ValueError,OSError,Unavailable) as error:
            # a run that was not admitted names the holders and the numbers beside its message
            return {'result':'notRun','execution':'unavailable','message':str(error),'items':[],'truncated':False,'nextOffset':None,'executesProgram':False,**refusal(error)}

    def catalogue_build(self,scope=None,phase='syntax',entry='',offset=0,limit=100,tree_root=DEFAULT_TREE):
        if phase not in ('syntax','static','translate'):raise ValueError('phase must be syntax, static or translate')
        tree=select_tree(self.root,tree_root,require_exists=(tree_root != DEFAULT_TREE))
        try:
            sources,manifest_entry,model,manifests,claimed=self._selection(scope,tree.name,entry,phase!='syntax')
        except ScopeConflict as error:
            return {'result':'notRun','reason':error.reason,'message':str(error),**error.options,
                    'items':[],'truncated':False,'nextOffset':None}
        if phase!='syntax' and not (entry or manifest_entry):
            return {'result':'notRun','message':'Static/translate inventory needs an explicit entry or a closure manifest entry.','items':[],'truncated':False,'nextOffset':None}
        actual_scope=scope or ([tree.name] if tree.name == DRAFT_TREE else ['src/','lmx-dev/'])
        return self._work('catalogue_build',sources,{'phase':phase,'entry':entry or manifest_entry or (claimed if phase=='syntax' else ''),**model,'scope':actual_scope,'treeRoot':tree.name},manifests,offset=offset,limit=limit,
                          first={'override':entry,'entry':manifest_entry,'model':model,'claimed':claimed})

    def query_catalogue(self,query='',parameters=None,sql='',offset=0,limit=100,timeout_ms=1000,tree_root=DEFAULT_TREE):
        if bool(query)==bool(sql):raise ValueError('Choose exactly one of query or sql')
        tree=select_tree(self.root,tree_root,require_exists=(tree_root != DEFAULT_TREE))
        catalogue=self.catalogue if tree.name == DEFAULT_TREE else SourceCatalogue(self.root,tree.name)
        result=(catalogue.query(sql,parameters,offset,limit,timeout_ms) if sql else
                catalogue.named(query,parameters,offset=offset,limit=limit,timeout_ms=timeout_ms))
        result['treeRoot']=tree.name
        result['revision']=self._revision();return result

    def graph_diff(self,revA,revB,files,offset=0,limit=100):
        revisions={'revA':self._revision(revA),'revB':self._revision(revB)}
        sources=[self._path(name,False).relative_to(self.root).as_posix() for name in files]
        result=self._work('graph_diff',sources,revisions,offset=offset,limit=limit)
        result.update(revisions);return result
