"""test_handoff_order.py : CORE §7 child-end-control-cells, checked on the kernel sources.

handoff_ready has one writer: Thread's relinquish (thread.lm2), with release order. Its callers are the three drivers of a child
and the drops that run no turn: the manager's step that ends an inline child (manager.lm2), the lane that ran the child's last
turn (running_lane.lm2, payload begin), the lane start that drops a queued turn and the within that drops it (running_lane.lm2,
thread.lm2). Before each relinquish the parent's entry of the child is retired (drops and the manager step); nothing after a
relinquish, up to the next return, names the child. Settle's ready and Message's attachable read it with acquire order.

Sequential code cannot observe the order at run time, so this check reads the written order and the primitives in the source."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
KERNEL = ROOT / "lmx-dev" / "kernel-3" / "kernel"
STORE = re.compile(r"Memory\\flag_value\\(store|release)\(\w*fields\\handoff_ready\b")
LOAD = re.compile(r"Memory\\flag\\(load|acquire)\(\w*fields\\handoff_ready\)")
RELINQUISH = re.compile(r"\brelinquish\(")
RETIRE = re.compile(r"\bretire\(\w+\)")
RUNNING_STORE = re.compile(r"Memory\\flag_value\\(store|release)\(fields\\running 0\)")
CHILD_NAMES = {"child", "owner", "current", "item"}


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def owner(lines, index):
    """the method (eight spaces) whose body holds line index"""
    for i in range(index, -1, -1):
        line = lines[i]
        if indent_of(line) == 8 and line.strip().endswith(":") and not line.lstrip().startswith("#"):
            return line.strip()[:-1]
    return None


def sites(pattern, folder=KERNEL):
    found = []
    for path in sorted(folder.glob("*.lm2")):
        lines = path.read_text(encoding="utf-8").split("\n")
        for i, line in enumerate(lines):
            if pattern.search(line) and not line.lstrip().startswith("#"):
                found.append((path.name, owner(lines, i), i))
    return found


def body_of(name, method):
    """the lines of a method: the eight-space method of a group, or else the block under the method's own line at any depth"""
    lines = (KERNEL / name).read_text(encoding="utf-8").split("\n")
    body = [i for i in range(len(lines)) if owner(lines, i) == method]
    if body:
        return lines, body
    starts = [i for i, l in enumerate(lines) if l.strip() == method + ":"]
    assert len(starts) == 1, (name, method, starts)
    s = starts[0]
    depth = indent_of(lines[s])
    body = []
    for j in range(s + 1, len(lines)):
        line = lines[j]
        if not line.strip():
            continue
        if indent_of(line) <= depth and not line.lstrip().startswith("#"):
            break
        body.append(j)
    return lines, body


class HandoffOrder(unittest.TestCase):
    def test_single_writer_of_handoff_ready(self):
        stores = sites(STORE)
        self.assertEqual([(name, method) for name, method, _ in stores], [("thread.lm2", "relinquish")], stores)

    def test_reads_are_acquire(self):
        loads = [(name, owner_name) for name, owner_name, _ in sites(LOAD)]
        self.assertEqual(sorted(loads), [("child.lm2", "attachable"), ("settle.lm2", "ready")], loads)
        for path in sorted(KERNEL.glob("*.lm2")):
            for line in path.read_text(encoding="utf-8").split("\n"):
                if LOAD.search(line):
                    self.assertIn("acquire", line, (path.name, line))

    def test_relinquish_callers_are_the_drivers_and_the_drops(self):
        calls = sorted((name, owner_name) for name, owner_name, _ in sites(RELINQUISH))
        self.assertEqual(calls, [
            ("executor.lm2", "item_deadline"),
            ("manager.lm2", "step"),
            ("running_lane.lm2", "begin"),
            ("running_lane.lm2", "start"),
            ("thread.lm2", "give_back"),
            ("thread.lm2", "within"),
        ], calls)

    def test_retired_entry_comes_before_each_relinquish_in_a_drop_or_a_step(self):
        for name, method in [("manager.lm2", "step"), ("running_lane.lm2", "start"), ("thread.lm2", "within"),
                             ("thread.lm2", "give_back"), ("executor.lm2", "item_deadline")]:
            lines, body = body_of(name, method)
            calls = [(i, m.start()) for i in body for m in RELINQUISH.finditer(lines[i])]
            retires = [(i, m.start()) for i in body for m in RETIRE.finditer(lines[i])]
            self.assertEqual(len(calls), 1, (name, method, calls))
            self.assertTrue(retires, (name, method))
            # a retire and a relinquish may share a line: the order is the order of the columns, left to right
            self.assertLess(retires[0], calls[0], (name, method, retires, calls))

    def test_lane_end_gives_the_child_back_only_when_it_ended(self):
        lines, body = body_of("running_lane.lm2", "begin")
        calls = [i for i in body if RELINQUISH.search(lines[i])]
        self.assertEqual(len(calls), 1, calls)
        test = [i for i in body if "running(owner) = 0" in lines[i]]
        self.assertTrue(test and test[-1] < calls[0], (test, calls))
        self.assertFalse([i for i in body if RETIRE.search(lines[i])], "the lane does not write the parent's entry")

    def test_nothing_names_the_child_after_a_relinquish_up_to_the_next_return(self):
        for name in ["manager.lm2", "running_lane.lm2", "thread.lm2", "executor.lm2"]:
            lines = (KERNEL / name).read_text(encoding="utf-8").split("\n")
            for i, line in enumerate(lines):
                if not RELINQUISH.search(line) or line.lstrip().startswith("#"):
                    continue
                for j in range(i + 1, len(lines)):
                    later = lines[j]
                    if later.lstrip().startswith("#") or not later.strip():
                        continue
                    if later.strip().startswith("return"):
                        break
                    words = set(re.findall(r"\w+", later.split("#")[0]))
                    self.assertFalse(words & CHILD_NAMES, (name, j + 1, later))

    def test_leave_and_finish_write_running_and_nothing_handoff(self):
        for name, method in [("thread.lm2", "leave"), ("turn.lm2", "finish")]:
            lines, body = body_of(name, method)
            flags = [("running" if RUNNING_STORE.search(lines[i]) else "other")
                     for i in body if STORE.search(lines[i]) or RUNNING_STORE.search(lines[i])]
            self.assertNotIn("other", flags, (name, method, flags))

    def test_entry_is_written_only_in_parent_steps(self):
        retire_callers = sorted({(name, owner_name) for name, owner_name, _ in sites(RETIRE)})
        self.assertEqual(retire_callers, [("executor.lm2", "item_deadline"), ("manager.lm2", "step"),
                                          ("running_lane.lm2", "start"), ("thread.lm2", "give_back"),
                                          ("thread.lm2", "within")], retire_callers)
        lane_stepped = sorted({(name, owner_name) for name, owner_name, _ in
                               sites(re.compile(r"\bmember\(\w+ Service\\member\\(lane|stepped)\)"))})
        self.assertEqual(lane_stepped, [("running_lane.lm2", "start")], lane_stepped)
        facts = sorted({(name, owner_name) for name, owner_name, _ in
                        sites(re.compile(r"\(entry\\(ended|body|success|overdue)\)@ :="))})
        self.assertEqual(facts, [("thread.lm2", "retire")], facts)

    def test_executor_settles_r0_by_the_settle_path_after_the_give_back(self):
        lines, body = body_of("executor.lm2", "item_deadline")
        give = [i for i in body if RELINQUISH.search(lines[i])]
        ready = [i for i in body if "Settle\\item\\ready(thread)" in lines[i]]
        one = [i for i in body if "parent_parent_arena_child_now\\one(" in lines[i]]
        self.assertEqual(len(give), 1, give)
        self.assertEqual(len(ready), 1, ready)
        self.assertEqual(len(one), 1, one)
        self.assertLess(give[0], ready[0])
        self.assertLess(ready[0], one[0])

    def test_executor_reads_r0_through_its_entry_before_its_cells(self):
        lines, body = body_of("executor.lm2", "root_end")
        self.assertTrue(body, "root_end")
        for method in ["done", "running", "success", "body"]:
            mlines, mbody = body_of("executor.lm2", method)
            entry = [i for i in mbody if "entry()" in mlines[i]]
            cells = [i for i in mbody if "Thread\\item_to_ref_ThreadFields" in mlines[i] or "Thread\\item_to_int\\running" in mlines[i]]
            self.assertTrue(entry, method)
            if cells:
                self.assertLess(entry[0], cells[0], method)


class JoinSlice(unittest.TestCase):
    """the join waits on nothing: a join that is not done is deferred and retried by a later step; the platform detaches its threads
    at their start and has no carrier join; the translated C of the join path has no pthread_join, WaitForSingleObject or Sleep"""

    def test_platform_detaches_and_has_no_carrier_join(self):
        text = (KERNEL / "platform.lm2").read_text(encoding="utf-8")
        self.assertNotIn("pthread_join", text)
        self.assertNotIn("WaitForSingleObject", text)
        self.assertNotIn("carrier:\n", text)
        self.assertIn("c.CloseHandle(slot@)", text)
        self.assertIn("c.pthread_detach(handle@)", text)
        self.assertLess(text.index("c.CreateThread("), text.index("c.CloseHandle(slot@)"))
        self.assertLess(text.index("c.pthread_create("), text.index("c.pthread_detach(handle@)"))

    def test_join_paths_neither_sleep_nor_join_a_thread(self):
        for name, method in [("running_work.lm2", "join"), ("running_lane.lm2", "join"), ("settle.lm2", "one"),
                             ("orphan.lm2", "reclaim")]:
            lines, body = body_of(name, method)
            self.assertTrue(body, (name, method))
            for i in body:
                line = lines[i]
                if line.lstrip().startswith("#"):
                    continue
                self.assertNotIn("Platform\\ms\\milliseconds", line, (name, method, line))
                self.assertNotIn("carrier\\join", line, (name, method, line))

    def test_a_deferred_join_is_propagated_by_each_caller(self):
        for name, method in [("running_work.lm2", "join"), ("running_lane.lm2", "join"), ("settle.lm2", "one"),
                             ("orphan.lm2", "reclaim")]:
            lines, body = body_of(name, method)
            text = "\n".join(lines[i] for i in body)
            self.assertIn("deferred", text, (name, method))

    def test_translated_c_of_the_join_path_has_no_wait_primitive(self):
        import os
        folder = os.environ.get("LMX_JOIN_C_DIR")
        if not folder:
            self.skipTest("LMX_JOIN_C_DIR not set: the check reads the translated C of a gate run")
        for path in pathlib.Path(folder).glob("*.c"):
            text = path.read_text(encoding="utf-8", errors="replace")
            self.assertNotIn("pthread_join", text, path.name)
            self.assertNotIn("WaitForSingleObject", text, path.name)


if __name__ == "__main__":
    unittest.main()
