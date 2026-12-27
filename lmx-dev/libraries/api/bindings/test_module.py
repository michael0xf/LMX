"""Integration test using the generated module and the real LMX library."""

import re
import sys
import unittest
from pathlib import Path

import lmx


class SQLiteModuleTest(unittest.TestCase):
    def test_consent_and_lifetime(self):
        with lmx.Context(self.library) as context:
            with self.assertRaises(lmx.LMXError) as denied:
                context.do("module.attach", self.module, {"consent": False}).close()
            self.assertEqual(denied.exception.code, lmx.Status.DENIED)

            with context.do("module.attach", self.module, {"consent": True}) as owner:
                for name in (r"db.sql.sqlite3\libversion_number", r"db.sql\libversion_number"):
                    with owner.bind(name) as method:
                        with self.assertRaises(lmx.BusyError):
                            context.do("module.detach", owner).close()
                        with method() as result:
                            self.assertEqual(result.kind, lmx.Kind.INTEGER)
                            self.assertEqual(result.as_long(), self.version)
                with context.do("module.detach", owner) as result:
                    self.assertEqual(result.kind, lmx.Kind.NULL)
                    self.assertIsNone(result.scalar())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 test_module.py LIBLMX SQLITE_MODULE")
    SQLiteModuleTest.library = Path(sys.argv[1]).resolve(strict=True)
    SQLiteModuleTest.module = str(Path(sys.argv[2]).resolve(strict=True))
    root = Path(__file__).resolve().parents[4]
    header = root / "third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h"
    number = re.search(r"^#define\s+SQLITE_VERSION_NUMBER\s+(\d+)\b",
                       header.read_text(encoding="utf-8"), re.MULTILINE)
    SQLiteModuleTest.version = int(number[1])
    unittest.main(argv=[sys.argv[0]], verbosity=2)
