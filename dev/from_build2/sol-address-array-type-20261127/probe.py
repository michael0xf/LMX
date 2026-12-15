from build import *
import subprocess
label=os.environ.get('LMX_ADDRESS_BUILD','graph03')
runtime=stage/os.environ.get('LMX_ADDRESS_RUNTIME','runtime03')
graph=stage/label/'graph_trans-prod.exe'
tool=stage/'tool02/lmxtool-tool.exe'
def probe(mode,source,extra=()):
    args=[graph.as_posix(),'0','entry','0','--',mode,source.as_posix(),*extra]
    proc=subprocess.run(args,cwd=receipt,capture_output=True,timeout=40)
    log=proc.stdout + proc.stderr
    (receipt/(label+'-'+source.stem+'-'+mode+'.log')).write_bytes(log)
    print(source.stem,mode,proc.returncode,flush=True)
    print(log[-3500:].decode('utf8','replace'),flush=True)
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    if not graph.is_file():
        raise SystemExit(f'graph missing: {graph}')
    probe('run',receipt/'type-and-array.lm3',('1',))
    probe('emit',receipt/'type-and-array.lm3',((receipt/(label+'-type-and-array.lm1')).as_posix(),'native','1'))
    proof=receipt/(label+'-kernel.tsv')
    case=repo/'selfbuild/tests/dyn/types_ref_prefix.lm2'
    proof.write_text(chr(9).join(('machine',case.as_posix(),'7','nf','type_ref_prefix_check'))+chr(10),encoding='utf8',newline=chr(10))
    run(tool,label+'-kernel','suite',proof,repo,stage,bootstrap.parent,bootstrap,runtime/'driver.o',receipt/(label+'-kernel'),timeout=350)

