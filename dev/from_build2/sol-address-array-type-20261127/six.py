from build import *
import subprocess
label=os.environ.get('LMX_ADDRESS_BUILD','graph06')
graph=stage/label/'graph_trans-prod.exe'
cases=(
    ('type-open','sys'+chr(92)+'descriptor([]@)'),
    ('type-fixed','sys'+chr(92)+'descriptor([5]@)'),
    ('type-counted','sys'+chr(92)+'descriptor([](2)@(3))'),
    ('place-open','[]@: voidarray'),
    ('place-fixed','[5]@: voidarray'),
    ('place-counted','[](2)@(3): arr'),
)
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    for name,source in cases:
        path=receipt/(name+'.lm3')
        path.write_text(source+chr(10),encoding='utf8',newline=chr(10))
        proc=subprocess.run([graph,'0','entry','0','--','run',path,'1'],cwd=receipt,capture_output=True,timeout=30)
        result=proc.stdout+proc.stderr
        (receipt/(label+'-'+name+'.log')).write_bytes(result)
        assert proc.returncode==0 and b'GRAPH-AFTER-BEGIN' in result,(name,result)
        print(name,proc.returncode,flush=True)
