"""Identify compact heads ending in an operator on the accepted P0."""
from pathlib import Path
import argparse
import json
import re
import subprocess

ROOT=Path.cwd()
HEAD=re.compile(r'^\s*frame head="(.*?)" body=.*\{[^}]*\bCOMPACT\b[^}]*\}',re.M)
OPS=set("+-*/%=!<>&|^~")


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("graph",type=Path)
    cli.add_argument("stage",type=Path)
    cli.add_argument("out",type=Path)
    args=cli.parse_args()
    manifest=ROOT/"tests/parser/current/expectations.json"
    parser_paths={ROOT/row["path"] for row in json.loads(manifest.read_text(encoding="utf-8"))}
    graph_paths={p for p in (args.stage/"tests/graph").iterdir() if p.suffix in (".lm2", ".lm3", ".lmx")}
    paths=sorted(parser_paths|graph_paths)
    hits=[]
    for source in paths:
        run=subprocess.run([args.graph,"0","entry","0","--","p0",source,"nodes"],capture_output=True,text=True,
                           encoding="utf-8",errors="replace",timeout=15)
        names=sorted({m[1] for m in HEAD.finditer(run.stdout) if m[1] and m[1][-1] in OPS})
        if names:
            hits.append((source.as_posix(),names))
    args.out.write_text(json.dumps({"sources":len(paths),"hits":hits},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"{len(paths)} sources, {len(hits)} with an operator at the end of a compact head")
    for file,names in hits:
        print(Path(file).name, ", ".join(names))


if __name__=="__main__":
    main()

