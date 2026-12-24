#!/usr/bin/env python3
"""Exercise real canonical metadata/plan readers and exact source export."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from build_catalog_db import build,module
from catalog_store import active_snapshot,connect,names,read_adapter_plan
from inspect_catalog_db import inspect

def main():
    catalog=Path(__file__).resolve().parents[2]
    # the copied catalogue tools import the repository tools package (lmx_declarations: tools.astra_mcp), which the copy does not hold
    sys.path.append(str(catalog.parents[1]))
    component='genann:genann'
    paths=['tools/build_c_catalog.py','tools/build_adapter_drafts.py','tools/extract_inventory.py','tools/native_bindings.py',
           'tools/method_help.py','tools/signature_callbacks.py','bindings/method_help.ru.json','types/type_table.lmx',
           'tools/argument_help.py','tools/call_syntax.py','tools/external_references.py','tools/implementation_help.py',
           'tools/lmx_declarations.py','tools/native_type_resolution.py','tools/native_type_table.py','tools/package_notation.py',
           'tools/reading_links.py','tools/reading_routes.py','tools/source_implementation_namespaces.py','tools/source_implementations.py',
           'tools/typed_adapters.py','tools/worked_examples.py','types/c_abi_types.py','bindings/source/catalog/schema.lmx',
           'bindings/source/catalog/genann_genann.lmx','bindings/source/plans/genann_genann.lmx','bindings/ml.lm2']
    assertions=0
    def check(condition,description):
        nonlocal assertions
        assertions+=1
        if not condition: raise AssertionError(description)
    outputs=catalog.parents[1]/'build/adapter-consolidation'
    outputs.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='sqlite-import-',dir=outputs) as directory:
        workspace=Path(directory);root=workspace/'catalog';root.mkdir()
        for relative in paths:
            destination=root/relative;destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(catalog/relative,destination)
        # This unparsed code file checks that byte retention is not text decoding.
        extra=root/'raw.lm3';extra.write_bytes(b'# raw preserved bytes\r\n\x00\xff\xf0\x9f\x99\x82')
        output=workspace/'catalog.sqlite'
        first=build(root,output,'fixture',only=component)
        check(first['status']=='HOST_SQLITE_CATALOG_PASS','first import')
        check(first['counts']['components']==1,'component filter')
        check(first['counts']['symbols']==first['counts']['adapter_plans'],'plan exact coverage')
        check(first['counts']['abi_descriptors']<first['counts']['adapter_parameters'],'ABI pooling')
        result=inspect(output,'fixture','genann',100,workspace/'export',root)
        source_count=sum(Path(p).suffix in {'.lmx','.lm2','.lm3'} for p in paths)+1
        check(result['source_roundtrip']['files_verified']==source_count,'source file count')
        check((workspace/'export/raw.lm3').read_bytes()==extra.read_bytes(),'NUL/invalidUTF8 raw source')
        db=connect(output);tables=names('fixture')
        reader=module(root/'tools/build_c_catalog.py','import_fixture_reader')
        components,_=reader.read_catalog(root,component_filter=component)
        for eid,row in components[0].entries.items():
            expected,_=components[0].decode_entry(eid,row)
            actual=json.loads(db.execute(f'SELECT entry_json FROM {tables["symbols"]} WHERE snapshot_id=? AND entry_id=?',
                                        (first['snapshot_id'],eid)).fetchone()[0])
            check(actual==expected,'all canonical entry fields')
        plans=module(root/'tools/build_adapter_drafts.py','import_fixture_plans')
        for plan in plans.iterate_adapter_plans(root):
            check(read_adapter_plan(db,'fixture',first['snapshot_id'],plan['id'])==plan,'all plan fields')
        first_blob_count=db.execute(f'SELECT count(*) FROM {tables["blobs"]}').fetchone()[0]
        second=build(root,output,'fixture',only=component)
        check(second['snapshot_id']!=first['snapshot_id'],'new snapshot key')
        check(second['source_digest']==first['source_digest'],'stable source digest')
        check(active_snapshot(db,'fixture')==second['snapshot_id'],'active switched')
        check(db.execute(f'SELECT count(*) FROM {tables["blobs"]}').fetchone()[0]==first_blob_count,'blob dedup across snapshots')
        try:
            build(root,output,'fixture',only=component,fail_after=1)
        except RuntimeError as error:
            check(str(error)=='injected import failure','injection returned')
        else: raise AssertionError('injected failure missing')
        check(active_snapshot(db,'fixture')==second['snapshot_id'],'failed import did not publish')
        check(db.execute(f'SELECT count(*) FROM {tables["snapshot"]}').fetchone()[0]==2,'failed snapshot rolled back')
        check(db.execute('PRAGMA foreign_key_check').fetchall()==[],'foreign keys')
        check(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'integrity')
        db.close()
        report={'status':'HOST_SQLITE_IMPORT_PASS','assertions':assertions,'component':component,
                'counts':first['counts'],'exact_source_export':'PASS','all_entry_fields':'PASS',
                'all_plan_fields':'PASS','lmx_execution':'NOT_RUN',
                'schema_sha256':hashlib.sha256((catalog/'sqlite_catalog/schema.sql').read_bytes()).hexdigest()}
        (outputs/'sqlite-import.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(report,indent=2))

if __name__=='__main__': main()
