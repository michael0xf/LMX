from build import *
from tools.lmx_dev.runner import Unavailable
import subprocess
import time

label='axisvector04'
graph=stage/label/'graph_trans-prod.exe'
runtime=stage/'runtime06'
tool=stage/'tool02/lmxtool-tool.exe'
tests=repo/'selfbuild/tests/graph'

def check():
    snapshot(label)
    new_stage = Path('src/l2src')
    for stem in ('l2_frontend_core','l2_frontend_emit','l2_frontend_lower','l2_receiving_source','l2_consumer_uses'):
        source = new_stage/(stem+'.lm2')
        assert (stage/source).read_bytes() == (base_stage/source).read_bytes(), source
        for suffix in ('.h.lm1','.lm1'):
            generated = new_stage/(stem+suffix)
            if not (stage/generated).is_file():
                shutil.copyfile(base_stage/generated, stage/generated)
    run(tool,label,'build-graph',repo,stage,bootstrap.parent,bootstrap,runtime,label,timeout=900)
    for stem in ('array_axis_sizes','address_array_type_refs'):
        run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
            receipt/(label+'-fixture-'+stem),tests/(stem+'.lm3'),tests/(stem+'.expected'),'0','1',timeout=260)
    for suffix in ('negative','empty','rank'):
        name='axis-vector-'+suffix
        src=receipt/(name+'.lm3')
        proc=subprocess.run([graph,'0','entry','0','--','check',src],cwd=receipt,capture_output=True,timeout=45)
        result=proc.stdout+proc.stderr
        (receipt/(label+'-'+name+'-check.log')).write_bytes(result)
        assert proc.returncode!=0 and b'graph: build answered 2' in result, (name,result)
        print(name, 'correctly refused', flush=True)
    run(tool,label+'-parser','parser-suite',repo,graph,repo/'tests/parser/current/expectations.json',receipt/(label+'-parser'),timeout=360)
    run(tool,label+'-manifest','manifest',repo/'selfbuild/inputs.list',repo/'selfbuild',repo/'selfbuild/inputs.sha256',timeout=120)
    run(tool,label+'-manifest-verify','verify',repo/'selfbuild/inputs.sha256',repo/'selfbuild',timeout=120)

for attempt in range(150):
    try:
        with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
            check()
        break
    except Unavailable:
        if attempt == 149:
            raise
        time.sleep(2)
