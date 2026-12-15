# Working tool of coder: the same probe on a NATIVE tree (cmd.exe that waits, with a native child that waits): the
# command rows_set.py uses to stop a row must end the parent and the child.
import subprocess
import sys
import time

parent = subprocess.Popen(["C:/Windows/System32/cmd.exe", "/c", "ping -n 90 127.0.0.1 > NUL"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
time.sleep(3)
before = subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout
print("ping.exe before:", before.count("ping.exe"))
done = subprocess.run(["taskkill", "/PID", str(parent.pid), "/T", "/F"], capture_output=True, text=True, errors="replace")
print("taskkill exit", done.returncode)
print("stdout:", done.stdout.strip()[:500])
print("stderr:", done.stderr.strip()[:300])
time.sleep(1)
after = subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout
print("ping.exe after:", after.count("ping.exe"))
alive = any(line.split()[1:2] == [str(parent.pid)] for line in after.splitlines() if line.strip())
print("the parent cmd.exe is alive:", alive)
if alive:
    parent.kill()
sys.exit(0)
