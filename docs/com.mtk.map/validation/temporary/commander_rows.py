"""TEMPORARY — export the Commander build's method catalogue from the Tool's lmx.rows.

The private database is the normal catalogue of the program. Never serve it or the
rows file. A fresh database receives only the public projection. In particular no
SQLite page in the distributed file has ever held a literal or diagnostic.
"""
from contextlib import closing
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue

IDENT = r"[A-Za-z_][A-Za-z_0-9]*"
SOURCE = re.compile(r"src/(?:modules/[a-zA-Z_][a-zA-Z_0-9]*|program|recipe)\.lm2")
METHOD = re.compile(IDENT + r"(?:\\" + IDENT + ")+")
NAME = re.compile(IDENT)


def verify(db, build):
    if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
        raise ValueError("Invalid catalogue")
    if db.execute("PRAGMA foreign_key_check").fetchall():
        raise ValueError("Broken catalogue references")
    if db.execute("SELECT tree,entries,outcome,errors,unwritten,unknown FROM walk").fetchall() != [
            ("src", "", 0, 0, 0, "")] or not catalogue.walk_fresh(build, db):
        raise ValueError("No complete, current application walk")
    for table in ("file", "walk_source", "walk_listing", "walk_recipe"):
        for path, in db.execute(f"SELECT path FROM {table}"):
            if not SOURCE.fullmatch(path):
                raise ValueError("Not a public Commander input path")


def export(build):
    product = build / "product/lmx"
    rows = catalogue.rows_beside(product)
    target = build / "build.sqlite"
    with TemporaryDirectory(dir=product.parent) as work:
        private = Path(work) / "lmx"
        report = catalogue.build_application(build, private, "src", rows=rows)
        if report["result"] != "passed":
            raise ValueError("Could not import the Tool's rows")
        public = Path(work) / "public.sqlite"
        with closing(catalogue.connect_at(catalogue.beside_database(private), write=False)) as src, \
                closing(catalogue.connect_at(public)) as dst, dst:
            verify(src, build)
            if src.execute("SELECT 1 FROM file WHERE code<>0").fetchone():
                raise ValueError("Reader refused a module")
            # file.nodes counts the full input. Only module roots are public in node.
            for table in ("file", "walk", "walk_source", "walk_listing", "walk_recipe"):
                items = src.execute(f"SELECT * FROM {table}")
                placeholders = ",".join("?" for _ in items.description)
                dst.executemany(f"INSERT INTO {table} VALUES ({placeholders})", items)
            roots = set()
            for f, n, pos, number, name in src.execute(
                    "SELECT file,id,idx,number,name FROM node WHERE kind='frame' AND parent=0 AND ref=0"):
                if name not in ("include", "import") and NAME.fullmatch(name):
                    roots.add(name)
                    dst.execute("INSERT INTO node VALUES(?,?,0,?,'frame',?,0,?,'','')", (f, n, pos, number, name))
            methods = [(n, path) for n, path in src.execute("SELECT number,path FROM method")
                       if path.partition("\\")[0] in roots and METHOD.fullmatch(path)]
            if not methods:
                raise ValueError("No methods reached in Commander modules")
            dst.executemany("INSERT INTO method VALUES(?,?)", methods)
            kept = {n for n, _ in methods}
            dst.executemany("INSERT INTO call VALUES(?,?)",
                            ((a, b) for a, b in src.execute("SELECT caller,callee FROM call")
                             if a in kept and b in kept))
            dst.executemany("INSERT INTO binding VALUES(?,?,?,?,?,?)",
                            (row for row in src.execute("SELECT module,holder,method,name,level,idx FROM binding")
                             if row[0] in roots and all(not word or NAME.fullmatch(word) for word in row[:4])))
            verify(dst, build)
            counts = {t: dst.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                      for t in ("file", "method", "call", "binding")}
        public.replace(target)
    print("Commander application catalogue", counts)


if __name__ == "__main__":
    export(Path(sys.argv[1]).resolve())
