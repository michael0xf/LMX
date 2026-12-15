from build import *
import subprocess
label=os.environ.get('LMX_ADDRESS_BUILD','graph06')
runtime=stage/os.environ.get('LMX_ADDRESS_RUNTIME','runtime04')
graph=stage/label/'graph_trans-prod.exe'
tool=stage/'tool02/lmxtool-tool.exe'
def measure(source, mode, *extra):
    cmd=[graph.as_posix(),'0','entry','0','--',mode,source.as_posix(),*extra]
    proc=subprocess.run(cmd,cwd=receipt,capture_output=True,timeout=60)
    log=(proc.stdout+proc.stderr).decode('utf8','replace')
    (receipt/(label+'-'+source.stem+'-'+mode+'.log')).write_text(log,encoding='utf8',newline=chr(10))
    print(source.stem,mode,proc.returncode,flush=True)
    return proc.returncode,log
def after(log):
    return log.split('GRAPH-AFTER-BEGIN',1)[1].split('GRAPH-AFTER-END',1)[0].strip()+chr(10)
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    for name in ('type-and-array','unsized-pair'):
        src=receipt/(name+'.lm3')
        ret,log=measure(src,'run','1')
        assert ret==0,log
        data=after(log)
        if name=='type-and-array':
            for s in ('int: equal 1','int: len1 6','int: len2 6','int: upper 3','int: lower 5',
                      '([2][3]int: semicolon [1 2 3 1 4 5])','([2][3]int: nested [1 2 3 1 4 5])'):
                assert s in data,s
            for s in ('sys'+chr(92)+'descriptor([]@)','sys'+chr(92)+'descriptor([5]@)',
                      '([]@: openAddresses)','([5]@: fiveAddresses)','([][]@(3): arr)','([][]@(3): repeated)'):
                assert s in data,s
        else:
            for s in ('([][]int: semicolon [1 2 3 1 4 5])','([][]int: nested [1 2 3 1 4 5])',
                      'int: firstValue 1','int: lastValue 5'):
                assert s in data,s
        want=receipt/(name+'.expected')
        want.write_text(data,encoding='utf8',newline=chr(10))
        run(tool,label+'-'+name+'-all','graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
            receipt/(label+'-'+name+'-all'),src,want,'0','1',timeout=300)
    rc,log=measure(receipt/'ragged.lm3','check')
    assert rc!=0 and 'build answered 2' in log,log
    run(tool,label+'-parser','parser-suite',repo,graph,repo/'tests/parser/current/expectations.json',receipt/(label+'-parser'),timeout=360)

