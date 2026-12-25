"""TEMPORARY — loopback client for the LMX Commander handbook."""
import http.client
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import sqlite3
import shutil
from contextlib import closing
import tempfile


def exercise_agent(port, root):
    # Only the URL is known to the client. First fetch the instructions and
    # send each advertised message verbatim, including both invoke forms.
    def request(path, status=200, body=None, **headers):
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=6)
        if body is not None:
            headers.setdefault("Content-Type", "application/lmx")
        try:
            conn.request("POST" if body is not None else "GET", path, body, headers)
            r = conn.getresponse()
            data = r.read()
            assert r.status == status, (path, status, r.status, data[:300])
            return data, r.headers
        finally:
            conn.close()

    native = (root / "text_api.lmx").is_file()
    descriptor = request("/agent")[0].decode()
    assert "/agent/graph" in descriptor and "/agent/catalogue" in descriptor
    messages = re.findall(r'^```lmx\n(.*?)^```$', descriptor, re.M | re.S)
    assert len(messages) == 6
    def send(msg, status=200):
        data, h = request("/agent", status, msg.encode())
        assert h["Content-Type"] == "application/lmx"
        tag = re.search('id: "([^"]+)"', msg)[1]
        assert f'correlation: "{tag}"'.encode() in data
        return data
    current, catalogue, lookup, select, tools, invoke = messages
    assert "/agent/build" in descriptor and "/agent/graph?root=panel" in descriptor
    panel_before, meta = request("/agent/graph?root=panel")
    assert b"focus :int 1" in panel_before
    result = send(current)
    assert b'key: "copy"' in result and b'row: "2"' in result
    listing = send(catalogue)
    assert b'count: 2' in listing
    selected = send(lookup)
    assert b'count: 1' in selected and b'key: "copy"' in selected
    assert b'count: 0' in send(lookup.replace('"copy"', '"missing"').replace("lookup-1", "empty-1"))
    assert b'key: "view"' in send(select)
    panel_after, new_meta = request("/agent/graph?root=panel")
    assert b"focus :int 0" in panel_after and meta["ETag"] != new_meta["ETag"]
    request("/agent/graph?root=panel", 412, Range="bytes=2-", **{"If-Match":meta["ETag"]})
    methods = send(tools)
    if native:
        value = re.search(r'^\s*json: (.+)$', methods.decode(), re.M)[1]
        table = json.loads(json.loads(value.replace(r"\173", "{")))
        assert [row["name"] for row in table["tools"]] == ["current", "select", "catalogue"]
    else:
        assert all(f'name: "{name}"'.encode() in methods for name in ["current", "catalogue", "select"])
    assert send(invoke) == selected.replace(b"lookup-1", b"call-1")
    assert b'key: "view"' in send(current.replace("read-1", "read-2"))
    assert b'key: "copy"' in send(invoke.replace("call-1","call-2").replace('"catalogue"', '"select"'))
    assert b'row: "2"' in send(invoke.split('                arguments:')[0].replace('call-1', 'call-3').replace('"catalogue"', '"current"'))
    assert b'failure:' in send(select.replace('view','absent').replace('select-1','select-2'),404)
    assert b'failure:' in send(current.replace("current:", "unknown:").replace("read-1","other"),422)
    request("/agent", 400, b'message:\n    id: "partial')
    request("/agent", 400, (select + current).encode())
    request("/agent", 400, current.encode()+b"\x00")
    request("/agent", 413 if native else 400, b' ' * (131073 if native else 8193))
    request("/agent", 400, select.replace("select-1", "bad id").encode())
    request("/agent", 400, select.replace("select-1", "x" * 33).encode())
    request("/agent", 400, select.replace('    expression:', '    id: "another"\n    expression:').encode())
    request("/agent", 400, (select + '        current:\n').encode())
    request("/agent", 422 if native else 400, invoke.replace('            params:', '            method: "tools/list"\n            params:').encode())
    request("/agent", 422 if native else 400, invoke.replace('                arguments:', '                name: "select"\n                arguments:').encode())
    request("/agent", 415, select.encode(), **{"Content-Type":"text/plain"})
    assert b'key: "copy"' in send(current.replace("read-1","read-3"))
    database, h = request("/agent/catalogue")
    assert h["Content-Type"] == "application/vnd.sqlite3"
    assert database.startswith(b"SQLite format 3\0")
    db = root / "download.sqlite"
    db.write_bytes(database)
    with closing(sqlite3.connect(db.as_uri()+"?mode=ro", uri=True)) as conn:
        token, = conn.execute("select value_text from lmx_catalogue where record_key='@snapshot'").fetchone()
        assert f'publication: "{token}"'.encode() in listing
        query = Path("docs/runtime_server/fixtures/catalogue/queries/00_validate.sql")
        assert conn.execute(query.read_text(encoding="utf-8")).fetchall() == []
    build, h = request("/agent/build")
    assert h["Content-Type"] == "application/vnd.sqlite3"
    db = root / "build.sqlite"
    db.write_bytes(build)
    with closing(sqlite3.connect(db.as_uri()+"?mode=ro", uri=True)) as conn:
        assert conn.execute("PRAGMA integrity_check").fetchall() == [("ok",)]
        calls = conn.execute("""SELECT b.path FROM call c
            JOIN method a ON a.number = c.caller JOIN method b ON b.number = c.callee
            WHERE a.path = ?""", (r"ai_server\request\handle" if native else r"HelpAgent\request\serve",)).fetchall()
        assert (r"ai\message\send",) in calls
        assert not conn.execute("SELECT * FROM node WHERE parent <> 0 OR kind <> 'frame'").fetchall()
    request("/agent/graph?root=unknown", 400)
    document, h = request("/agent/graph")
    assert document.startswith(b'document:') and b'F5' in document
    part, _ = request("/agent/graph?key=copy")
    assert part.startswith(b'item:') and b'F5' in part and b'F3' not in part
    request("/agent/graph?key=missing", 404)
    # Cut inside a UTF-8 code point, then reassemble before decoding.
    stop = document.index('П'.encode())
    a, hdr = request("/agent/graph",206,Range=f"bytes=0-{stop}")
    tail = {"Range":f"bytes={stop+1}-","If-Match":hdr['ETag']}
    b, _ = request("/agent/graph",206,**tail)
    assert a+b == document
    request("/agent/graph",428,Range="bytes=1-")
    request("/agent/graph",416,Range="bytes=8-2")
    request("/agent/graph",416,Range="bytes=0-1,3-4")
    request("/agent/graph",416,Range="bytes=18446744073709551616-")
    request("/agent/graph",416,Range=f"bytes={len(document)}-")
    original = root / "keys.lmx"
    saved = original.read_bytes()
    original.write_bytes(document)
    assert request("/agent/graph")[0] == document
    original.write_bytes(saved.replace(b"F3",b"F4"))
    request("/agent/graph",412,**tail)
    assert b"F4" in request("/agent/graph")[0]
    assert b"F3" in send(catalogue.replace("list-1", "list-2"))
    original.write_bytes(saved)
    print("Agent endpoint OK: self-description, messages, invoke, panel, SQLite, graph, ranges, revision")


def check(app, source, document):
    local = app.stdout.readline().rstrip(b"\r\n")
    port = int(app.stdout.readline())
    assert app.stdout.readline().strip() == f"http://127.0.0.1:{port}/agent".encode()
    print("panel", local.decode("utf-8"))
    exercise_agent(port, source.parent)

    def exchange(method, path, status, body):
        client = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            client.request(method, path)
            reply = client.getresponse()
            data = reply.read()
            print(method, path, reply.status, len(data))
            assert (reply.status, data) == (status, body), (path, reply.status, data[:120])
            return reply.headers
        finally:
            client.close()

    view, copy = [s.encode("utf-8") for s in re.findall(r'text: "([^"]+)"', document)[:2]]
    assert local == copy
    assert exchange("GET", "/help/copy", 200, local)["Content-Type"] == "text/plain; charset=utf-8"
    exchange("GET", "/help/view", 200, view)
    assert int(exchange("HEAD", "/help/copy", 200, b"")["Content-Length"]) == len(local)
    exchange("GET", "/help/missing", 404, b"Unknown article")
    exchange("GET", "/help/", 404, b"")
    assert exchange("POST", "/help/copy", 405, b"")["Allow"] == "GET, HEAD"
    # Append a third entry to a private copy. The next request must see it.
    addition = '    item:\n        key: "move"\n        caption: "F6"\n        payload:\n            text: "F6 — Перемещение."\n'
    if 'key: "move"' not in document:
        source.write_text(document.rstrip() + "\n" + addition, encoding="utf-8")
    exchange("GET", "/help/move", 200, "F6 — Перемещение.".encode("utf-8"))
    exchange("GET", "/help/copy", 200, local)
    source.write_text('other: "empty"\n', encoding="utf-8")
    exchange("GET", "/help/view", 500, b"Invalid document")
    source.unlink()
    exchange("GET", "/help/view", 500, b"Cannot read document")
    exchange("POST", "/finish", 200, b"finished")
    assert app.wait(timeout=5) == 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    path = Path("docs/com.mtk.map/lmx_commander/examples/keys.lmx")
    text = path.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / path.name
        source.write_text(text, encoding="utf-8")
        shutil.copyfile(path.with_name("endpoint.md"), source.with_name("endpoint.md"))
        shutil.copyfile(sys.argv[2], source.with_name("keys.sqlite"))
        build = Path(sys.argv[2]).with_name("build.sqlite")
        shutil.copyfile(build, source.with_name(build.name))
        for name in ("text_api.lmx", "session.md"):
            if build.with_name(name).is_file():
                shutil.copyfile(build.with_name(name), source.with_name(name))
        env = {k:v for k,v in os.environ.items() if not k.startswith(("LMX_AI_", "LMX_MCP_"))}
        with subprocess.Popen([str(Path(sys.argv[1]).resolve())], cwd=tmp, env=env, stdout=subprocess.PIPE) as app:
            try:
                check(app, source, text)
            finally:
                if app.poll() is None:
                    app.kill()
    print("Commander help OK")
