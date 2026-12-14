"""One projection for every spelling (grammar 2.3, 7.2.1: spellings leave no record).

A declaration written in a line, a compact call or a block form is one declaration, and const: takes the same arguments
in its three forms: the functions of the generated C that build the clean graph, and the catalogue's projection, are
identical.  The names of C locals carry the source line and are no part of the graph.
"""

from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalogue import export_graph
from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")

PROGRAM = """probe:
    D:
{data}    return: int
    run:
{code}        return: a - 1
"""

DECLARATIONS = {
    "line": ("int: a 1",),
    "call": ("int(a 1)",),
    "block": ("int:", "    a 1"),
}

CONSTANTS = {
    "line": ("const: int: a 1; int: b 2",),
    "call": ("const(int: a 1; int: b 2)",),
    "block": ("const:", "    int: a 1", "    int: b 2"),
}


STRING_RECORDS = """probe:
    D:
        @char: p 4096
        @char: s "abc"
    return: int
    run:
        return: 0
"""


def program(lines) -> str:
    written = "".join(f"        {line}\n" for line in lines)
    return PROGRAM.format(data=written, code=written)


def graph_of(source: str) -> list[str]:
    """The functions that build the clean graph, from the C of the passes of the command line."""
    analysed = analyze([("t.lm2", source)], abi=ABI, entry="probe\\run", target_os="linux")
    entry = resolve(analysed.roots[0], "probe\\run", analysed)
    validate_entry(analysed, entry)
    code = Backend(analysed, ABI).compile(entry, [])
    found = re.findall(r"^static void (?:lm_fill_scope_\d+|lm_build_graph)\(LmContext \*e\) \{\n.*?^\}", code,
                       re.DOTALL | re.MULTILINE)
    assert found, "no graph functions in the generated C"
    return found


def projected(source: str) -> list[dict]:
    """The catalogue's projection of a source, without the places the spellings were written at."""
    nodes = export_graph([("t.lm2", source)])["files"][0]["nodes"]
    return [{key: value for key, value in node.items() if key not in ("line", "col", "endLine", "endCol")}
            for node in nodes]


class ProjectionTests(unittest.TestCase):
    def one_projection(self, spellings):
        sources = {name: program(lines) for name, lines in spellings.items()}
        for name in ("call", "block"):
            with self.subTest(form=name):
                self.assertEqual(graph_of(sources[name]), graph_of(sources["line"]))
                self.assertEqual(projected(sources[name]), projected(sources["line"]))

    def test_a_declaration_has_one_projection_in_its_three_forms(self):
        self.one_projection(DECLARATIONS)

    def test_const_has_one_projection_in_its_three_forms(self):
        self.one_projection(CONSTANTS)
        self.assertIn("const", [node.get("head") for node in projected(program(CONSTANTS["line"]))])

    def test_a_string_record_and_a_numeric_address_project_differently(self):
        # PORT.md, 8 December: the string is a record of the description "string of 3 characters" over @char; the numeric
        # address is a record of @char itself. Both declarations keep the declared TYPE @char for every consumer.
        analysed = analyze([("t.lm2", STRING_RECORDS)], abi=ABI, entry="probe\\run", target_os="linux")
        rows = export_graph([("t.lm2", STRING_RECORDS)], programs=[analysed])["files"][0]["decls"]
        declared = {row["name"]: row for row in rows}
        address, string = declared["probe\\D\\p"], declared["probe\\D\\s"]
        self.assertEqual(address["type"], string["type"])
        self.assertEqual(address["record"], address["type"])
        self.assertEqual(string["record"], "string[3]" + string["type"])
        self.assertNotEqual(address["record"], string["record"])


if __name__ == "__main__":
    unittest.main()
