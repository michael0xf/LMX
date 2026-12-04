from build import *
import subprocess
from pathlib import Path
import shlex
case=receipt/'graph09-type-and-array-all'
src=case/'forced/p.c'
dbg=receipt/'native-init-diagnostic'
dbg.mkdir(exist_ok=True)
original=src.read_text(encoding='utf8')
text='#include <stdio.h>\n'+original.replace('return 1;', 'fprintf(stderr,"status 1 at C line %d: %s\n",__LINE__-1,__func__); return 1;'.replace(chr(10),chr(92)+'n'))
(dbg/'p.c').write_text(text,encoding='utf8',newline=chr(10))
lines=(case/'record.txt').read_text(encoding='utf8').splitlines()
cmds=[shlex.split(row[2:]) for row in lines if row.startswith('$ ') and ('/forced/p.c' in row and 'gcc.exe' in row or '/forced/p-prod.exe' in row)]
cmds=[[(dbg/Path(s).name).as_posix() if s.startswith((case/'forced').as_posix()+'/') else s for s in argv] for argv in cmds]
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    for i,argv in enumerate(cmds):
        proc=subprocess.run(argv,cwd=dbg,capture_output=True,timeout=45)
        log=proc.stdout+proc.stderr
        (dbg/f'{i}.log').write_bytes(log)
        print('command',i,proc.returncode,log[-1200:].decode('utf8','replace'),flush=True)
