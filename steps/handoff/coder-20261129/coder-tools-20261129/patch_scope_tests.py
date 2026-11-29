"""Two test-text fixes after the exact-scope change."""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "tests" / "test_closures.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, new)

    rep(r'''        self.assertIn(DEFAULT_CLOSURE, self.runner.load()["closures"] if DEFAULT_CLOSURE in self.runner.load()["closures"] else ["(flat)"])
''', r'''        self.assertNotIn(DEFAULT_CLOSURE, permit["closures"])
        self.assertNotIn(DEFAULT_CLOSURE, permit["effectiveHashes"])
''')
    rep(r'''        # Without names: the former permit, the accepted bundle only.
        self.assertEqual(self.admitted()["closures"] if "closures" in self.admitted() else {}, {})
''', r'''        # Without names: the former permit, the accepted bundle only.
        legacy = self.admitted()
        self.assertEqual(set(legacy), {"expires", "configHash", "reason"})
''')
    rep(r'''    def test_bootstrap_and_static_stay_where_they_are(self):
        self.admitted([CANDIDATE])''', r'''    def test_bootstrap_and_static_stay_where_they_are(self):
        self.admitted([DEFAULT_CLOSURE, CANDIDATE])''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("tests fixed")


if __name__ == "__main__":
    main()
