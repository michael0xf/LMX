import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import write_json
from tools.lmx_dev.spec import SpecIndex

ROOT = Path(__file__).resolve().parents[3]
CATALOGUE = Path(__file__).resolve().parents[1] / "catalogue.json"


class SpecTests(unittest.TestCase):
    def test_real_queries_preserve_sources_and_notation(self):
        index = SpecIndex(ROOT, CATALOGUE)
        expected = {"R0": "program.root_startup", "Main": "program.root_startup",
                    "@int:": "types.prefix", "type[5]: args": "types.prefix", "[5]type": "types.prefix",
                    "int@:": "types.postfix", "int[]": "types.postfix", "`@name`": "syntax.names",
                    "::": "syntax.signature", "динамическое связывание": "binding.chain",
                    "context:": "binding.context", "context write": "binding.context_write",
                    "контекстное связывание": "binding.chain", "binding.dynamic": "binding.context",
                    "choose(T)": "types.choose", "вычисляемая голова": "types.computed_head",
                    "constant folding": "graph.primitive_values", "общие типы процесса": "types.process_context",
                    "private:": "binding.private", "own default": "binding.own_default",
                    "bind": "operations.bind", "Pattern-then": "patterns.then",
                    "кадр DATA": "binding.retained_data", "кадры DATA": "binding.retained_data",
                    "retained DATA frame": "binding.retained_data",
                    "чистый граф и исполнение": "graph.pure_graph", "краткие правила LMX": "guide.short",
                    "краткая грамматика": "guide.grammar", "краткая семантика": "guide.semantics",
                    "тесты кадров DATA": "tests.data_frames", "новые правила LMX": "astra.repair",
                    "одиночное объявление": "astra.declarations", "таблицы модификаторов": "astra.modifiers",
                    "callback reentry tests": "tests.reentry", "миграция тестов L2": "tests.l2_migration",
                    "выборка P0": "tests.p0_migration"}
        for query, rule in expected.items():
            with self.subTest(query=query):
                answer = index.search(query, 80000)
                self.assertEqual(answer["status"], "found", answer)
                self.assertEqual(answer["ruleId"], rule)
                source = answer["source"]
                lines = (ROOT / source["file"]).read_bytes().decode("utf-8-sig").splitlines(keepends=True)
                self.assertEqual(answer["text"], "".join(lines[source["lineStart"]-1:source["lineEnd"]]))
        for rule in ("plan.stages", "plan.grammar", "plan.retained_data"):
            with self.subTest(retired_rule=rule):
                self.assertEqual(index.search(rule)["status"], "notFound")
        for topic, examples in (("tensor.depth", (".(2)op", ".(0)op")),
                                ("tensor.assignment", ("(a b c) := f()", ".:", "broadcast"))):
            with self.subTest(topic=topic):
                answer = index.search(topic)
                self.assertEqual(answer["status"], "found", answer)
                for example in examples:
                    self.assertIn(example, answer["text"])
        answer = index.search("then")
        self.assertEqual(answer["status"], "ambiguous")
        self.assertEqual({x["ruleId"] for x in answer["candidates"]}, {"operations.bind", "patterns.then"})

    def test_refresh_history_fences_missing_anchor_and_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, catalog = root / "a.md", root / "catalog.json"
            source.write_text('# Current\n<a id="rule"></a>\nnew value\n```\n# Not a heading\n```\n'
                              '# Historical\n<a id="old"></a>\nold-only-word\n', encoding="utf-8")
            write_json(catalog, {"documents": {"a.md": "normative"}, "rules": [
                {"id": "r", "source": "a.md#rule", "aliases": ["term"]}]})
            index = SpecIndex(root, catalog)
            before = index.search("term")
            self.assertIn("# Not a heading", before["text"])
            self.assertEqual(index.search("old-only-word")["status"], "notFound")
            self.assertEqual(index.search("old-only-word", include_history=True)["authority"], "historical")
            source.write_text(source.read_text().replace("new value", "new changed value " * 100), encoding="utf-8")
            after = index.search("term", 500)
            self.assertEqual(after["status"], "sectionTooLarge")
            self.assertNotIn("text", after)
            self.assertNotEqual(before["specRevision"], after["specRevision"])
            source.write_text("# Removed\n", encoding="utf-8")
            self.assertEqual(index.search("term")["status"], "indexError")

    def test_explicit_markdown_references_are_exact_but_free_search_remains(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plan = root / "work_plan.md"
            plan.write_text(
                "# Coordination\n"
                "References: `design/stage-3-translator/DESIGN.md#selected-call-translation`, "
                "`design/stage-3-translator/DESIGN.md#missing-anchor`, and "
                "`lmx-dev/kernel-3/VERIFICATION.md#selected-calls-20261211`.\n"
                "plan-only free lookup phrase\n"
                + ("padding " * 400),
                encoding="utf-8",
            )
            design = root / "design" / "stage-3-translator" / "DESIGN.md"
            design.parent.mkdir(parents=True)
            design.write_text(
                "# Translator\n"
                '<a id="selected-call-translation"></a>\n'
                "Exact selected-call translation rule.\n",
                encoding="utf-8",
            )
            alias = root / "design" / "alias.md"
            alias.write_text(
                "# Alias target\n"
                '<a id="requested-section"></a>\n'
                "This path is indexed under a conflicting rule id.\n",
                encoding="utf-8",
            )
            other = root / "other.md"
            other.write_text(
                "# Other source\n"
                '<a id="actual-section"></a>\n'
                "This is the rule id's actual source.\n",
                encoding="utf-8",
            )
            catalogue = root / "catalog.json"
            write_json(catalogue, {"documents": {
                "work_plan.md": "implementation",
                "design/stage-3-translator/DESIGN.md": "normative",
                "design/alias.md": "normative",
                "other.md": "normative",
            }, "rules": [{
                "id": "design/alias.md#requested-section",
                "source": "other.md#actual-section",
            }]})
            index = SpecIndex(root, catalogue)

            with self.subTest(query="unindexed referenced path"):
                answer = index.search(
                    "lmx-dev/kernel-3/VERIFICATION.md#selected-calls-20261211", 1000)
                self.assertEqual(answer["status"], "notFound", answer)
            with self.subTest(query="indexed path and anchor"):
                answer = index.search("design/stage-3-translator/DESIGN.md#selected-call-translation", 1000)
                self.assertEqual(answer["status"], "found", answer)
                self.assertEqual(answer["source"]["file"], "design/stage-3-translator/DESIGN.md")
                self.assertEqual(answer["source"]["anchor"], "selected-call-translation")
            with self.subTest(query="missing anchor in indexed path"):
                answer = index.search("design/stage-3-translator/DESIGN.md#missing-anchor", 1000)
                self.assertEqual(answer["status"], "notFound", answer)
            with self.subTest(query="path key points to a different source"):
                answer = index.search("design/alias.md#requested-section", 1000)
                self.assertEqual(answer["status"], "notFound", answer)
            with self.subTest(query="free word search"):
                answer = index.search("plan-only free lookup phrase", 80000)
                self.assertEqual(answer["status"], "found", answer)
                self.assertEqual(answer["source"]["file"], "work_plan.md")


class ProcessTests(unittest.TestCase):
    def test_timeout_and_cancellation_kill_descendants(self):
        child = ("import sys, time\n"
                 "while True:\n"
                 "    open(sys.argv[1], 'w').write(str(time.monotonic()))\n"
                 "    time.sleep(.05)\n")
        parent = ("import subprocess, sys, time\n"
                  "subprocess.Popen([sys.executable, '-c', sys.argv[2], sys.argv[1]])\n"
                  "time.sleep(60)\n")
        for cancelled in [False, True]:
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                heartbeat = root / "heartbeat.txt"
                stop = threading.Event()
                timer = threading.Timer(3, stop.set) if cancelled else None
                if timer:
                    timer.start()
                state, _ = execute([sys.executable, "-c", parent, str(heartbeat), child], root, dict(os.environ),
                                   root / "output.log", 30 if cancelled else 3, stop)
                if timer:
                    timer.join()
                self.assertEqual(state, "cancelled" if cancelled else "timeout")
                self.assertTrue(heartbeat.exists(), "the descendant did not start")
                last = heartbeat.read_text()
                time.sleep(.4)
                self.assertEqual(heartbeat.read_text(), last, "descendant survived tree termination")


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_real_handshake_and_tools(self):
        from tools.lmx_dev.stdio_client import Client
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        config = Path(temp.name) / "unconfigured.json"
        async with Client(ROOT, config) as client:
            names = {tool["name"] for tool in await client.list_tools()}
            self.assertEqual(names, {"get_spec_rule", "check_file", "service_status", "check_docs_edit",
                                     "catalogue_build", "query_catalogue", "check_doc_examples", "graph_diff"})
            result = await client.call_tool("get_spec_rule", {"topic": "R0"})
            self.assertEqual(result["ruleId"], "program.root_startup")
            result = await client.call_tool("get_spec_rule", {"topic": "[5]type"})
            self.assertEqual(result["ruleId"], "types.prefix")
            result = await client.call_tool("get_spec_rule", {
                "topic": "work_plan.md#not-a-real-anchor", "max_chars": 1000})
            self.assertEqual(result["status"], "notFound", result)
            result = await client.call_tool("get_spec_rule", {"topic": "astra.declarations", "max_chars": 80000})
            self.assertEqual(result["status"], "found", result)
            self.assertEqual(result["source"]["file"], "lmx-dev/redesign/astra/01-LMX-rules.ru.md")
            result = await client.call_tool("get_spec_rule", {"topic": "then"})
            self.assertEqual(result["status"], "ambiguous", result)
            reply = await client.call_tool("check_file", {"file": "missing.lm2", "phase": "static"}, raw=True)
            self.assertTrue(reply["isError"])
            self.assertEqual(reply["structuredContent"]["execution"], "unavailable")


if __name__ == "__main__":
    unittest.main()
