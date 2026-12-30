"""Check per-context actor state in a real SDK, on one and several threads."""

import json
import os
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier, BrokenBarrierError

import lmx


class MessageIsolationTest(unittest.TestCase):
    def call(self, ctx, tag, tool, branch="result", *, limit=None, **arguments):
        source = f'''message:
    id: "{tag}"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "{tool}"
'''
        if limit is not None:
            source = source.replace("    expression:", f"    limit: {limit}\n    expression:")
        if arguments:
            source += "                arguments:\n"
            for key, value in arguments.items():
                source += f"                    {key}: {json.dumps(value)}\n"
        try:
            with ctx.message(source) as reply, reply["message"] as packet:
                self.assertEqual(packet["correlation"], tag, tag)
                with packet["expression"] as expr:
                    if expr.key(0) != branch:
                        self.fail(f"{tag}: {reply.dumps()}")
                    with expr[branch] as result:
                        return json.loads(result["json"])
        except lmx.LMXError as error:
            self.fail(f"{tag}: {error.diagnostic}")

    def post(self, ctx, tag, value, expected, **target):
        answer = self.call(ctx, tag, "post", value=value, **target)
        self.assertEqual(answer, {"result": expected}, tag)

    def test_actor_limit(self):
        with lmx.Context(self.library) as a, lmx.Context(self.library) as b:
            def read(ctx, requested=None):
                return self.call(ctx, "timer", "about", limit=requested)["limit"]
            initial = read(a)
            self.assertGreater(initial, 0)
            larger = initial + 1234
            self.assertEqual(read(a, larger), larger)
            for limit in (None, 0, 1, initial, larger):
                self.assertEqual(read(a, limit), larger)
            self.assertEqual(read(b), initial)
            for extra in ('limit: -1', 'limit: 1.5', 'limit: "4"', 'limit: 18446744073709551615U',
                          'limit: 123456789\n    limit: 123456790', 'other: 123456789'):
                with self.assertRaises(lmx.LMXError, msg=extra):
                    a.message_text('message:\n    id: "test"\n    ' + extra +
                                   '\n    expression:\n        invoke:\n            method: "tools/list"\n')
                self.assertEqual(read(a), larger)

    def test_copied_response(self):
        ctx = lmx.Context(self.library)
        source = 'message:\n    id: "copy"\n    expression:\n        invoke:\n            method: "tools/list"\n'
        for _ in range(8):
            copy = ctx.message_text(source)
        ctx.close()  # Would raise BusyError if any temporary value were still live.
        self.assertIn("correlation", copy)
        self.assertIn("copy", copy)

    def test_siblings(self):
        with lmx.Context(self.library) as ctx:
            left = self.call(ctx, "left", "spawn")["actor"]
            right = self.call(ctx, "right", "spawn")["actor"]
            self.assertEqual((left, right), (0, 1))
            self.post(ctx, "left-add", 7, 7, actor=left)
            matches = self.call(ctx, "lookup", "catalogue", query="post")
            self.assertEqual(matches["count"], 1)
            self.assertEqual(matches["actions"][0]["name"], "post")
            self.assertTrue(matches["actions"][0]["compiled"])
            self.post(ctx, "right-add", 13, 13, actor=right)
            info = self.call(ctx, "info", "about")
            self.assertIn("MIT License", info["about"])
            self.assertRegex(info["sqlite"], r"^3\.\d+\.\d+")
            failure = self.call(ctx, "missing", "post", "failure", actor=2, value=19)
            self.assertEqual(failure["error"], "Unknown child")
            with self.assertRaises(lmx.ParseError):
                ctx.message('message:\n    id: "broken"\n')
            self.post(ctx, "default-read", 0, 7)
            self.post(ctx, "right-again", 4, 17, actor=right)

    def test_interleaved_contexts(self):
        with lmx.Context(self.library) as first, lmx.Context(self.library) as last:
            with lmx.Context(self.library) as middle:
                self.post(first, "first", 5, 5)
                self.post(middle, "middle", 17, 17)
                self.post(last, "last", 41, 41)
                self.post(first, "first-again", 3, 8)
                self.post(middle, "middle-read", 0, 17)
            with lmx.Context(self.library) as fresh:
                self.post(fresh, "fresh", 0, 0)
                self.post(first, "first-read", 0, 8)
                self.post(last, "last-again", 1, 42)

    def test_next_caller_runs_the_same_actor(self):
        with lmx.Context(self.library) as ctx, ThreadPoolExecutor(max_workers=1) as worker:
            self.post(ctx, "from-main", 7, 7)
            worker.submit(self.post, ctx, "from-worker", 11, 18).result()
            self.post(ctx, "back", 0, 18)
            worker.submit(ctx.close).result()

    def test_parallel_contexts(self):
        workers, rounds = 4, 8
        barrier = Barrier(workers, timeout=30)

        def worker(index):
            try:
                with lmx.Context(self.library) as ctx:
                    step = 1 + index * 11
                    for turn in range(1, rounds + 1):
                        barrier.wait()
                        self.post(ctx, f"add-{index}-{turn}", step, turn * step)
                        barrier.wait()
                        self.post(ctx, f"read-{index}-{turn}", 0, turn * step)
                    barrier.wait()
                    if index == 0:
                        ctx.close()
                    barrier.wait()
                    if index:
                        self.post(ctx, f"survivor-{index}", 1, rounds * step + 1)
            except BaseException:
                barrier.abort()
                raise

        with ThreadPoolExecutor(max_workers=workers) as pool:
            tasks = [pool.submit(worker, index) for index in range(workers)]
        # Report the original native or assertion error before broken barriers.
        for task in sorted(tasks, key=lambda t: isinstance(t.exception(), BrokenBarrierError)):
            task.result()


if __name__ == "__main__":
    library = sys.argv[1] if len(sys.argv) == 2 else os.environ.get("LMX_TEST_LIBRARY")
    if not library or len(sys.argv) > 2:
        raise SystemExit("usage: python3 parallel.py LIBLMX (or set LMX_TEST_LIBRARY)")
    MessageIsolationTest.library = Path(library).resolve(strict=True)
    unittest.main(argv=[sys.argv[0]], verbosity=2)
