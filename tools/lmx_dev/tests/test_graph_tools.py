"""Graph inventory is derived from the actual bootstrap, never text guesses."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from tools.lmx_dev.graph_tools import GraphTools

ROOT=Path(__file__).resolve().parents[3]
SOURCE='''P:
    int: x 0
    return: int
    run:
        if: x
            x := 1
        else:
            x := 2
        return: x
'''


class GraphToolsTests(unittest.TestCase):
    def setUp(self):
        folder=ROOT/'build/lmx_dev/test_graph_tools';folder.mkdir(parents=True,exist_ok=True)
        self.temp=tempfile.TemporaryDirectory(dir=folder);self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        shutil.copytree(ROOT/'lmx-dev/bootstrap',self.root/'lmx-dev/bootstrap',ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(ROOT/'tools/lmx_dev',self.root/'tools/lmx_dev',ignore=shutil.ignore_patterns('__pycache__','tests','previous-lmx-implementation'))
        (self.root/'lmx-dev/sample').mkdir(parents=True)
        self.path=self.root/'lmx-dev/sample/probe.lm2';self.path.write_text(SOURCE)
        (self.path.parent/'bootstrap-check.json').write_text(json.dumps({'format':'lmx-bootstrap-check-1','inputs':['probe.lm2'],'entry':'P\\run','data_model':'lp64','targetOs':'linux'}))
        self.git('init','-q','-b','main');self.git('config','user.email','graph-test@example.invalid');self.git('config','user.name','Graph test')
        self.git('add','lmx-dev/sample/probe.lm2');self.git('commit','-qm','base')
        self.tools=GraphTools(self.root)

    def git(self,*args):
        return subprocess.check_output(['git',*args],cwd=self.root,text=True).strip()

    def build(self,phase='syntax'):
        result=self.tools.catalogue_build('lmx-dev/sample',phase=phase)
        self.assertEqual(result['result'],'passed',result)
        return result

    def test_source_graph_and_neighbor_query(self):
        built=self.build()
        self.assertGreater(built['items'][0]['nodes'],20)
        found=self.tools.query_catalogue(query='forms',parameters={'head':'return','prevSiblingHead':['if','else','while']})
        self.assertEqual(found['result'],'passed',found)
        self.assertEqual(len(found['items']),1,found)
        self.assertEqual(found['items'][0]['line'],9)
        self.assertEqual(found['items'][0]['prevSiblingHead'],'else')
        kinds=self.tools.query_catalogue(sql='SELECT DISTINCT kind FROM node')
        self.assertEqual({r['kind'] for r in kinds['items']},{'structure','leaf'})

    def test_static_and_translation_facts_and_no_execution(self):
        self.path.write_text('include: "<stdio.h>"\nP:\n    x :int 1\n    return: int\n    run:\n        c.puts("would execute")\n        return: x\n')
        built=self.build('translate')
        facts=built['items'][0]
        query=self.tools.query_catalogue(sql='SELECT (SELECT COUNT(*) FROM decl) AS declarations,(SELECT COUNT(*) FROM csym) AS symbols,(SELECT COUNT(*) FROM ref) AS refs')
        self.assertEqual(query['result'],'passed',query)
        self.assertEqual(query['items'][0]['declarations'],facts['declarations'])
        self.assertEqual(query['items'][0]['symbols'],facts['cSymbols'])
        self.assertGreater(facts['cSymbols'],0)
        self.assertGreater(query['items'][0]['refs'],0)
        definitions=self.tools.query_catalogue(query='definition',parameters={'name':'run'})
        self.assertEqual([row['name'] for row in definitions['items']],['P\\run'])
        self.assertEqual(self.tools.query_catalogue(query='definition',parameters={'name':'r_n'})['items'],[])
        self.assertFalse(built['executesProgram'])
        self.assertEqual(list((self.root/built['runDirectory']).glob('*.c')),[])
        self.build('syntax')
        self.assertEqual(self.tools.query_catalogue(sql='SELECT phase FROM file')['items'][0]['phase'],'translate')

    def test_stale_source_and_producer_are_hidden(self):
        self.build()
        self.path.write_text(SOURCE+'# change\n')
        result=self.tools.query_catalogue(sql='SELECT COUNT(*) AS n FROM node')
        # This legacy sample is outside the selected kernel tree: it is still
        # hidden from SQL, but does not belong to that tree's stale summary.
        self.assertEqual(result['items'],[{'n':0}]);self.assertEqual(result['staleFiles'],0)
        self.assertEqual(result['stalePaths'],[])
        self.build()
        p=self.root/'lmx-dev/bootstrap/syntax.py';p.write_text(p.read_text()+'\n# changed producer\n')
        result=self.tools.query_catalogue(sql='SELECT COUNT(*) AS n FROM node')
        self.assertEqual(result['items'],[{'n':0}]);self.assertEqual(result['staleFiles'],0)
        self.assertEqual(result['stalePaths'],[])

    def test_entry_context_refusal_replaces_other_entry_facts(self):
        self.path.write_text('''P:
    return: int
    first:
        return: 1
    second:
        return: absent
''')
        first=self.tools.catalogue_build('lmx-dev/sample',phase='translate',entry='P\\first')
        self.assertEqual(first['result'],'passed',first)
        second=self.tools.catalogue_build('lmx-dev/sample',phase='static',entry='P\\second')
        self.assertEqual(second['result'],'rejected',second)
        query=self.tools.query_catalogue(sql='SELECT (SELECT COUNT(*) FROM csym) AS symbols,(SELECT COUNT(*) FROM diag) AS diagnostics')
        self.assertEqual(query['items'][0]['symbols'],0)
        self.assertGreater(query['items'][0]['diagnostics'],0)

    def test_select_guard_pagination_and_raw_table_denial(self):
        self.build()
        for sql in ['INSERT INTO node(id) VALUES(1)','ATTACH DATABASE ":memory:" AS x','PRAGMA table_info(node)']:
            with self.subTest(sql=sql),self.assertRaisesRegex(ValueError,'SELECT'):
                self.tools.query_catalogue(sql=sql)
        for sql in ('SELECT * FROM main.node','SELECT COUNT(*) FROM "main".node','SELECT COUNT(*) FROM main/* qualified */.node'):
            result=self.tools.query_catalogue(sql=sql)
            self.assertEqual(result['result'],'rejected',result)
        first=self.tools.query_catalogue(sql='SELECT id FROM node ORDER BY id',limit=2)
        second=self.tools.query_catalogue(sql='SELECT id FROM node ORDER BY id',limit=2,offset=first['nextOffset'])
        self.assertTrue(first['truncated']);self.assertEqual(len(second['items']),2)
        self.assertNotEqual(first['items'],second['items'])
        result=self.tools.query_catalogue(sql='SELECT sum(a.id*b.id*c.id*d.id) FROM node a,node b,node c,node d',timeout_ms=1)
        self.assertEqual(result['result'],'rejected',result)
        self.assertIn('interrupted',result['message'])

    def test_document_examples_positions_and_exact_exception(self):
        document=self.root/'examples.md'
        document.write_text('''<a id="valid"></a>
## Valid
```lm2
Document:
    if: 1
        return: 1
    end: if
    return: 0
```
<a id="invalid"></a>
```lm2
P:
    return: item.length.extra
```
```text
P: ) item.length.extra
```
''')
        result=self.tools.check_doc_examples(['examples.md'])
        self.assertEqual(result['result'],'rejected',result)
        self.assertEqual(len(result['items']),2)
        good,bad=result['items']
        self.assertEqual(good['status'],'accepted');self.assertEqual(good['anchor'],'valid')
        self.assertEqual(bad['status'],'refused');self.assertEqual(bad['diagnostics'][0]['line'],13)
        exceptions={'format':'lmx-doc-example-exceptions-1','examples':[{'file':'examples.md','anchor':'invalid','sha256':bad['sha256'],'expected':'refused','messageContains':'unexpected dot'}]}
        (self.root/'tools/lmx_dev/doc_examples.json').write_text(json.dumps(exceptions))
        self.assertEqual(self.tools.check_doc_examples(['examples.md'])['result'],'passed')
        document.write_text(document.read_text().replace('item.length.extra','other.length.extra'))
        result=self.tools.check_doc_examples(['examples.md'])
        self.assertEqual(result['result'],'rejected');self.assertEqual(len(result['staleExceptions']),1)

    def test_graph_diff_reports_return_parent_change(self):
        a=self.git('rev-parse','HEAD')
        self.path.write_text(SOURCE.replace('        return: x','            return: x'))
        self.git('add','lmx-dev/sample/probe.lm2');self.git('commit','-qm','move return')
        b=self.git('rev-parse','HEAD')
        result=self.tools.graph_diff(a,b,['lmx-dev/sample/probe.lm2'])
        self.assertEqual(result['result'],'passed',result)
        moved=[row for row in result['items'] if row['change']=='moved' and row['head']=='return']
        self.assertEqual(len(moved),1,result)
        self.assertNotEqual(moved[0]['oldParent'],moved[0]['newParent'])

    def test_shared_lock_and_path_boundary(self):
        lock=self.root/'build/lmx_dev/machine.lock.d';lock.mkdir(parents=True)
        result=self.tools.catalogue_build('lmx-dev/sample')
        self.assertEqual(result['result'],'notRun');self.assertTrue(lock.is_dir())
        lock.rmdir()
        with self.assertRaises(ValueError):self.tools.check_doc_examples(['../outside.md'])

if __name__=='__main__':unittest.main()
