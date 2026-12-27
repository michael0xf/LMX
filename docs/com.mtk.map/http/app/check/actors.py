"""Exercise two independent HTTP actors in one LMX process on loopback."""
from concurrent.futures import ThreadPoolExecutor
import http.client
import socket
import subprocess
import sys


def call(port, label, method="GET", path="/"):
    client = http.client.HTTPConnection("127.0.0.1", port, timeout=4)
    try:
        client.request(method, path)
        response = client.getresponse()
        data = response.read()
        if response.status != 200 or data != label:
            raise RuntimeError((port, response.status, data))
    finally:
        client.close()


def exercise(program):
    with subprocess.Popen([program], stdout=subprocess.PIPE) as server:
        try:
            ports = {}
            for _ in range(2):
                which, port = map(int, server.stdout.readline().split())
                ports[which] = port
            left, right = ports[1], ports[2]
            if not left or not right or left == right:
                raise RuntimeError(ports)
            with ThreadPoolExecutor(max_workers=6) as pool:
                pending = [pool.submit(call, *args) for _ in range(12)
                           for args in ((left, b"one"), (right, b"two"))]
                for job in pending:
                    job.result()
            # The second listener and even its unfinished request must
            # remain usable after the first actor releases its loop.
            with socket.create_connection(("127.0.0.1", right), timeout=4) as partial:
                partial.sendall(b"GET / HTTP/1.1\r\nHost: test\r\n")
                call(right, b"two")
                call(left, b"one", "POST", "/finish")
                if server.stdout.readline().strip() != b"closed 1":
                    raise RuntimeError("First actor did not finish independently")
                partial.sendall(b"\r\n")
                reply = http.client.HTTPResponse(partial)
                reply.begin()
                if reply.status != 200 or reply.read() != b"two":
                    raise RuntimeError("Lost pending request")
            call(right, b"two")
            call(right, b"two", "POST", "/finish")
            if server.stdout.readline().strip() != b"closed 2" or server.wait(timeout=5):
                raise RuntimeError("Missing second shutdown or actor reply")
            print("PASS: two HTTP actors, independent connections and shutdown")
        finally:
            if server.poll() is None:
                server.kill()


if __name__ == "__main__":
    exercise(sys.argv[1])
