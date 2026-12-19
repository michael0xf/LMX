"""Controlled subprocess for the slot tests. It takes a slot, reports, and holds it or leaves it behind.

    slot_fixture.py SETTINGS.json OPERATION PEAK_MB GO_FILE RESULT_FILE HOLD_SECONDS MODE

It waits until GO_FILE exists (so that several of them ask at the same moment), asks for a slot of `OPERATION`
announcing `PEAK_MB`, writes one JSON line to RESULT_FILE — {"taken": true, "slot": n} or {"taken": false,
"message": …} — and then: MODE "hold" waits HOLD_SECONDS and ends (the slot is released); MODE "orphan" ends at
once without releasing (the slot stays with the pid of a process that is gone); MODE "work" holds MEGABYTES of
memory while it waits (the fourth optional number of MODE, as "work:120"), so that its working set can be read.
"""
import json
import os
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from tools.lmx_dev import slots  # noqa: E402

settings_path, operation, peak, go_file, result_file, seconds, mode = sys.argv[1:8]
settings = json.loads(Path(settings_path).read_text(encoding="utf-8"))
settings["directory"] = Path(settings["directory"])
while not Path(go_file).exists():
    time.sleep(0.01)
try:
    # LMX_SLOT_FIXTURE_FREE_MB stands the test's own figure for the free memory in place of the machine's.
    fixed = os.environ.get("LMX_SLOT_FIXTURE_FREE_MB")
    slot = slots.admit(settings, operation, int(peak), memory=(lambda: int(fixed)) if fixed else slots.available_memory_mb)
except slots.Busy as error:
    Path(result_file).write_text(json.dumps({"taken": False, "message": str(error)}), encoding="utf-8")
    sys.exit(0)
Path(result_file).write_text(json.dumps({"taken": True, "slot": slot.number, "pid": os.getpid()}), encoding="utf-8")
data = None
if mode.startswith("work"):
    megabytes = int(mode.split(":", 1)[1]) if ":" in mode else 120
    data = bytearray(megabytes * 1024 * 1024)
    for index in range(0, len(data), 4096):
        data[index] = 1
if mode == "orphan":
    os._exit(0)  # the slot directory stays: its holder is gone
time.sleep(float(seconds))
slot.release()
sys.exit(0)
