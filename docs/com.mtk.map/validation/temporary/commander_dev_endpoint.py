"""TEMPORARY — private local HTTP transport for one CommanderInvoke session.

Start manually in a terminal. The random URL grants access to this development
session, including tools that run builds. Share it only with the intended local
client. Never publish or proxy this endpoint. Ctrl+C ends the session.
"""
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from http.server import BaseHTTPRequestHandler
import re
import secrets
from socketserver import TCPServer, ThreadingMixIn
import sys
from threading import BoundedSemaphore

from commander_invoke import CommanderInvoke, EXAMPLE


MAX_BODY = 128 * 1024
WAIT_SECONDS = 30


class Handler(BaseHTTPRequestHandler):
    timeout = 8

    def log_message(self, *args):
        pass  # The request path is a secret.

    def reply(self, status, text, media="text/plain; charset=utf-8"):
        self.close_connection = True
        data = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", media)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(data)

    def send_error(self, code, message=None, explain=None):
        self.reply(code, "Invalid request")

    def do_GET(self):
        headers = self.headers
        if (headers.get_all("Host") != [self.server.host] or "Origin" in headers
                or any(k.lower().startswith("sec-fetch-") for k in headers)):
            return self.reply(403, "Local client required")
        path = self.requestline.split()[1]
        if not path.isascii() or not secrets.compare_digest(path, self.server.path):
            return self.reply(404, "Unknown endpoint")
        lengths = headers.get_all("Content-Length", [])
        if (headers.defects or "Transfer-Encoding" in headers or "Content-Encoding" in headers
                or "Expect" in headers or len(lengths) > 1):
            return self.reply(400, "Invalid framing")
        if self.command == "GET":
            if lengths and lengths != ["0"]:
                return self.reply(400, "Unexpected body")
            return self.reply(200, self.server.description)
        if [v.lower() for v in headers.get_all("Content-Type", [])] != ["application/lmx"]:
            return self.reply(415, "Expected application/lmx")
        if not lengths:
            return self.reply(411, "Content-Length required")
        if not re.fullmatch("[1-9][0-9]*", lengths[0]):
            return self.reply(400, "Expected a positive byte count")
        if len(lengths[0]) > 6 or int(lengths[0]) > MAX_BODY:
            return self.reply(413, "Message too large")
        size = int(lengths[0])
        try:
            body = self.rfile.read(size)
            if len(body) != size or b"\0" in body:
                return self.reply(400, "Expected one complete message")
            text = body.decode("utf-8")
        except UnicodeDecodeError:
            return self.reply(400, "Expected UTF-8")
        except TimeoutError:
            return self.reply(408, "Body timeout")
        future = self.server.workers.submit(self.server.client.send, text)
        try:
            answer = future.result(timeout=WAIT_SECONDS)
        except TimeoutError:
            future.cancel()
            return self.reply(504, "Outcome unknown. Check receipt/read with the original requestId.")
        return self.reply(200, answer, "application/lmx")

    do_POST = do_GET


class Endpoint(ThreadingMixIn, TCPServer):
    # TCPServer binds the numeric loopback address without a hostname lookup.
    daemon_threads = True

    def __init__(self, client):
        self.client = client
        self.path = "/agent/" + secrets.token_urlsafe(32)
        self.description = (
            "Private LMX development session. GET this URL for this description. "
            "POST one complete UTF-8 message to this same URL with Content-Type: application/lmx "
            f"and Content-Length in bytes (maximum {MAX_BODY}). Send the block without fences. "
            "Use tools only as authorized. Some tools run builds. Use background for long calls. "
            f"After a {WAIT_SECONDS}-second timeout check receipt/read before taking further action.\n\n"
            f"```lmx\n{EXAMPLE}```\n\n" + client.description())
        super().__init__(("127.0.0.1", 0), Handler)
        self.host = "%s:%d" % self.server_address
        self.slots = BoundedSemaphore(8)
        self.workers = ThreadPoolExecutor(max_workers=4)

    def process_request(self, request, client_address):
        if not self.slots.acquire(blocking=False):
            return self.shutdown_request(request)
        super().process_request(request, client_address)

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self.slots.release()

    def server_close(self):
        super().server_close()
        if hasattr(self, "workers"):
            self.workers.shutdown(wait=False, cancel_futures=True)


if __name__ == "__main__":
    if not sys.stdout.isatty():
        raise SystemExit("Start in a terminal to keep the private URL out of logs")
    with CommanderInvoke() as session, Endpoint(session) as server:
        print("http://" + server.host + server.path, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
