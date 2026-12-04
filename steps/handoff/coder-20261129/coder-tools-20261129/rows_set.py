"""Run a graph row list through lmxtool graph-check on an explicitly given set (a mutant's runtime with the
candidate's tool, frontend and graph producer).

    python rows_set.py LIST.tsv OUT_DIR STAGE TOOL FE RT_DIR GRAPH_EXE FIXTURES_DIR

A row is done when OUT_DIR/<name>.verdict exists (the run can be resumed). The verdict file holds the same four
parts as the verdicts of sf12_regress.py: `exit N | interp=.. native=.. forced=.. | interp:<answer> native:<answer>
forced:<answer> | interp:<after> native:<after> forced:<after>`. The answer of a run is the interpreter's `ans N`
(`graph: run answered N`), `ok` for a completed program, `stop` for an image whose R0 was stopped.

The bound of a row is LIMIT seconds. A row that does not end is stopped by the runner and recorded as a time-out
(exit TIMEOUT). The stop of 2026-11-28 (coder): the tool and EVERY process of its family are ended by
TerminateProcess through the process list, the tool first, and the end is checked; then the runner waits with a
bound. The former stop (`taskkill /PID n /T /F`, then a wait without a bound) stopped one child and left the tool
alive on 2026-11-28 at 14:36, and the row ran 45 minutes. If the family does not end, the runner writes the row and
STOPS THE PART: a row that was not stopped is not a result.

Exit 1 when no row was run (a row that fails its expectation is the normal result for a caught mutant).
"""
import hashlib
import io
import os
import re
import signal
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
CF = REPO + "/build2/codex_fix250generationchain01"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
PARTS = (("interp", "interp.log"), ("native", "native/run.log"), ("forced", "forced/run.log"))
LIMIT = 900
WAIT_AFTER_STOP = 60

IS_WIN = sys.platform == "win32"
if IS_WIN:
    import ctypes
    from ctypes import wintypes

    KERNEL = ctypes.WinDLL("kernel32", use_last_error=True)
    TH32CS_SNAPPROCESS = 0x2
    PROCESS_TERMINATE = 0x1
    SYNCHRONIZE = 0x100000
    WAIT_TIMEOUT = 0x102


    class ENTRY(ctypes.Structure):
        _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                    ("th32DefaultHeapID", ctypes.POINTER(ctypes.c_ulong)), ("th32ModuleID", wintypes.DWORD),
                    ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", ctypes.c_long),
                    ("dwFlags", wintypes.DWORD), ("szExeFile", wintypes.WCHAR * 260)]


    def processes():
        snapshot = KERNEL.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
        if snapshot == ctypes.c_void_p(-1).value:
            raise OSError(ctypes.get_last_error(), "CreateToolhelp32Snapshot")
        entry = ENTRY()
        entry.dwSize = ctypes.sizeof(entry)
        rows = []
        more = KERNEL.Process32FirstW(snapshot, ctypes.byref(entry))
        while more:
            rows.append((int(entry.th32ProcessID), int(entry.th32ParentProcessID)))
            more = KERNEL.Process32NextW(snapshot, ctypes.byref(entry))
        KERNEL.CloseHandle(snapshot)
        return rows
else:
    def processes():
        rows = []
        for name in os.listdir("/proc"):
            if not name.isdigit():
                continue
            try:
                with io.open("/proc/%s/stat" % name, encoding="ascii", errors="replace") as handle:
                    stat = handle.read()
                rows.append((int(name), int(stat[stat.rfind(")") + 2:].split()[1])))
            except (OSError, ValueError, IndexError):
                continue
        return rows

    def alive(pid):
        try:
            os.kill(pid, 0)
            return True
        except OSError:
            return False

    def terminate(pid):
        # The runner spawns the tool with start_new_session: the pid leads its own
        # group, so the group kill ends the tool's family with it.
        try:
            os.killpg(pid, signal.SIGKILL)
            return True
        except OSError:
            pass
        try:
            os.kill(pid, signal.SIGKILL)
            return True
        except OSError:
            return False


def family(root):
    children = {}
    for pid, parent in processes():
        children.setdefault(parent, []).append(pid)
    found = []
    stack = [root]
    while stack:
        for pid in children.get(stack.pop(), []):
            found.append(pid)
            stack.append(pid)
    return found


def stop_tree(root):
    """The root first (it makes no more children), then its family again and again until none is left."""
    history = []
    terminate(root)
    for attempt in range(8):
        left = [pid for pid in [root] + family(root) if alive(pid)]
        history.append(left)
        if not left:
            return True, history
        for pid in left:
            terminate(pid)
        time.sleep(0.5)
    return False, history


def read(path):
    return open(path, encoding="utf-8", errors="replace").read() if os.path.isfile(path) else ""


def after(text):
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    return hashlib.sha256(match.group(1).encode("utf-8")).hexdigest()[:16] if match else "-"


def answer(text):
    match = re.search(r"graph: run answered (\d+)", text)
    if match:
        return "ans" + match.group(1)
    if "lmx: R0 was stopped" in text:
        return "stop"
    return "ok" if "42 checks, 0 roots" in text else "?"


def main():
    list_path, out, stage, tool, frontend, runtime, graph, fixtures = sys.argv[1:9]
    # The frontend-bundle argument B: on Windows the pinned cold candidate; on another host
    # the bundle the caller passes is the frontend's own directory (tools/build_from_seed.sh).
    base = BASE if IS_WIN else os.path.dirname(os.path.abspath(frontend))
    os.makedirs(out, exist_ok=True)
    done = 0
    failed = 0
    for line in io.open(list_path, encoding="utf-8").read().splitlines()[1:]:
        if not line.strip():
            continue
        name, kind, source, pin, entry = line.split("\t")
        verdict = "%s/%s.verdict" % (out, name)
        if os.path.exists(verdict):
            continue
        row = "%s/%s" % (out, name)
        source_file = "%s/%s.lm3" % (fixtures, name)
        if not os.path.isfile(source_file):
            source_file = "%s/%s.lm2" % (fixtures, name)
        command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, base, frontend, runtime, graph, row,
                   source_file, "%s/%s.expected" % (fixtures, name)] + pin.split() + ([entry] if entry else [])
        process = subprocess.Popen(command, cwd=stage, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, errors="replace",
                                   start_new_session=not IS_WIN)
        timed_out = False
        note = ""
        try:
            stdout, stderr = process.communicate(timeout=LIMIT)
        except subprocess.TimeoutExpired:
            timed_out = True
            stopped, history = stop_tree(process.pid)
            note = "ROWS-SET: the row did not end in %d s; the tool and its family were stopped %s (%s)\n" % (
                LIMIT, "and checked gone" if stopped else "BUT SOME ARE ALIVE", "; ".join(",".join(map(str, h)) or "-" for h in history))
            try:
                stdout, stderr = process.communicate(timeout=WAIT_AFTER_STOP)
            except subprocess.TimeoutExpired:
                stdout, stderr = "", ""
                note += "ROWS-SET: the tool did not end %d s after the stop; the part is stopped here\n" % WAIT_AFTER_STOP
        if timed_out:
            stdout = note + (stdout or "")
        with io.open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(stdout or "")
            handle.write(stderr or "")
        verdicts = []
        for text in (stdout or "").splitlines():
            words = text.split()
            if len(words) >= 4 and words[0] == "GRAPH-CHECK":
                verdicts.append("%s=%s" % (words[1], words[3]))
        texts = dict((mode, read("%s/%s" % (row, part))) for mode, part in PARTS)
        text = "exit %s | %s | %s | %s" % (
            "TIMEOUT" if timed_out else process.returncode, " ".join(verdicts),
            " ".join("%s:%s" % (mode, answer(texts[mode])) for mode, _ in PARTS),
            " ".join("%s:%s" % (mode, after(texts[mode])) for mode, _ in PARTS))
        with io.open(verdict, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        done += 1
        if timed_out or process.returncode != 0:
            failed += 1
        if timed_out and "part is stopped here" in (stdout or ""):
            print("rows %d, failed (tool exit not 0) %d; STOPPED at %s: the tool was not stopped" % (done, failed, name))
            raise SystemExit(3)
    print("rows %d, failed (tool exit not 0) %d" % (done, failed))
    raise SystemExit(0 if done else 1)


if __name__ == "__main__":
    main()
