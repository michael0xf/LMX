"""The door of tools/lmx_dev/door.py: the protocol against a stand-in program (fake_door.py), and one real program with the door
(counter.lm2 in lmx-dev/libraries/door/examples, product given by LMX_DOOR_COUNTER; skipped where there is no product)."""
from __future__ import annotations

import os
import shutil
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

try:
    from tools.lmx_dev.door import Door, DoorError
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from door import Door, DoorError

HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / "AGENTS.md").is_file())
FAKE = HERE / "fake_door.py"
PROGRAM = "lmx.exe" if sys.platform == "win32" else "lmx"


def document(name: str, body: str = "        return: 7") -> str:
    return "%s:\n    return: int\n    run:\n%s\n\nend: %s\n" % (name, body, name)


class StandInTest(unittest.TestCase):
    def setUp(self):
        self.folder = REPO / "build" / "door_test" / uuid.uuid4().hex
        self.folder.mkdir(parents=True)
        self.door = Door(REPO)

    def tearDown(self):
        try:
            self.door.stop(timeout=5)              # only the program this test started
        finally:
            shutil.rmtree(self.folder, ignore_errors=True)   # our own folder only

    def start_fake(self) -> dict:
        return self.door.start(self.folder, command=[sys.executable, "-I", "-B", str(FAKE)])

    def test_answer_matched_by_name_and_the_programs_own_line_apart(self):
        self.start_fake()
        got = self.door.send(document("look"), timeout=5)
        self.assertEqual(got["status"], "answered")
        self.assertEqual(got["answer_name"], "look")
        self.assertEqual(got["answer"][0], "look:")
        self.assertEqual(got["answer"][-1], "end: look")
        self.assertEqual(got["output"], ["the program's own line before look"])
        self.assertFalse(got["refused"])

    def test_text_that_begins_no_block_is_answered_under_document(self):
        self.start_fake()
        got = self.door.send("stray words\n", timeout=5)
        self.assertEqual(got["answer_name"], "document")
        self.assertTrue(got["refused"])

    def test_no_answer_yet_is_not_a_refusal_and_a_late_answer_is_not_taken_for_the_next(self):
        self.start_fake()
        first = self.door.send(document("slow"), timeout=0.3)
        self.assertEqual(first["status"], "no_answer_yet")
        nothing = self.door.send(document("fast"), timeout=0.2)
        self.assertEqual(nothing["status"], "no_answer_yet")          # the late answer has not come: nothing was sent
        self.assertEqual(nothing["pending"], "slow")
        got = self.door.send(document("fast"), timeout=10)
        self.assertEqual(got["status"], "answered")
        self.assertEqual(got["answer_name"], "fast")
        self.assertEqual(got["late"]["name"], "slow")                # the late answer comes back as late, under its own name

    def test_several_answers_under_one_name_first_now_later_on_the_next_call(self):
        self.start_fake()
        first = self.door.send(document("twice"), timeout=5)
        self.assertEqual(first["answer_name"], "twice")
        self.assertEqual(first["held"], [])
        second = self.door.send(document("next"), timeout=5)
        self.assertEqual(second["answer_name"], "next")
        self.assertEqual([block["name"] for block in second["held"]], ["twice"])
        self.assertTrue(any("value :int 2" in line for line in second["held"][0]["lines"]))

    def test_program_arguments_pass_through_and_the_program_prints_them(self):
        self.door.start(self.folder, args=("door.answered()",), command=[sys.executable, "-I", "-B", str(FAKE)])
        got = self.door.send(document("look"), timeout=5)
        self.assertEqual(got["answer_name"], "look")
        self.assertIn("argv: door.answered()", got["output"])

    def test_the_program_ends_and_the_waiting_document_is_answered_refused(self):
        self.start_fake()
        quit_ = self.door.send(document("quit"), timeout=5)
        self.assertEqual(quit_["answer_name"], "quit")
        self.assertTrue(quit_["refused"])
        self.assertIn('    refused "the program has ended"', quit_["answer"])
        ended = self.door.send(document("after"), timeout=5)          # the program has ended: told with its exit code
        self.assertEqual(ended["status"], "ended")
        self.assertEqual(ended["exit_code"], 0)
        self.assertEqual(self.door.status()["status"], "ended")

    def test_a_name_used_again_in_the_run_is_marked_and_not_refused(self):
        self.start_fake()
        first = self.door.send(document("look"), timeout=5)
        self.assertFalse(first["name_reused"])
        again = self.door.send(document("look"), timeout=5)
        self.assertEqual(again["answer_name"], "look")
        self.assertTrue(again["name_reused"])                 # a late answer of the first would match this one by name
        self.assertFalse(again["refused"])

    def test_end_of_the_program_is_told_with_its_exit_code(self):
        self.start_fake()
        stop = self.door.send(document("stop"), timeout=5)
        self.assertEqual(stop["answer_name"], "stop")
        ended = self.door.send(document("after"), timeout=5)
        self.assertEqual(ended["status"], "ended")
        self.assertEqual(ended["exit_code"], 0)

    def test_one_program_at_a_time(self):
        self.start_fake()
        with self.assertRaises(DoorError):
            self.start_fake()

    def test_product_folder_outside_the_repository_is_refused(self):
        outside = Path(tempfile.mkdtemp())
        try:
            with self.assertRaises(DoorError):
                self.door.start(outside, command=[sys.executable, "-c", "pass"])
        finally:
            shutil.rmtree(outside, ignore_errors=True)

    def test_send_needs_a_started_program(self):
        with self.assertRaises(DoorError):
            self.door.send(document("look"))

    def test_stop_kills_its_own_pid(self):
        started = self.start_fake()
        stopped = self.door.stop(timeout=5)
        self.assertEqual(stopped["status"], "stopped")
        self.assertEqual(stopped["pid"], started["pid"])
        self.assertEqual(self.door.status()["status"], "not_running")


class RealProgramTest(unittest.TestCase):
    """counter.lm2 with door.answered(): look answers the count, change sets it, stop ends the program with exit 0."""

    def setUp(self):
        self.folder = Path(os.environ.get("LMX_DOOR_COUNTER") or os.environ.get("LMX_DOOR_COUNTS") or (REPO / "build" / "door_send" / "counts"))
        if not (self.folder / PROGRAM).is_file():
            self.skipTest("no product %s in %s (build counter.lm2, or set LMX_DOOR_COUNTER)" % (PROGRAM, self.folder))
        self.door = Door(REPO)

    def tearDown(self):
        self.door.stop(timeout=5)

    def test_counts_look_change_and_end(self):
        self.door.start(self.folder)
        look = self.door.send("look:\n    return: int\n    run:\n        return: Counter\\n\n\nend: look\n", timeout=10)
        self.assertEqual(look["answer_name"], "look")
        self.assertTrue(any(line.strip().startswith("value") for line in look["answer"]), look["answer"])
        change = self.door.send("change:\n    return: int\n    run:\n        Counter\\n := 5\n"
                                "        return: Counter\\n\n\nend: change\n", timeout=10)
        self.assertEqual(change["answer_name"], "change")
        if os.environ.get("LMX_DOOR_COUNTER"):
            told = self.door.send("readback:\n    run:\n        door.tell(Counter\\n)\nend: readback\n", timeout=10)
            self.assertEqual(told["answer_name"], "readback")
            self.assertIn("    value :int 5", told["answer"])
        stop = self.door.send("stop:\n    return: int\n    run:\n        Counter\\n := -5\n        return: 0\n\nend: stop\n",
                              timeout=10)
        self.assertEqual(stop["answer_name"], "stop")
        ended = self.door.send("after:\n    return: int\n    run:\n        return: 0\n\nend: after\n", timeout=5)
        self.assertEqual(ended["status"], "ended")
        self.assertEqual(ended["exit_code"], 0)


if __name__ == "__main__":
    unittest.main()
