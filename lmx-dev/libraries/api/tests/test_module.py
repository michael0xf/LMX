"""Integration test using an explicit ABI 1 module and the real LMX library."""

import sys
import unittest
from pathlib import Path

import lmx


class ModuleTest(unittest.TestCase):
    def test_consent_and_lifetime(self):
        with lmx.Context(self.library) as context:
            with self.assertRaises(lmx.LMXError) as denied:
                context.do("module.attach", self.module, {"consent": False}).close()
            self.assertEqual(denied.exception.code, lmx.Status.DENIED)

            with context.do("module.attach", self.module, {"consent": True}) as owner:
                for name in ("test.answer", "fixture.answer"):
                    with owner.bind(name) as method:
                        with self.assertRaises(lmx.BusyError):
                            context.do("module.detach", owner).close()
                        with method() as result:
                            self.assertEqual(result.kind, lmx.Kind.INTEGER)
                            self.assertEqual(result.as_long(), 42)
                with context.do("module.detach", owner) as result:
                    self.assertEqual(result.kind, lmx.Kind.NULL)
                    self.assertIsNone(result.scalar())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 test_module.py LIBLMX MODULE")
    ModuleTest.library = Path(sys.argv[1]).resolve(strict=True)
    ModuleTest.module = str(Path(sys.argv[2]).resolve(strict=True))
    unittest.main(argv=[sys.argv[0]], verbosity=2)
