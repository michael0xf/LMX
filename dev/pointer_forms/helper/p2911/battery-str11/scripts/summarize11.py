import os
import sys

root = sys.argv[1]
controls = sorted(os.listdir(root))
print("control\trc\tanswer\tobserved")
for name in controls:
    d = os.path.join(root, name)
    if not os.path.isdir(d):
        continue
    rc = ""
    rcpath = os.path.join(root, name + ".interp.rc.txt")
    if os.path.isfile(rcpath):
        with open(rcpath) as f:
            for line in f:
                if line.startswith(name + " interp exit"):
                    rc = line.strip().rsplit(" ", 1)[-1]
    errpath = os.path.join(d, "interp.err")
    answer = ""
    if os.path.isfile(errpath):
        with open(errpath, "rb") as f:
            for line in f.read().decode("utf-8", "replace").splitlines():
                if line.startswith("graph: run answered"):
                    answer = line.strip()
    logpath = os.path.join(d, "interp.log")
    observed = []
    if os.path.isfile(logpath):
        with open(logpath, "rb") as f:
            text = f.read().decode("utf-8", "replace")
        after = text.split("GRAPH-AFTER-BEGIN")
        if len(after) > 1:
            body = after[1].split("GRAPH-AFTER-END")[0]
            grab = False
            for line in body.splitlines():
                s = line.strip()
                if s == "Observed:":
                    grab = True
                    continue
                if grab and s == "end: Observed":
                    grab = False
                    continue
                if grab and s.startswith("int:"):
                    observed.append(s)
    print("%s\t%s\t%s\t%s" % (name, rc, answer, ", ".join(observed)))
