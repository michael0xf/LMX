"""Check direct generic declarations through the public core catalogue."""
import hashlib
import json
from pathlib import Path
import unittest

from rebuild_core import project_records


ROOT = Path(__file__).resolve().parents[3]
CORE = ROOT / "docs/core_catalog/core"


class CoreCatalogueTests(unittest.TestCase):
    def test_identity_keeps_automatic_type_and_returns_the_explicit_value(self):
        rows = project_records(CORE / "inventory.lmx")
        self.assertEqual(rows, json.loads((CORE / "inventory.json").read_text()))
        identity, = (row for row in rows if row["path"] == "call\\identity")
        self.assertEqual(identity["signature"], "identity(arg)")
        self.assertEqual(identity["declaredInputs"], ["T :lmx", "arg :T"])
        self.assertEqual(identity["computedTypeInputs"], ["arg :T"])
        self.assertEqual(identity["argumentRoles"], ["AUTOMATIC_TYPE", "VALUE"])
        self.assertEqual(identity["result"], "T")
        self.assertEqual(identity["declaredThrows"], [])
        self.assertEqual(identity["target"], "FxIdentity\\identity")
        self.assertEqual(identity["operandTarget"], identity["target"])

        source = (ROOT / identity["source"]).read_bytes()
        self.assertEqual(identity["sourceSha256"], hashlib.sha256(source).hexdigest())
        start = identity["sourceLine"] - 1
        body = source.decode().splitlines()[start:start + 2]
        self.assertEqual([line.strip() for line in body], ["identity:", "return: arg"])

        summary = json.loads((CORE / "summary.json").read_text())
        self.assertEqual(summary["computed_type_input_declarations"],
                         sum(len(row["computedTypeInputs"]) for row in rows))
        self.assertIn("`identity(arg)`", (CORE / "README.ru.md").read_text())


if __name__ == "__main__":
    unittest.main()
