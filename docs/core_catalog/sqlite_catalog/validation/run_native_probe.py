#!/usr/bin/env python3
"""Compile the real bundled SQLite and the C99 gate; no LMX execution claim."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

def run(project, report):
    project=Path(project).resolve()
    package=project/'docs/core_catalog/sqlite_catalog'
    vendor=project/'third_party/lmx_c99_compact/vendor/sqlite3'
    bridge=project/'docs/core_catalog/bridge'
    subprocess.run(['python3',str(package/'tools/emit_schema.py')],check=True)
    inputs=[vendor/'sqlite3.c',vendor/'sqlite3.h',bridge/'lmx_catalog_bridge.c',
            bridge/'lmx_catalog_bridge.h',package/'native/sqlite_catalog.c',
            package/'native/sqlite_catalog.h',package/'native/schema_generated.inc',
            package/'schema.sql',package/'validation/native_probe.c']
    before={str(p.relative_to(project)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
    with tempfile.TemporaryDirectory(prefix='lmx-sqlite-native-') as directory:
        build=Path(directory)
        include=['-I',str(bridge),'-I',str(vendor),'-I',str(package/'native')]
        sources=[vendor/'sqlite3.c',bridge/'lmx_catalog_bridge.c',package/'native/sqlite_catalog.c',package/'validation/native_probe.c']
        objects=[]
        for i,source in enumerate(sources):
            target=build/(str(i)+'.o')
            flags=['-std=c99','-O1']
            if i: flags+=['-Wall','-Wextra','-Werror']
            subprocess.run(['cc',*flags,*include,'-c',str(source),'-o',str(target)],check=True)
            objects.append(str(target))
        executable=build/'probe'
        subprocess.run(['cc',*objects,'-ldl','-lpthread','-lm','-o',str(executable)],check=True)
        completed=subprocess.run([str(executable),str(build/'fixture.sqlite')],capture_output=True,text=True)
        if completed.stderr: print(completed.stderr,end='')
        result=json.loads(completed.stdout)
        after={str(p.relative_to(project)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
        if before!=after: raise RuntimeError('native test input changed during compilation/execution')
        result.update({'lmx_execution':'NOT_RUN','compiler':'C99 -Wall -Wextra -Werror (gate/probe)',
                       'sqlite_source_sha256':hashlib.sha256((vendor/'sqlite3.c').read_bytes()).hexdigest(),
                       'gate_sha256':hashlib.sha256((package/'native/sqlite_catalog.c').read_bytes()).hexdigest(),
                       'schema_sha256':hashlib.sha256((package/'schema.sql').read_bytes()).hexdigest(),
                       'inputs_sha256':before})
        report.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2))
        if completed.returncode: raise SystemExit(completed.returncode)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project',type=Path,default=Path(__file__).resolve().parents[4])
    p.add_argument('--report',type=Path,default=Path(__file__).with_name('native_report.json'))
    a=p.parse_args();run(a.project,a.report)
