from build import *
from tools.lmx_dev.runner import Unavailable
import subprocess
import time

label=os.environ.get('LMX_GRAPH_POINTER','pointer01')
runtime=stage/os.environ.get('LMX_RUNTIME_POINTER','runtime11')
graph=stage/label/'graph_trans-prod.exe'
tool=stage/'tool05/lmxtool-tool.exe'
tests=repo/'selfbuild/tests/graph'

def graph_run(stem, source):
    proc=subprocess.run([graph,'0','entry','0','--','run',source,'1'],cwd=receipt,capture_output=True,timeout=45)
    raw=(proc.stdout+proc.stderr).decode('utf8','replace').replace(chr(13),'')
    (receipt/(label+'-'+stem+'-run.log')).write_text(raw,encoding='utf8',newline=chr(10))
    return proc.returncode,raw

def observed(stem, source, expected_values):
    status,raw=graph_run(stem,source)
    assert status==0, raw
    data=raw.split('GRAPH-AFTER-BEGIN',1)[1].split('GRAPH-AFTER-END',1)[0].strip()+chr(10)
    for value in expected_values:
        assert '    int: '+value+chr(10) in data,(value,data)
    expected=receipt/(label+'-'+stem+'.expected')
    expected.write_text(data,encoding='utf8',newline=chr(10))
    run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
        receipt/(label+'-fixture-'+stem),source,expected,'0','1',timeout=260)

def check():
    for stem,values in (
        ('pointer-depth',('calls 1','before 0','same 1','fixed 1','untyped 0','arraySame 1')),
        ('pointer-depth-grouped',('calls 1','same 1')),
    ):
        observed(stem,receipt/(stem+'.lm3'),values)
    if label != 'pointer01':
        observed('pointer-depth-legacy', receipt/'pointer-depth-legacy.lm3', ('same 1',))
    for case in ('zero','array'):
        stem='pointer-depth-'+case
        status,raw=graph_run(stem,receipt/(stem+'.lm3'))
        assert status and 'graph: run answered 4' in raw, raw
        out=raw.split('GRAPH-AFTER-BEGIN',1)[1]
        assert '    int: calls 1' in out and '    int: reached 0' in out, raw
        print(stem, 'refused once, at runtime',flush=True)
    for stem,values in (
        ('array_axis_sizes',('equal 1','equalZero 1','reorderedEqual 0')),
        ('array_axis_expression',('calls 1','same 1','countSame 1','matrixSame 1','last 4')),
        ('array_axis_grouped_call',('calls 1','same 1')),
    ):
        observed(stem,tests/(stem+'.lm3'),values)
    for stem in ('address_array_type_refs','call_producer_once'):
        source=tests/(stem+'.lm3')
        run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
            receipt/(label+'-fixture-'+stem),source,source.with_suffix('.expected'),'0','1',timeout=260)
    stem='types_ref_prefix'
    source=repo/'selfbuild/tests/dyn/types_ref_prefix.lm2'
    selections=receipt/(label+'-kernel.tsv')
    selections.write_text(chr(9).join(('machine',source.as_posix(),'7','nf','type_ref_prefix_check'))+chr(10),encoding='utf8',newline=chr(10))
    run(tool,label+'-kernel','suite',selections,repo,stage,bootstrap.parent,bootstrap,runtime/'driver.o',receipt/(label+'-kernel'),timeout=350)
    run(tool,label+'-parser','parser-suite',repo,graph,repo/'tests/parser/current/expectations.json',receipt/(label+'-parser'),timeout=360)

for attempt in range(200):
    try:
        with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
            if not graph.is_file():
                raise Unavailable(f'Build has not completed: {graph}')
            check()
        break
    except Unavailable:
        if attempt==199:
            raise
        time.sleep(2)
