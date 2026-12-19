"""The slots of the machine: several runs at once, each admitted by memory (tools/lmx_dev/slots.py)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from tools.lmx_dev import slots
from tools.lmx_dev.lock_owner import OWNER
from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import Unavailable
from tools.lmx_dev.slots import Busy

FIXTURE = Path(__file__).with_name("slot_fixture.py")
PEAKS = {"default": 1000, "check:translate": 600, "acceptance": 800}
NEED = PEAKS["check:translate"] + 512


def spawn_and_wait() -> int:
    """Pid of a process that has finished and was waited for: a dead holder."""
    child = subprocess.Popen([sys.executable, "-I", "-B", "-c", "pass"])
    child.wait()
    return child.pid


def holder_memory(megabytes: int, seconds: float):
    """A process that holds `megabytes` for `seconds`: its working set can be read from here."""
    text = ("import time\n"
            f"data = bytearray({megabytes} * 1024 * 1024)\n"
            "for index in range(0, len(data), 4096):\n"
            "    data[index] = 1\n"
            f"time.sleep({seconds})\n")
    return subprocess.Popen([sys.executable, "-I", "-B", "-c", text])


class SlotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.directory = self.folder / "slots"
        self.settings = {"directory": self.directory, "limit": 4, "reserveMb": 512, "peaksMb": dict(PEAKS)}
        self.free = 8000

    def memory(self) -> int:
        return self.free

    def admit(self, operation="check:translate", **options):
        return slots.admit(self.settings, operation, memory=self.memory, **options)

    def start(self, name: str, operation: str, peak: int, go: Path, mode: str = "hold", seconds: float = 3.0,
              limit: int = 4, env: dict | None = None) -> tuple[subprocess.Popen, Path]:
        """One fixture process that asks for a slot when `go` appears; (the process, its result file)."""
        settings = dict(self.settings, limit=limit, directory=str(self.directory))
        settings_file, result = self.folder / f"{name}.settings.json", self.folder / f"{name}.result.json"
        settings_file.write_text(json.dumps(settings), encoding="utf-8")
        process = subprocess.Popen(
            [sys.executable, "-I", "-B", str(FIXTURE), str(settings_file), operation, str(peak), str(go), str(result),
             str(seconds), mode], cwd=str(Path(__file__).resolve().parents[3]), env=dict(os.environ, **(env or {})))
        return process, result

    def answers(self, started: dict) -> dict:
        """The answers of the fixtures by name, after each of them ended."""
        for process, _result in started.values():
            process.wait(30)
        return {name: json.loads(result.read_text(encoding="utf-8")) for name, (_process, result) in started.items()}

    def asked(self, started: tuple[subprocess.Popen, Path]) -> dict:
        """The answer of one fixture once it has asked for its slot (it may still be holding the slot)."""
        process, result = started
        deadline = time.monotonic() + 30
        while not result.exists():
            if process.poll() is not None or time.monotonic() > deadline:
                self.fail(f"the fixture ended ({process.poll()}) or asked nothing in 30 s; slots: "
                          f"{slots.status(self.settings, memory=self.memory)}")
            time.sleep(0.02)
        return json.loads(result.read_text(encoding="utf-8"))

    def test_the_peaks_come_from_the_configuration_and_the_slot_records_them(self):
        first = self.admit(detail="FlatDriver\\run")
        second = self.admit("acceptance", peak_mb=1200)
        self.assertEqual((first.number, second.number), (1, 2))
        self.assertEqual(sorted(path.name for path in self.directory.iterdir()), ["1.d", "2.d"])
        record = json.loads((second.path / OWNER).read_text(encoding="utf-8"))
        self.assertEqual((record["pid"], record["operation"], record["peakMiB"], record["worker"]),
                         (os.getpid(), "acceptance", 1200, None))
        self.assertEqual(json.loads((first.path / OWNER).read_text(encoding="utf-8"))["detail"], "FlatDriver\\run")
        self.assertEqual(self.admit("an.operation.not.named").number, 3)  # the default peak
        for path in list(self.directory.iterdir()):
            slots.Slot(path, 0, json.loads((path / OWNER).read_text(encoding="utf-8"))).release()
        self.assertEqual(list(self.directory.iterdir()), [])
        with self.assertRaises(ValueError):
            self.admit(peak_mb=0)

    def test_two_and_four_holders_and_the_fifth_is_refused_by_the_slots(self):
        go = self.folder / "go"
        plenty = {"LMX_SLOT_FIXTURE_FREE_MB": "16000"}  # the slots decide, not the memory of the machine running the test
        two = {name: self.start(name, "check:translate", 600, go, env=plenty) for name in ("a", "b")}
        go.write_text("go")
        answers = self.answers(two)
        self.assertEqual(sorted(answers[name]["slot"] for name in answers), [1, 2], answers)
        # the two have released: four more take all the slots, and a fifth is refused by the number alone
        four = {name: self.start(name, "check:translate", 600, go, env=plenty) for name in ("c", "d", "e", "f")}
        # every answer of the four is read before the fifth starts: it meets four slots taken
        for name, started in four.items():
            self.assertTrue(self.asked(started)["taken"], name)
        fifth = self.start("g", "check:translate", 600, go, env=plenty)
        answers = self.answers(dict(four, g=fifth))
        self.assertEqual(sorted(answers[name].get("slot") for name in four), [1, 2, 3, 4], answers)
        self.assertFalse(answers["g"]["taken"])
        self.assertIn("All 4 slots are taken", answers["g"]["message"])

    def test_a_run_is_refused_by_memory_with_the_numbers(self):
        self.free = NEED
        self.admit().release()
        self.free = NEED - 1
        with self.assertRaises(Busy) as caught:
            self.admit()
        self.assertIn("Not enough free memory", str(caught.exception))
        numbers = caught.exception.numbers
        self.assertEqual((numbers["freeMiB"], numbers["notYetTakenMiB"], numbers["needsMiB"], numbers["peakMiB"],
                          numbers["reserveMb"]), (NEED - 1, 0, NEED, 600, 512))
        self.assertEqual(caught.exception.holders, [])
        self.free = 1500
        with self.assertRaises(Busy):
            self.admit(peak_mb=1000)  # needs 1512
        self.assertEqual(self.admit(peak_mb=988).number, 1)  # needs exactly 1500
        # free memory that cannot be read admits by the slots alone
        def unreadable():
            raise OSError("GlobalMemoryStatusEx failed")
        slots.admit(self.settings, "check:translate", memory=unreadable).release()

    def test_what_running_slots_announced_and_not_yet_taken_is_counted(self):
        holder = self.admit()  # this process stands for a holder whose worker runs
        worker = holder_memory(120, 30)
        self.addCleanup(worker.kill)
        time.sleep(1.5)
        holder.update(worker=worker.pid)
        taken = slots.status(self.settings)["holders"][0]["takenMiB"]
        self.assertGreater(taken, 100)   # the 120 MiB it holds
        self.assertLess(taken, 200)      # and not much more
        self.free = NEED + 400
        with self.assertRaises(Busy) as caught:
            self.admit()
        self.assertTrue(caught.exception.numbers["notYetTakenMiB"] < 500, caught.exception.numbers)
        self.free = NEED + 800
        self.admit().release()
        worker.kill()
        worker.wait(10)
        # a worker that is gone leaves the whole announced peak to count
        self.free = NEED + 500
        with self.assertRaises(Busy):
            self.admit()
        self.free = NEED + 600
        self.admit().release()
        # a worker that cannot be read counts like one that is gone
        holder.update(worker=99999999)
        self.free = NEED + 599
        with self.assertRaises(Busy):
            self.admit()
        holder.release()

    def test_a_dead_holder_of_one_slot_is_reclaimed_and_the_live_one_is_kept(self):
        go = self.folder / "go"
        plenty = {"LMX_SLOT_FIXTURE_FREE_MB": "16000"}
        live = self.start("live", "check:static", 600, go, seconds=8, env=plenty)
        go.write_text("go")
        live_number = self.asked(live)["slot"]
        # a second fixture takes the next slot and dies there without releasing it
        dead = self.start("dead", "check:translate", 600, go, mode="orphan", env=plenty)
        dead_number = self.asked(dead)["slot"]
        dead[0].wait(30)
        self.assertEqual(dead[0].returncode, 0)
        self.assertNotEqual(dead_number, live_number)
        time.sleep(0.5)
        self.assertTrue((self.directory / f"{dead_number}.d" / OWNER).is_file())
        status = slots.status(self.settings, memory=self.memory)
        self.assertEqual(sorted(holder["state"] for holder in status["holders"]), ["dead", "running"], status)
        # the next admission reclaims the slot of the dead holder and keeps the live one
        taken = self.admit(detail="after the dead")
        self.assertEqual(taken.number, dead_number, slots.status(self.settings, memory=self.memory))
        holders = {holder["slot"]: holder for holder in slots.status(self.settings, memory=self.memory)["holders"]}
        self.assertEqual(sorted(holders), sorted([live_number, dead_number]))
        self.assertEqual((holders[live_number]["state"], holders[live_number]["operation"]), ("running", "check:static"))
        self.assertNotEqual(holders[live_number]["pid"], os.getpid())
        self.assertEqual((holders[dead_number]["pid"], holders[dead_number]["detail"]), (os.getpid(), "after the dead"))
        self.assertTrue((self.directory / f"{live_number}.d" / OWNER).is_file())
        taken.release()
        live[0].wait(30)

    def test_the_admission_mutex_is_reclaimed_from_a_dead_holder_and_waited_for_from_a_live_one(self):
        mutex = self.directory / slots.MUTEX_NAME
        self.directory.mkdir(parents=True)
        mutex.mkdir()
        (mutex / OWNER).write_text(json.dumps({"pid": spawn_and_wait(), "created": time.time()}), encoding="utf-8")
        self.admit().release()
        self.assertFalse(mutex.exists())
        # the pid is alive but the mutex is older than its process: the pid was reused
        self.directory.mkdir(parents=True, exist_ok=True)
        mutex.mkdir()
        (mutex / OWNER).write_text(json.dumps({"pid": os.getpid(), "created": time.time() - 3 * 86400}),
                                   encoding="utf-8")
        self.admit().release()
        # a young owner-less mutex is a writer that may still be alive: refused after the wait
        mutex.mkdir()
        with patch.object(slots, "MUTEX_WAIT_SECONDS", 0.3), self.assertRaises(Busy) as caught:
            self.admit()
        self.assertIn("admission of the slots is taken", str(caught.exception))
        self.assertTrue(mutex.is_dir())
        mutex.rmdir()
        # a live holder of the mutex in another process is waited for, then the admission passes
        holder = subprocess.Popen([sys.executable, "-I", "-B", "-c",
                                   "import sys, time\nsys.path.insert(0, sys.argv[1])\n"
                                   "from tools.lmx_dev import slots\n"
                                   "with slots._mutex(slots.Path(sys.argv[2])):\n    print('held', flush=True)\n"
                                   "    time.sleep(1.2)\n",
                                   str(Path(__file__).resolve().parents[3]), str(self.directory)],
                                  stdout=subprocess.PIPE, text=True)
        self.addCleanup(holder.kill)
        self.assertEqual(holder.stdout.readline().strip(), "held")
        holder.stdout.close()
        started = time.monotonic()
        slot = self.admit()
        self.assertGreaterEqual(time.monotonic() - started, 0.8)
        slot.release()
        holder.wait(30)

    def test_six_processes_racing_for_the_last_slot_admit_exactly_one(self):
        go = self.folder / "go"
        plenty = {"LMX_SLOT_FIXTURE_FREE_MB": "16000"}
        three = {name: self.start(name, "check:translate", 600, go, seconds=8, env=plenty) for name in ("a", "b", "c")}
        go.write_text("go")
        for started in three.values():
            self.assertTrue(self.asked(started)["taken"])
        self.assertEqual(slots.status(self.settings, memory=self.memory)["freeSlots"], 1)
        racing = {name: self.start(name, "check:translate", 600, go, seconds=4, env=plenty) for name in "uvwxyz"}
        answers = self.answers(racing)
        passed = [name for name, answer in answers.items() if answer["taken"]]
        self.assertEqual(len(passed), 1, answers)
        self.assertEqual(answers[passed[0]]["slot"], 4)
        for name, answer in answers.items():
            if not answer["taken"]:
                self.assertIn("All 4 slots are taken", answer["message"])
        for process, _result in three.values():
            process.wait(30)

    def test_racing_runs_are_admitted_as_far_as_memory_allows(self):
        go = self.folder / "go"
        racing = {name: self.start(name, "check:translate", 600, go, seconds=4, env={"LMX_SLOT_FIXTURE_FREE_MB": "2000"})
                  for name in "abcdef"}
        go.write_text("go")
        answers = self.answers(racing)
        passed = sorted(answer["slot"] for answer in answers.values() if answer["taken"])
        self.assertEqual(passed, [1, 2], answers)  # 2000 free: the first needs 1112, the second 2000 - 600; no third
        for answer in answers.values():
            if not answer["taken"]:
                self.assertIn("Not enough free memory", answer["message"])

    def test_the_slot_this_process_holds_takes_nothing_and_is_not_released(self):
        with self.assertRaises(Busy) as caught:
            slots.held(self.settings)
        self.assertIn("No slot is held by this process", str(caught.exception))
        slot = self.admit()
        again = slots.held(self.settings)
        self.assertEqual(again.number, slot.number)
        again.release()
        self.assertTrue(slot.path.is_dir())
        with slots.take(self.settings, "check:translate", held_run=True) as handed:
            self.assertEqual(handed.number, slot.number)
        self.assertTrue(slot.path.is_dir())
        slot.release()
        self.assertFalse(slot.path.exists())
        with self.assertRaises(Busy):
            slots.held(self.settings)

    def test_a_slot_is_released_when_the_run_fails_and_a_lost_slot_is_not_written_again(self):
        with self.assertRaises(RuntimeError):
            with slots.take(self.settings, "check:translate"):
                raise RuntimeError("the run failed")
        self.assertEqual(list(self.directory.iterdir()), [])
        slot = self.admit()
        slot.release()
        slot.update(worker=os.getpid())
        self.assertFalse(slot.path.exists())

    def test_an_upper_slot_counts_after_the_limit_is_lowered(self):
        upper = self.directory / "6.d"
        upper.mkdir(parents=True)
        (upper / OWNER).write_text(json.dumps({"pid": os.getpid(), "created": time.time(), "operation": "check:static",
                                                "peakMiB": 900}), encoding="utf-8")
        self.assertEqual(self.admit().number, 1)
        self.free = NEED + 1499
        with self.assertRaises(Busy) as caught:
            self.admit()
        self.assertEqual(caught.exception.numbers["notYetTakenMiB"], 1500)  # the upper slot's 900 beside the 600 of slot 1
        self.assertEqual([holder["slot"] for holder in caught.exception.holders], [1, 6])
        for path in (self.directory / "1.d", upper):
            slots.Slot(path, 0, json.loads((path / OWNER).read_text(encoding="utf-8"))).release()

    def test_status_is_read_only_and_names_a_dead_holder(self):
        go = self.folder / "go"
        dead, dead_result = self.start("dead", "check:translate", 600, go, mode="orphan",
                                       env={"LMX_SLOT_FIXTURE_FREE_MB": "16000"})
        go.write_text("go")
        dead.wait(30)
        number = json.loads(dead_result.read_text(encoding="utf-8"))["slot"]
        self.assertEqual(self.directory.joinpath(f"{number}.d", OWNER).is_file(), True)
        status = slots.status(self.settings, memory=self.memory)
        self.assertEqual((status["limit"], status["reserveMb"], status["freeMiB"], status["freeSlots"]), (4, 512, 8000, 3))
        self.assertEqual((status["holders"][0]["slot"], status["holders"][0]["state"]), (number, "dead"))
        self.assertEqual(status["peaksMb"]["check:translate"], 600)
        self.assertTrue(self.directory.joinpath(f"{number}.d").is_dir())  # named, not reclaimed
        self.assertEqual(self.admit().number, number)

    def test_settings_come_from_the_configuration_then_the_environment_then_the_user(self):
        with patch.dict(os.environ, {slots.ENVIRONMENT: str(self.folder / "by-environment")}):
            self.assertEqual(slots.settings({})["directory"], self.folder / "by-environment")
            chosen = slots.settings({"slots": {"directory": str(self.folder / "chosen"), "limit": 2, "reserveMb": 256,
                                               "peaksMb": {"catalogue_build": 300}}})
            self.assertEqual((chosen["directory"], chosen["limit"], chosen["reserveMb"]), (self.folder / "chosen", 2, 256))
            self.assertEqual((chosen["peaksMb"]["catalogue_build"], chosen["peaksMb"]["check:translate"],
                              chosen["peaksMb"]["default"]), (300, slots.DEFAULT_PEAKS_MB["check:translate"], 1024))
            environment = patch.dict(os.environ, {slots.ENVIRONMENT: ""})
            with environment:
                self.assertEqual(slots.settings({})["directory"], slots.default_directory())
        for bad in ({"limit": 0}, {"limit": "4"}, {"reserveMb": -1}, {"peaksMb": {"x": 0}}, {"peaksMb": [1]},
                    {"directory": 5}):
            with self.subTest(bad=bad), self.assertRaises((ValueError, TypeError)):
                slots.settings({"slots": bad})
        with self.assertRaises(ValueError):
            slots.settings({"slots": []})

    def test_the_observer_tells_the_slot_its_worker_and_keeps_the_greatest_working_set(self):
        slot = self.admit()
        observer = slot.observer()
        observer.started(os.getpid())
        self.assertEqual(json.loads((slot.path / OWNER).read_text(encoding="utf-8"))["worker"], os.getpid())
        observer.next_sample = 0.0
        observer.poll()
        self.assertGreater(observer.peak_mb, 0)
        observer.finished()
        record = json.loads((slot.path / OWNER).read_text(encoding="utf-8"))
        self.assertEqual((record["worker"], record["peakSeenMiB"]), (None, observer.peak_mb))
        slot.release()
        # with a real worker through process.execute: the pid while it runs, none after it, the peak kept
        slot = self.admit()
        observer = slot.observer()
        text = "import time\ndata = bytearray(150 * 1024 * 1024)\n" \
               "for index in range(0, len(data), 4096):\n    data[index] = 1\ntime.sleep(1.8)\n"
        log = self.folder / "worker.log"
        from threading import Event
        state, _code = execute([sys.executable, "-I", "-B", "-c", text], self.folder, dict(os.environ), log, 60, Event(), 0,
                               observer)
        self.assertEqual(state, "completed")
        self.assertGreaterEqual(observer.peak_mb, 100)
        self.assertIsNone(slot.record["worker"])
        self.assertEqual(json.loads((slot.path / OWNER).read_text(encoding="utf-8"))["peakSeenMiB"], observer.peak_mb)
        slot.release()


class RunSlotTests(unittest.TestCase):
    """What the routes ask of the slots (new_sources.run_slot) and what the acceptance driver announces."""

    def test_run_slot_refuses_with_unavailable_and_announces_the_peak_of_the_operation(self):
        from tools.lmx_dev.new_sources import run_slot
        with tempfile.TemporaryDirectory() as tmp:
            settings = {"slots": {"directory": tmp, "limit": 2, "reserveMb": 512, "peaksMb": {"check:translate": 1}}}
            slot = run_slot(settings, "check:translate", False, "FlatDriver\\run")
            self.assertEqual((slot.number, slot.record["peakMiB"], slot.record["detail"]), (1, 1, "FlatDriver\\run"))
            batch = run_slot(settings, "check:translate", False, "batch", jobs=3)
            self.assertEqual(batch.record["peakMiB"], 3)
            self.assertEqual(run_slot(settings, "check:translate", True).number, slot.number)
            with self.assertRaises(Unavailable) as caught:
                run_slot(settings, "check:translate", False)
            self.assertIn("All 2 slots are taken", str(caught.exception))

    def test_the_expected_peak_comes_from_the_receipts_of_the_same_work(self):
        """A run announces the greatest peak its own receipts measured for its work (new_sources.work_key), not a figure
        for its operation alone: one closure of the kernel took 1384 MiB and a small one 16."""
        from tools.lmx_dev.new_sources import expected_peak_mb, measured_peak, work_key
        from tools.lmx_dev.runner import write_json
        with tempfile.TemporaryDirectory() as tmp:
            runs = Path(tmp) / "runs"
            root = Path("C:/r")
            key = work_key(root, [root / "a.lm2", root / "b.lm2"], "Check\\run", "")
            with_catalogue = work_key(root, [root / "a.lm2", root / "b.lm2"], "Check\\run", "catalogue")
            self.assertEqual(work_key(root, ["a.lm2", "b.lm2"], "Check\\run"), key)  # the same work, named from the root
            self.assertNotEqual(key, with_catalogue)
            self.assertNotEqual(key, work_key(root, [root / "a.lm2"], "Check\\run", ""))

            def receipt(name, **fields):
                (runs / name).mkdir(parents=True)
                write_json(runs / name / "receipt.json", fields)
            receipt("20200101-000001-000000000001", workKey=key, execution="completed",
                    timings={"peakRssBytes": 500 * 1024 * 1024 + 1})
            receipt("20200101-000002-000000000002", workKey=key, execution="completed", peakRssMiB=480)
            receipt("20200101-000003-000000000003", workKey=key, execution="crash", peakRssMiB=9000)  # no verdict: not read
            receipt("20200101-000004-000000000004", workKey=with_catalogue, execution="completed", peakRssMiB=1408)
            receipt("20200101-000005-000000000005", workKey=None, execution="completed", peakRssMiB=7000)  # an older receipt
            self.assertEqual(measured_peak({"timings": {"peakRssBytes": 500 * 1024 * 1024 + 1}}), 501)
            self.assertEqual(measured_peak({"peakRssMiB": 480}), 480)
            self.assertIsNone(measured_peak({"peakRssMiB": 0}))
            self.assertEqual(expected_peak_mb([runs], key, 600), 512)  # the greater of the two, rounded up to 16 MiB
            self.assertEqual(expected_peak_mb([runs], with_catalogue, 600), 1408)
            self.assertEqual(expected_peak_mb([runs], "a work without a receipt", 600), 600)
            self.assertEqual(expected_peak_mb([runs / "no such folder"], key, 64), 64)

    def test_the_acceptance_driver_announces_the_greater_of_its_translations_and_its_natives(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lmx-dev" / "bootstrap"))
        try:
            import check_kernel_draft as driver
        finally:
            sys.path.pop(0)
        config = {"slots": {"peaksMb": {"check:translate": 600}}}
        self.assertEqual(driver.acceptance_peak_mb(SimpleNamespace(jobs=1, translate_jobs=1), config), 600)
        self.assertEqual(driver.acceptance_peak_mb(SimpleNamespace(jobs=4, translate_jobs=1), config), 1600)
        self.assertEqual(driver.acceptance_peak_mb(SimpleNamespace(jobs=1, run_jobs=2, translate_jobs=3), config), 1800)
        self.assertEqual(driver.acceptance_peak_mb(SimpleNamespace(jobs=1, translate_jobs=1, peak_mb=2500), config), 2500)


if __name__ == "__main__":
    unittest.main()
