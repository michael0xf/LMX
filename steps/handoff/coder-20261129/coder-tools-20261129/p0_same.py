# Compare the answers of two Graph producers over every case of the parser corpus, word for word (`p0 FILE`, `flags`,
# `nodes`): the process exit, stdout and the P0 diagnostic of stderr must be the same. Working tool of coder.
# A process that did not start (an NT status of 0xC0000000 or more) is no verdict: it is started once more, and a second
# failure stops the comparison (exit 1) -- two processes that did not start are never counted as one answer.
#   python -I p0_same.py GRAPH_A GRAPH_B CORPUS_DIR EXPECTATIONS_JSON
import json
import os
import subprocess
import sys
import time

NT_STATUS = 0xC0000000


def started(done):
    return (done.returncode & 0xFFFFFFFF) < NT_STATUS


def run(exe, path, *words):
    command = [exe, "0", "entry", "0", "--", "p0", path, *words]
    p = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if not started(p):
        time.sleep(1.0)
        p = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if not started(p):
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (exe[-60:], p.returncode, path[-60:]))
    out = p.stdout.replace(b"\r\n", b"\n")
    err = b"\n".join(l for l in p.stderr.replace(b"\r\n", b"\n").split(b"\n") if not l.startswith(b"l2_eternal_driver"))
    return p.returncode, out, err


def main():
    a, b, corpus, expectations = sys.argv[1:5]
    wanted = {e["path"].split("/")[-1] for e in json.load(open(expectations, encoding="utf-8"))}
    same = differ = 0
    for name in sorted(n for n in os.listdir(corpus) if n.endswith(".lmx") and n in wanted):
        path = os.path.join(corpus, name)
        for words in ((), ("flags",), ("nodes",)):
            ra, rb = run(a, path, *words), run(b, path, *words)
            if ra == rb:
                same += 1
            else:
                differ += 1
                print("DIFFERENT", name, words or "plain", ra[0], rb[0])
    print("SAME %d, DIFFERENT %d" % (same, differ))
    return 1 if differ else 0


if __name__ == "__main__":
    sys.exit(main())
