"""The built source graph is the same whether its operations run through lm_graph_run over the tables or as C
statements one after another, the form the table replaced.  graph_walk.dump_graph prints the built graph."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))

import graph  # noqa: E402
from compiler import Backend  # noqa: E402
from graph_walk import dump_graph  # noqa: E402
from model import analyze, resolve  # noqa: E402
from numeric import NumericABI  # noqa: E402

FIXTURES = ("graph_forms", "array_literal_record", "string_pointer_record", "deferred_defaults")
COMPILER = shutil.which("gcc") or shutil.which("cc")


def statements(emitter: graph.GraphEmitter, making: list[tuple], contents: list[tuple]) -> str:
    """GraphEmitter.render with each operation as C statements: a Structure is filled right where it is made."""
    types, names = list(emitter.types), list(emitter.names)
    values, arrays = list(emitter.values), list(emitter.arrays)
    body: list[str] = []

    def run(operations: list[tuple]) -> None:
        frames = [["e->root", 0, None]]      # [the Structure, its next slot, its length]
        last = made = ""
        scopes = 0
        for kind, *operands in operations:
            frame = frames[-1]
            place = f"{frame[0]}->storage[{frame[1]}]"
            if kind == "segment":
                frames = [[f"lm_graph_scopes[{operands[0] - 1}]" if operands[0] else "e->root", 0, None]]
                continue
            if kind == "slot":
                frame[1] = operands[0]
                continue
            if kind == "name":
                body.append(f"lm_name_at(e, &{last}, {names[operands[0]]});")
                continue
            if kind in ("comment", "document_comment"):
                owner, index = (frame[0], frame[1]) if kind == "comment" else ("e->root", "SIZE_MAX")
                body.append(f"{{ const LmGraphComment c = {emitter.comment_rows[operands[0]]}; lm_comment(e, {owner}, "
                            f"{index}, c.placement, c.source, c.offset, c.line, c.column, c.text, c.length, c.ordinal); }}")
                continue
            if kind == "scope":
                body.append(f"lm_graph_scopes[{scopes}] = lm_structure(e, e->structure_type, {frame[0]}, {operands[0]});")
                body.append(f"{place} = lm_graph_scopes[{scopes}];")
                scopes += 1
            elif kind == "structure":
                made = f"structure_{len(body)}"
                body.append(f"Lmx *{made} = lm_structure(e, {types[operands[0]]}, {frame[0]}, {operands[1]});")
                body.append(f"{place} = {made};")
            elif kind == "word":
                body.append(f"{place} = lm_record(e, e->name_type, 0, 1, NULL);")
                body.append(f"lm_name_at(e, &{place}, {names[operands[0]]});")
            elif kind == "value":
                native, initializer = values[operands[1]]
                body.append(f"{{ {native} value = {initializer}; {place} = lm_record(e, {types[operands[0]]}, "
                            f"sizeof value, LM_ALIGN({native}), &value); }}")
            elif kind == "absent":
                body.append(f"{place} = lm_record(e, {types[operands[0]]}, 0, 1, NULL);")
            elif kind == "array":
                data, native, count, flexible = arrays[operands[1]]
                body.append(f"{place} = lm_array(e, {types[operands[0]]}, {frame[0]}, {count}, sizeof({native}), "
                            f"LM_ALIGN({native}), {data}, {flexible});")
            else:
                assert kind == "string_pointer", kind
                data, native, count, _ = arrays[operands[2]]
                body.append(f"{{ void *bytes = lm_record(e, {types[operands[0]]}, {count} * sizeof({native}), "
                            f"LM_ALIGN({native}), {data}); {place} = lm_record(e, {types[operands[1]]}, sizeof bytes, "
                            f"LM_ALIGN(void *), &bytes); }}")
            last = place
            frame[1] += 1
            if kind == "structure" and operands[1]:
                frames.append([made, 0, operands[1]])
            while len(frames) > 1 and frames[-1][1] == frames[-1][2]:
                frames.pop()

    body += ["lm_names_init(e);", f"e->root = lm_structure(e, e->structure_type, NULL, {len(emitter.backend.top_statements)});"]
    run(making)
    body += ["lm_owners_init(e);", "lm_prepare_requirements(e);"]
    run(contents)
    # the runtime of the tables gives the TYPE of the comment rows
    output = ["enum { " + ", ".join("LM_G_" + name for name in graph._OPERATIONS) + " };", graph._GRAPH_RUN]
    output += [f"static {native} {data}[] = {initializer};" for (native, initializer), data in emitter.data.items()]
    output.append("static void lm_build_graph(LmContext *e) {\n" + "\n".join("    " + line for line in body) + "\n}")
    return "\n".join(output)


@unittest.skipUnless(COMPILER, "C99 host compiler unavailable")
class GraphTableTests(unittest.TestCase):
    def dump(self, source: Path, directory: Path, render) -> str:
        model, target = ("llp64", "win") if os.name == "nt" else ("lp64", "linux")
        abi = NumericABI.for_model(model)
        program = analyze([(source.name, source.read_text(encoding="utf-8-sig"))], abi=abi, entry="probe\\run",
                          target_os=target)
        entry = next(found for root in program.roots for found in [resolve(root, "probe\\run", program)])
        backend = Backend(program, abi)
        if render is None:
            code = backend.compile(entry, [])
        else:
            with mock.patch.object(graph.GraphEmitter, "render", render):
                code = backend.compile(entry, [])
        c_file = directory / "walk.c"
        c_file.write_text(dump_graph(code), encoding="utf-8", newline="\n")
        executable = directory / "walk"
        built = subprocess.run([COMPILER, "-std=c99", "-Wall", "-Werror=implicit-function-declaration",
                                str(c_file), "-o", str(executable), "-lm"], capture_output=True, text=True, timeout=120)
        self.assertEqual(built.returncode, 0, built.stderr)
        done = subprocess.run([str(executable)], capture_output=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.decode("utf-8")

    def test_the_tables_build_the_graph_of_the_statements(self):
        for name in FIXTURES:
            with self.subTest(fixture=name), tempfile.TemporaryDirectory(prefix="lmx-graph-") as directory:
                source = TESTS / "fixtures" / (name + ".lm2")
                tables = self.dump(source, Path(directory), None)
                self.assertTrue(tables.startswith("root Structure"), tables[:200])
                self.assertEqual(tables, self.dump(source, Path(directory), statements))


if __name__ == "__main__":
    unittest.main()
