# Working tool of coder: one exercise of the repaired stop of the row runner (rows_set.py, stop_tree) on a real
# case: the interpreter's run of a fixture that does not end. The tool is started, given SECONDS, then stopped by
# stop_tree; the answer must be True and no process of the family may be alive afterwards.
#   python -I rows_stop_test.py GRAPH FILE SECONDS
import subprocess
import sys
import time

sys.path.insert(0, "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
import rows_set

graph, path, seconds = sys.argv[1], sys.argv[2], int(sys.argv[3])
process = subprocess.Popen([graph, "0", "entry", "0", "--", "run", path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
time.sleep(seconds)
root = process.pid
family_before = rows_set.family(root)
started = time.time()
stopped, history = rows_set.stop_tree(root)
elapsed = time.time() - started
left = [pid for pid in [root] + family_before if rows_set.alive(pid)]
try:
    out, _ = process.communicate(timeout=20)
    ended = True
except subprocess.TimeoutExpired:
    ended = False
    out = b""
print("root %d | family before the stop: %s | stopped: %s in %.1f s | history: %s | alive after: %s | the pipe closed: %s | output %d bytes" % (
    root, family_before, stopped, elapsed, history, left, ended, len(out)))
sys.exit(0 if stopped and not left and ended else 1)
