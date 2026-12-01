#!/usr/bin/env python3
"""Behavioral host tests of the real schema/transactions, not copied LMX logic."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from catalog_store import Snapshot,active_snapshot,connect,initialize,json_text,names,read_adapter_plan
from inspect_catalog_db import export_sources,read_connection

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='lmx-catalog-store-')
        self.path=Path(self.tmp.name)/'catalog.sqlite'
        self.db=connect(self.path)
        self.base='catalog"; DROP TABLE victim; -- Δ🙂'
        self.db.execute('CREATE TABLE victim(x)')
        initialize(self.db,self.base)
        self.t=names(self.base)

    def tearDown(self):
        self.db.close();self.tmp.cleanup()

    def snapshot(self,id='s1',owner='owner'):
        return Snapshot(self.db,self.base,id,owner,'runtime-graph',
                        {'graph_projection':'complete'},'fixture','2026-11-29',b'Root:\n')

    def test_quote_unicode_and_reserved_name(self):
        with self.snapshot() as s:
            s.fact('node','node','node',name_bytes=b'\0x\xf0\x9f\x99\x82')
            s.commit()
        self.assertEqual(self.db.execute('SELECT count(*) FROM victim').fetchone(),(0,))
        self.assertEqual(self.db.execute(f'SELECT name_bytes FROM {self.t["nodes"]}').fetchone()[0],
                         b'\0x\xf0\x9f\x99\x82')
        for bad in ('','nul\0x','sqlite_shadow','x'*129):
            with self.assertRaises(ValueError): initialize(self.db,bad)

    def test_null_empty_and_exact_large_values(self):
        exact=b'decimal("123456789012345678901234567890.0000000000000001")'
        with self.snapshot() as s:
            s.fact('a','node','a',name_bytes=b'',type_lmx=b'uninit:u64',value_lmx=exact)
            s.fact('b','node','b',name_bytes=None,value_lmx=b'18446744073709551615')
            s.commit()
        rows=self.db.execute(f'SELECT name_bytes,type_lmx,value_lmx FROM {self.t["nodes"]} ORDER BY node_key').fetchall()
        self.assertEqual(rows[0],(b'',b'uninit:u64',exact))
        self.assertEqual(rows[1],(None,None,b'18446744073709551615'))
        self.assertEqual(json.loads(json_text({'wide':2**200}))['wide'],2**200)

    def test_cycles_shared_references_and_order(self):
        with self.snapshot() as s:
            for node in ('a','b'): s.fact(node,'node',node)
            s.fact('e0','field','a','field','a',0,name_bytes=b'same')
            s.fact('e1','field','a','field','b',1,name_bytes=b'same')
            s.fact('e2','field','b','field','a',0)
            s.commit()
        self.assertEqual(self.db.execute(f'SELECT object_key FROM {self.t["edges"]} '
            'WHERE subject_key=? ORDER BY ordinal',('a',)).fetchall(),[('a',),('b',)])

    def test_failure_rolls_back_and_reader_keeps_old_snapshot(self):
        with self.snapshot() as s: s.commit()
        reader=read_connection(self.path)
        try:
            with self.assertRaises(RuntimeError):
                with self.snapshot('s2') as s:
                    s.file('new.lmx',b'new','fixture')
                    self.assertEqual(active_snapshot(reader,self.base),'s1')
                    raise RuntimeError('injected')
            self.assertEqual(active_snapshot(self.db,self.base),'s1')
            self.assertEqual(self.db.execute(f'SELECT count(*) FROM {self.t["blobs"]}').fetchone()[0],0)
        finally: reader.close()

    def test_dangling_reference_refuses_publication(self):
        with self.snapshot() as s: s.commit()
        with self.assertRaisesRegex(ValueError,'dangling'):
            with self.snapshot('s2') as s:
                s.fact('bad','field','a','field','missing',0)
                s.commit()
        self.assertEqual(active_snapshot(self.db,self.base),'s1')

    def test_duplicate_field_position_rolls_back(self):
        with self.assertRaises(sqlite3.IntegrityError):
            with self.snapshot() as s:
                s.fact('a','node','a')
                s.fact('e','field','a','field','a',0)
                s.fact('e2','field','a','field','a',0)
        self.assertIsNone(active_snapshot(self.db,self.base))

    def test_owner_is_fixed_per_table(self):
        with self.snapshot() as s: s.commit()
        with self.assertRaisesRegex(ValueError,'different owner'):
            self.snapshot('s2','someone else')
        self.assertFalse(self.db.in_transaction)
        self.assertEqual(active_snapshot(self.db,self.base),'s1')

    def test_closed_snapshot_does_not_leak_blob(self):
        with self.snapshot() as s: s.commit()
        with self.assertRaisesRegex(ValueError,'closed'):
            s.file('after.lmx',b'after','fixture')
        self.assertEqual(self.db.execute(f'SELECT count(*) FROM {self.t["blobs"]}').fetchone()[0],0)

    def test_namespace_collision_no_partial_write(self):
        before=set(self.db.execute('SELECT name FROM sqlite_schema'))
        self.db.execute('CREATE TABLE partial__facts(x)')
        with self.assertRaisesRegex(ValueError,'conflicting'):
            initialize(self.db,'partial')
        after=set(self.db.execute('SELECT name FROM sqlite_schema'))
        self.assertEqual(after-before,{('partial__facts',)})
        with self.assertRaisesRegex(ValueError,'case-variant'):
            initialize(self.db,self.base.upper())

    def test_source_roundtrip_and_blob_deduplication(self):
        payload=b'Root:\r\n    []char: value "\\0"\r\n# \xf0\x9f\x99\x82\n'
        for id in ('s1','s2'):
            with self.snapshot(id) as s:
                s.file('dir/exact.lmx',payload,'fixture');s.commit()
        self.assertEqual(self.db.execute(f'SELECT count(*) FROM {self.t["blobs"]}').fetchone()[0],1)
        destination=Path(self.tmp.name)/'roundtrip'
        result=export_sources(self.db,self.base,'s2',destination)
        self.assertEqual(result['files_verified'],1)
        self.assertEqual((destination/'dir/exact.lmx').read_bytes(),payload)
        with self.assertRaisesRegex(ValueError,'empty destination'):
            export_sources(self.db,self.base,'s2',destination)

    def test_runtime_requires_canonical_payload(self):
        with self.assertRaises(ValueError):
            Snapshot(self.db,self.base,'s1','owner','runtime-graph',{},'x','now',None)
        self.assertFalse(self.db.in_transaction)

    def test_untrusted_export_paths_are_rejected(self):
        for i,path in enumerate(('C:/escape.lmx','C:escape.lmx','bad\0name.lmx','../escape.lmx')):
            with self.snapshot('unsafe'+str(i)) as s:
                s.file(path,b'fixture','fixture');s.commit()
            with self.assertRaisesRegex(ValueError,'unsafe stored source path'):
                export_sources(self.db,self.base,'unsafe'+str(i),Path(self.tmp.name)/('out'+str(i)))

    def test_schema_version_is_validated(self):
        self.db.execute(f'UPDATE {self.t["meta"]} SET value=? WHERE key=?',('999','schema_version'))
        with self.assertRaisesRegex(ValueError,'unsupported'):
            initialize(self.db,self.base)

    def test_pooled_abi_plan_roundtrip(self):
        abi={'kind':'integer','abi_family':'unsigned-integer','source_c_type':'size_t',
             'requirements':['preserve width'],'extra':{'value':2**200}}
        abi_json=json_text(abi);key=hashlib.sha256(abi_json.encode()).hexdigest()
        arg={'position':0,'c_name':'n','c_type':'size_t','lmx_type':'size_t',
             'direction':'value','abi':abi,'extra':None}
        result={'c_type':'size_t','lmx_type':'size_t','abi':abi}
        plan={'id':'p','callable':True,'status':'DRAFT','c_gate':'gate','binding_path':'fixture.lmx',
              'parameters':[arg],'return':result,'unknown':{'keep':True}}
        with self.snapshot() as s:
            s.insert('components',('component','{}'))
            s.insert('symbols',('p','component','f','function','size_t','size_t f(size_t)',
                                'fixture',1,'DRAFT','{}','{}'))
            core={k:v for k,v in plan.items() if k not in ('parameters','return')}
            s.insert('adapter_plans',('p','DRAFT','gate','fixture.lmx',json_text(core)))
            self.db.execute(f'INSERT INTO {self.t["abi_descriptors"]} VALUES(?,?)',(key,abi_json))
            for kind,ordinal,descriptor in [('parameter',0,arg),('return',-1,result)]:
                payload={k:v for k,v in descriptor.items() if k!='abi'}
                s.insert('adapter_parameters',('p',kind,ordinal,'size_t','size_t','integer',
                    'unsigned-integer',descriptor.get('direction'),key,json_text(payload)))
            self.assertEqual(read_adapter_plan(self.db,self.base,'s1','p'),plan)
            s.commit()

if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(StoreTests)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    report={'status':'HOST_SQLITE_STORE_PASS' if result.wasSuccessful() else 'FAIL',
            'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
            'sqlite_version':sqlite3.sqlite_version,'lmx_execution':'NOT_RUN',
            'schema_sha256':hashlib.sha256((Path(__file__).resolve().parents[1]/'schema.sql').read_bytes()).hexdigest()}
    Path(__file__).with_name('host_store_report.json').write_text(json.dumps(report,indent=2)+'\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)
