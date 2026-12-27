"""An ephemeral TLS server on loopback. Assertions run in transport_check.lm2."""
import os
import ssl
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

payload = b"01234567\0" + b"9abcdef"
visits = {}


class Peer(BaseHTTPRequestHandler):
    def do_GET(self):
        asked = self.headers.get("Range")
        visits[self.path] = n = visits.get(self.path, 0) + 1
        if self.path == "/redirect-http":
            self.send_response(302)
            self.send_header("Location", f"http://127.0.0.1:{self.server.clear_port}/ok")
            self.end_headers()
            return
        if self.path not in ("/ok", "/resume", "/restart", "/broken"):
            self.send_error(404)
            return
        if self.path in ("/resume", "/restart"):
            # Require a Range request after a short first response. Only the
            # server ignoring Range gets a third run, without the Range header.
            if (n == 2 and asked != "bytes=8-") or (n > 2 and (self.path == "/resume" or asked)):
                self.send_error(409)
                return
        offset = int(asked[6:-1]) if asked and self.path != "/restart" else 0
        self.send_response(206 if offset else 200)
        if offset:
            self.send_header("Content-Range", f"bytes {offset}-15/16")
        self.send_header("Content-Length", str(16 - offset))
        self.end_headers()
        stop = 16
        if self.path == "/broken" or (self.path in ("/resume", "/restart") and n == 1):
            stop = offset + (16 - offset) // 2
        self.wfile.write(payload[offset:stop])


def run(product):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("ca.pem", "key.pem")
    # A forbidden downgrade must fail even when the HTTP endpoint would
    # have returned the complete, correct file.
    with HTTPServer(("127.0.0.1", 0), Peer) as server, HTTPServer(("127.0.0.1", 0), Peer) as clear:
        server.clear_port = clear.server_port
        direct = threading.Thread(target=clear.serve_forever, daemon=True)
        direct.start()
        server.socket = context.wrap_socket(server.socket, server_side=True)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        env = dict(os.environ, TEST_ORIGIN=f"https://127.0.0.1:{server.server_port}",
                   HOME=os.getcwd(), PATH="",
                   NO_PROXY="*", no_proxy="*")
        for name in ("CURL_CA_BUNDLE", "TEST_UNTRUSTED", "SSL_CERT_FILE", "SSL_CERT_DIR"):
            env.pop(name, None)
        try:
            wrong = str(Path("../other/ca.pem").resolve())
            subprocess.run([product], env=dict(env, TEST_UNTRUSTED="1", CURL_CA_BUNDLE=wrong),
                           check=True, timeout=45)
            # No PEM on the command line or in the environment. Test the public
            # certificate embedded at build time, independently of the OS store.
            subprocess.run([product], env=env, check=True, timeout=45)
        finally:
            server.shutdown()
            thread.join()
            clear.shutdown()
            direct.join()


class Mirror(BaseHTTPRequestHandler):
    def do_GET(self):
        with open("requests.log", "ab") as log:
            log.write(self.path.encode("ascii") + b"\n")
        allowed = ("/primary/modules.lmx", "/mirror/modules.lmx",
                   "/primary/release-1/toy.lm2", "/mirror/v1/toy.lm2",
                   "/primary/main/toy.lm2", "/mirror/main/toy.lm2",
                   "/primary/commander.zip", "/mirror/commander.zip",
                   "/primary/player.zip", "/mirror/player.zip",
                   "/primary/update.zip", "/mirror/update.zip")
        if self.path not in allowed:
            self.send_error(404)
            return
        try:
            body = Path("server" + self.path).read_bytes()
        except FileNotFoundError:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("ca.pem", "key.pem")
    with HTTPServer(("127.0.0.1", 0), Mirror) as server:
        server.socket = context.wrap_socket(server.socket, server_side=True)
        Path("requests.log").touch()
        Path("origin.tmp").write_text(f"https://127.0.0.1:{server.server_port}")
        Path("origin.tmp").rename("origin")
        server.serve_forever()


if __name__ == "__main__":
    if sys.argv[1] == "--serve":
        serve()
    else:
        run(sys.argv[1])
