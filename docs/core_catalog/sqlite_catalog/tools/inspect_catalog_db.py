#!/usr/bin/env python3
"""Read/query the active catalogue, or recover exact saved LMX source files."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import sqlite3
from catalog_store import active_snapshot, names

def read_connection(path):
    # pathlib.as_uri safely quotes #, ?, spaces and non-ASCII in a real filename.
    connection=sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True,isolation_level=None)
    connection.execute('PRAGMA query_only=ON')
    return connection

def export_sources(connection, table, snapshot, destination=None, verify_against=None):
    t=names(table)
    records=connection.execute(
        f'SELECT f.path,f.sha256,b.bytes FROM {t["files"]} f '
        f'JOIN {t["blobs"]} b ON b.sha256=f.sha256 WHERE f.snapshot_id=? ORDER BY f.path',
        (snapshot,))
    count=0
    destination=Path(destination).resolve() if destination else None
    source=Path(verify_against).resolve() if verify_against else None
    # Export only into an empty directory; validate every stored relative path.
    if destination:
        if destination.exists() and any(destination.iterdir()):
            raise ValueError('source export requires an empty destination directory')
        destination.mkdir(parents=True,exist_ok=True)
    for path,digest,content in records:
        relative=PurePosixPath(path)
        if (relative.is_absolute() or '..' in relative.parts or '\\' in path or
            not relative.parts or '\x00' in path or PureWindowsPath(path).drive):
            raise ValueError('unsafe stored source path: '+path)
        if hashlib.sha256(content).hexdigest()!=digest:
            raise ValueError('stored source hash mismatch: '+path)
        if source and (source/path).read_bytes()!=content:
            raise ValueError('source bytes differ: '+path)
        if destination:
            target=destination/path
            # This export profile requires a fresh caller-owned directory with
            # no concurrent external mutation. These checks are not a portable
            # directory-fd/openat race-proof filesystem sandbox.
            current=destination
            for part in relative.parts[:-1]:
                current=current/part
                if current.is_symlink(): raise ValueError('symlink in export path')
                current.mkdir(exist_ok=True)
            with target.open('xb') as out:
                out.write(content)
        count+=1
    return {'files_verified':count,'exact_bytes':'PASS'}

def inspect(path,table='lmx_catalog',symbol=None,limit=20,export=None,verify=None,snapshot=None):
    if not 1<=limit<=1000: raise ValueError('limit must be 1..1000')
    connection=read_connection(path)
    try:
        connection.execute('BEGIN')
        snapshot=snapshot or active_snapshot(connection,table)
        if snapshot is None: raise ValueError('no active snapshot')
        t=names(table)
        row=connection.execute(f'SELECT source_mode,owner_key,coverage_json,source_digest '
                               f'FROM {t["snapshot"]} WHERE snapshot_id=?',(snapshot,)).fetchone()
        if row is None: raise ValueError('snapshot not found')
        result={'snapshot_id':snapshot,'mode':row[0],'owner':row[1],
                'coverage':json.loads(row[2]),'source_digest':row[3]}
        if symbol is not None:
            rows=connection.execute(f'SELECT s.entry_id,s.component_id,s.name,s.signature,s.status,'
                f'p.status AS adapter_status FROM {t["symbols"]} s LEFT JOIN {t["adapter_plans"]} p '
                'ON p.snapshot_id=s.snapshot_id AND p.entry_id=s.entry_id '
                'WHERE s.snapshot_id=? AND instr(s.name,?)>0 ORDER BY s.name,s.component_id LIMIT ?',
                (snapshot,symbol,limit)).fetchall()
            keys=('id','component','name','signature','catalog_status','adapter_status')
            result['symbols']=[dict(zip(keys,row)) for row in rows]
        if export or verify:
            result['source_roundtrip']=export_sources(connection,table,snapshot,export,verify)
        connection.execute('COMMIT')
        return result
    finally:
        connection.close()

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db',type=Path,required=True)
    p.add_argument('--table',default='lmx_catalog')
    p.add_argument('--snapshot')
    p.add_argument('--symbol')
    p.add_argument('--limit',type=int,default=20)
    p.add_argument('--export-sources',type=Path)
    p.add_argument('--verify-against',type=Path)
    a=p.parse_args()
    print(json.dumps(inspect(a.db,a.table,a.symbol,a.limit,a.export_sources,a.verify_against,a.snapshot),
                     ensure_ascii=False,indent=2))
