# Working tool of coder: does the command rows_set.py uses to stop a row (`taskkill /PID n /T /F`) stop a process
# tree on this machine now? A harmless tree is started: a shell that waits, with a child that waits.
import subprocess
import sys
import time

shell = subprocess.Popen(["C:/Git/usr/bin/bash.exe", "-c", "sleep 60 & sleep 60 & wait"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
time.sleep(2)
done = subprocess.run(["taskkill", "/PID", str(shell.pid), "/T", "/F"], capture_output=True, text=True, errors="replace")
print("taskkill exit", done.returncode)
print("stdout:", done.stdout.strip()[:400])
print("stderr:", done.stderr.strip()[:400])
try:
    shell.communicate(timeout=10)
    print("the shell ended")
except subprocess.TimeoutExpired:
    print("THE SHELL IS STILL ALIVE after taskkill")
    shell.kill()
time.sleep(1)
left = subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout
print("sleep.exe processes now:", left.count("sleep.exe"))
sys.exit(0)
