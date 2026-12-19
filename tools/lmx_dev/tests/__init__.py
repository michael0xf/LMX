"""Service tests use Python fixtures, never the LMX build pipeline.

The slots of the machine are the one thing a fixture does not keep to itself: a run takes a real slot
(tools/lmx_dev/slots.py), and the slots directory is one for the user. Every test process therefore gets a slots
directory of its own unless the environment names one already; the tests of the slots pass theirs explicitly.
"""
import atexit
import os
import shutil
import tempfile

if not os.environ.get("LMX_DEV_SLOTS_DIR"):
    _slots = tempfile.mkdtemp(prefix="lmx-dev-slots-test-")
    os.environ["LMX_DEV_SLOTS_DIR"] = _slots
    atexit.register(shutil.rmtree, _slots, ignore_errors=True)
