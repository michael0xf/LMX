"""The LMX fences of Markdown documents by the native kernel-3 checker (doc_examples.py), with the stand-in checker."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from tools.lmx_dev.tests.as_windows import as_windows
from tools.lmx_dev.tests.test_native_syntax import write

from tools.lmx_dev import doc_examples, native_syntax
from tools.lmx_dev.tests.native_recorder import Checker

SHA = "b" * 64
FRESH = {"state": "fresh", "producer": native_syntax.PRODUCER, "binarySha256": SHA, "sourceCommit": "c0ffee",
         "builtAt": "2026-12-19T15:51:55"}
DOCUMENT = '''<a id="valid"></a>
## Valid
```lm2
Document:
    if: 1
        return: 1
    end: if
    return: 0
```
<a id="invalid"></a>
```lm2
P:
    return: item.length.extra
```
```text
P: ) item.length.extra
```
### A heading names the anchor
~~~lmx
    return: 0
~~~
```python
not an LMX fence
```
'''


class DocExamplesTests(unittest.TestCase):
    def setUp(self):
        as_windows(self)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        (self.root / "docs").mkdir()
        (self.root / "docs/examples.md").write_text(DOCUMENT, encoding="utf-8", newline="\n")
        self.checker = Checker(binary_sha=SHA)

    def test_fences_positions_anchors_and_one_call_for_the_page(self):
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=self.checker)
        self.assertEqual((answer["execution"], answer["result"], answer["producer"]),
                         ("completed", "rejected", native_syntax.PRODUCER), answer)
        self.assertEqual((answer["total"], answer["offset"], answer["limit"], answer["truncated"], answer["nextOffset"]), (3, 0, 100, False, None))
        good, bad, third = answer["items"]
        self.assertEqual((good["status"], good["anchor"], good["file"], good["line"], good["language"], good["producer"]),
                        ("accepted", "valid", "docs/examples.md", 4, "lm2", "kernel-3 reader"))
        self.assertEqual((bad["status"], bad["anchor"], bad["line"], bad["diagnostics"]),
                         ("refused", "invalid", 12, [{"line": 13, "column": 13, "message": "unexpected dot"}]))
        self.assertFalse(bad["matchesExpectation"])
        self.assertEqual((third["status"], third["anchor"], third["language"]), ("accepted", "a-heading-names-the-anchor", "lmx"))
        # one call into the VM for the three fences, their files written beside the list, and the folder gone afterwards
        self.assertEqual(len(self.checker.calls), 1)
        call = self.checker.calls[0]
        self.assertEqual([path.rsplit("/", 1)[1] for path, _text in call["files"]], ["f000001.lm2", "f000002.lm2", "f000003.lm2"])
        self.assertEqual(call["files"][1][1], "P:\n    return: item.length.extra\n")
        self.assertEqual(Path(call["listing"]).name, "files.txt")
        self.assertFalse(Path(call["listing"]).parent.exists())
        self.assertEqual(call["argv"][-1], SHA)
        self.assertEqual(answer["nativeSyntax"]["state"], "fresh")
        self.assertIn("native kernel-3 checker", answer["coverage"])

    def test_a_declared_invalid_fence_passes_and_a_changed_block_is_stale(self):
        first = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=self.checker)
        bad = first["items"][1]
        exceptions = {"format": "lmx-doc-example-exceptions-1",
                      "examples": [{"file": "docs/examples.md", "anchor": "invalid", "sha256": bad["sha256"],
                                    "expected": "refused", "messageContains": "unexpected dot"}]}
        (self.root / "tools/lmx_dev").mkdir(parents=True)
        (self.root / "tools/lmx_dev/doc_examples.json").write_text(json.dumps(exceptions), encoding="utf-8")
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=self.checker)
        self.assertEqual(answer["result"], "passed", answer)
        self.assertEqual(answer["items"][1]["expected"], "refused")
        document = self.root / "docs/examples.md"
        document.write_text(document.read_text(encoding="utf-8").replace("item.length.extra", "other.length.extra"), encoding="utf-8")
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=self.checker)
        self.assertEqual(answer["result"], "rejected")
        self.assertEqual((answer["items"][1]["status"], answer["staleExceptions"][0]["anchor"]), ("accepted", "invalid"))
        # an exception of a file that was not asked is no stale exception of this answer
        other = self.root / "docs/other.md"
        other.write_text("# Other\n", encoding="utf-8")
        answer = doc_examples.check(self.root, ["docs/other.md"], state=FRESH, runner=self.checker)
        self.assertEqual((answer["result"], answer["items"], answer["staleExceptions"]), ("passed", [], []), answer)

    def test_pages_and_the_state_of_the_checker(self):
        answer = doc_examples.check(self.root, ["docs/examples.md"], 1, 1, state=FRESH, runner=self.checker)
        self.assertEqual((answer["total"], answer["offset"], answer["limit"], answer["truncated"], answer["nextOffset"]), (3, 1, 1, True, 2))
        self.assertEqual([item["anchor"] for item in answer["items"]], ["invalid"])
        checker = Checker(binary_sha=SHA)
        for state in ({"state": "stale", "producer": native_syntax.NATIVE_UNAVAILABLE, "reason": "a file of the closure changed"},
                      {"state": "missing", "producer": native_syntax.NATIVE_UNAVAILABLE, "reason": "no pin"}):
            answer = doc_examples.check(self.root, ["docs/examples.md"], state=state, runner=checker)
            self.assertEqual((answer["execution"], answer["result"], answer["items"], answer["total"]), ("unavailable", "notRun", [], 3))
            self.assertTrue(answer["reason"].startswith(native_syntax.NATIVE_UNAVAILABLE + f" ({state['state']}): {state['reason']}"), answer)
        self.assertEqual(checker.calls, [])
        # the state is read through the checker only when the caller gives none: a pin whose binary differs in the VM runs nothing
        self.make_pin()
        runner = Checker(binary_sha="0" * 64)
        answer = doc_examples.check(self.root, ["docs/examples.md"], runner=runner)
        self.assertEqual((answer["execution"], answer["result"], answer["nativeSyntax"]["state"]), ("unavailable", "notRun", "stale"))
        self.assertIn("SHA-256 of the pin", answer["reason"])
        self.assertEqual(runner.calls, [])
        native_syntax._VERIFIED.clear()
        answer = doc_examples.check(self.root, ["docs/examples.md"], runner=Checker(binary_sha=SHA, refused_in="nothing"))
        self.assertEqual((answer["execution"], answer["result"], answer["nativeSyntax"]["state"]), ("completed", "passed", "fresh"), answer)

    def make_pin(self):
        """A pin that matches the files of this root and names the stand-in's binary and text."""
        native_syntax._VERIFIED.clear()
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "reader\n")
        write(self.root, "lmx-dev/kernel-3/tests/syntax_check.lm2", "entry\n")
        inputs = native_syntax.input_paths(self.root)
        translator = native_syntax.translator_hash(self.root)
        pin = {"format": native_syntax.PIN_FORMAT, "inputs": inputs, "binarySha256": SHA, "textSha256": SHA,
               "translator": translator, "sourceCommit": "c0ffee", "built": "2026-12-19T15:51:55",
               "fingerprint": native_syntax.fingerprint(self.root, inputs, translator)}
        (self.root / native_syntax.BUILD_DIR).mkdir(parents=True, exist_ok=True)
        (self.root / native_syntax.BUILD_DIR / native_syntax.PIN).write_text(json.dumps(pin), encoding="utf-8")

    def test_an_unclosed_fence_and_a_file_the_checker_cannot_read(self):
        document = self.root / "docs/examples.md"
        document.write_text('<a id="open"></a>\n```lm2\n    return: 0\n', encoding="utf-8")
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=self.checker)
        self.assertEqual((answer["result"], answer["items"], answer["unclosedFences"]),
                         ("rejected", [], [{"file": "docs/examples.md", "line": 3, "anchor": "open", "language": "lm2"}]), answer)
        document.write_text(DOCUMENT, encoding="utf-8")
        # the checker reads the first fence and not the second: that one is unavailable and the page indeterminate
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH,
                                   runner=Checker(binary_sha=SHA, unreadable={2}))
        self.assertEqual((answer["result"], answer["execution"]), ("indeterminate", "completed"), answer)
        self.assertEqual([item["status"] for item in answer["items"]], ["accepted", "unavailable", "accepted"])
        self.assertIn("cannot read", answer["items"][1]["reason"])

    def test_a_form_the_reader_does_not_write_yet_is_counted_apart(self):
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH,
                                    runner=Checker(binary_sha=SHA, unwritten={1}, refused_in="nothing"))
        first = answer["items"][0]
        self.assertEqual((first["status"], first["reason"], first["matchesExpectation"], answer["notWritten"]),
                         ("unavailable", native_syntax.NOT_WRITTEN, None, 1), answer)
        self.assertIn("line", first["diagnostics"][0])
        # no error was found, and not every fence was checked
        self.assertEqual(answer["result"], "indeterminate", answer)
        # it hides no refusal of another fence
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH,
                                    runner=Checker(binary_sha=SHA, unwritten={1}))
        self.assertEqual((answer["result"], answer["items"][1]["status"], answer["notWritten"]), ("rejected", "refused", 1), answer)

    def test_names_pages_and_limits_are_checked_before_anything_runs(self):
        for names in (["../outside.md"], ["/abs.md"], ["docs/missing.md"], ["docs"], [5]):
            with self.subTest(names=names), self.assertRaises(ValueError):
                doc_examples.check(self.root, names, state=FRESH, runner=self.checker)
        for offset, limit in ((-1, 10), (0, 0), (0, 1001), ("0", 10), (0, "10")):
            with self.subTest(offset=offset, limit=limit), self.assertRaises(ValueError):
                doc_examples.check(self.root, ["docs/examples.md"], offset, limit, state=FRESH, runner=self.checker)
        self.assertEqual(self.checker.calls, [])
        self.assertEqual(doc_examples.check(self.root, [], state=FRESH, runner=self.checker)["result"], "passed")

    def test_by_the_service_configuration_the_call_takes_a_slot_and_a_full_machine_refuses_it(self):
        """With the service configuration the call into the VM is a run of the machine (slots.py): it holds a slot while it
        runs and releases it; a machine whose slots are all taken starts nothing and is answered with the reason."""
        from tools.lmx_dev.tests import slots_helper
        config = self.root / "build/lmx_dev/config.json"  # no configuration file: the default slots
        checker = Checker(binary_sha=SHA, refused_in="nothing")
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=checker, config=config)
        self.assertEqual((answer["execution"], answer["result"], answer["slot"]), ("completed", "passed", 1), answer)
        self.assertEqual(slots_helper.names(), [])  # released at the end of the call
        # without a service configuration (the unit tests of this module, a plain call) nothing is asked of the slots
        self.assertNotIn("slot", doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=checker))
        self.assertEqual(slots_helper.names(), [])
        taken = slots_helper.fill(operation="check:translate")
        self.addCleanup(slots_helper.empty, taken)
        checker = Checker(binary_sha=SHA, refused_in="nothing")
        answer = doc_examples.check(self.root, ["docs/examples.md"], state=FRESH, runner=checker, config=config)
        self.assertEqual((answer["execution"], answer["result"], answer["items"], answer["nativeSyntax"]["state"]),
                         ("unavailable", "notRun", [], "fresh"), answer)
        self.assertIn("All 8 slots are taken", answer["reason"])
        self.assertEqual([holder["slot"] for holder in answer["holders"]], list(range(1, 9)))
        self.assertEqual((answer["numbers"]["freeSlots"], answer["numbers"]["notYetTakenMiB"]), (0, 8 * 600))
        self.assertEqual(checker.calls, [])
        # no fence was written for the refused call: the folder of the fence checks holds nothing
        left = self.root / doc_examples.CHECK_DIR
        self.assertEqual([path.name for path in left.iterdir()] if left.is_dir() else [], [])

    def test_blocks_follow_the_languages_the_anchors_and_the_closing_fence(self):
        text = ('# One\n```lmx\na\n```\n~~~lm2\nb\n```\n~~~\n```text\nkept\n```\n````lm3\n```\ninside\n````\n'
                '<a id="explicit"></a>\n```lmx\nc\n')
        found = doc_examples.blocks(text, "x.md")
        self.assertEqual([(block["line"], block["language"], block["anchor"], block["text"], block["closed"]) for block in found],
                         [(3, "lmx", "one", "a\n", True), (6, "lm2", "one", "b\n```\n", True),
                          (13, "lm3", "one", "```\ninside\n", True), (18, "lmx", "explicit", "c\n", False)])


if __name__ == "__main__":
    unittest.main()
