"""TEMPORARY — loopback client for the LMX Commander handbook."""
import http.client
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def check(app, source, document):
    local = app.stdout.readline().rstrip(b"\r\n")
    port = int(app.stdout.readline())
    print("panel", local.decode("utf-8"))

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
        with subprocess.Popen([str(Path(sys.argv[1]).resolve())], cwd=tmp, stdout=subprocess.PIPE) as app:
            try:
                check(app, source, text)
            finally:
                if app.poll() is None:
                    app.kill()
    print("Commander help OK")
