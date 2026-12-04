from build import *
from tools.lmx_dev.runner import Unavailable
import subprocess
import time

label=os.environ.get('LMX_GRAPH_DYNAMIC','dynamic02')
graph=stage/label/'graph_trans-prod.exe'
runtime=stage/os.environ.get('LMX_RUNTIME_DYNAMIC','runtime08')
tool=stage/'tool04/lmxtool-tool.exe'
tests=repo/'selfbuild/tests/graph'

def graph_after(stem, src, values, expect_failure=False):
    proc=subprocess.run([graph,'0','entry','0','--','run',src,'1'],cwd=receipt,capture_output=True,timeout=45)
    raw=(proc.stdout+proc.stderr).decode('utf8','replace').replace(chr(13),'')
    (receipt/(label+'-'+stem+'-run.log')).write_text(raw,encoding='utf8',newline=chr(10))
    if expect_failure:
        assert proc.returncode and 'graph: run answered 4' in raw, raw
        print(stem,'refused only when reached',flush=True)
        return
    assert proc.returncode==0, raw
    data=raw.split('GRAPH-AFTER-BEGIN',1)[1].split('GRAPH-AFTER-END',1)[0].strip()+chr(10)
    for value in values:
        assert '    int: '+value+chr(10) in data,(value,data)
    return data

def check():
    for stem, values in (
        ('dynamic-axis-declaration', ('calls 1','before 0','same 1','countSame 1','matrixSame 1','last 4')),
        ('dynamic-axis-descriptor', ('calls 1','same 1')),
        ('dynamic-axis-producer-before', ('calls 1','seen 4')),
        ('dynamic-axis-return', ('calls 1','reached 1')),
        ('array_axis_sizes', ('equal 1','equalZero 1','reorderedEqual 0')),
    ):
        src=(tests if stem=='array_axis_sizes' else receipt)/(stem+'.lm3')
        observed=graph_after(stem,src,values)
        baseline=receipt/(label+'-'+stem+'.expected')
        baseline.write_text(observed,encoding='utf8',newline=chr(10))
        run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
            receipt/(label+'-fixture-'+stem),src,baseline,'0','1',timeout=260)
    src=tests/'address_array_type_refs.lm3'
    run(tool,label+'-fixture-address_array_type_refs','graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
        receipt/(label+'-fixture-address_array_type_refs'),src,src.with_suffix('.expected'),'0','1',timeout=260)
    for case in ('negative','empty','rank'):
        stem='axis-vector-'+case
        graph_after(stem,receipt/(stem+'.lm3'),(),True)
    run(tool,label+'-parser','parser-suite',repo,graph,repo/'tests/parser/current/expectations.json',receipt/(label+'-parser'),timeout=360)

for attempt in range(200):
    try:
        with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
            if not graph.is_file():
                raise Unavailable(f'Build has not completed: {graph}')
            check()
        break
    except Unavailable:
        if attempt == 199:
            raise
        time.sleep(2)
