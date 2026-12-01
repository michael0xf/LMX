"""Mark the run made by the legacy permit before the refusal that follows it."""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "tests" / "test_closures.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    old = r'''        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.assertRefusedBeforeAnyProcess(self.candidate(), "does not admit closure")'''
    new = r'''        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.mark_runs()
        self.assertRefusedBeforeAnyProcess(self.candidate(), "does not admit closure")'''
    if text.count(old) != 1:
        raise SystemExit("expected once, found %d" % text.count(old))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))
    print("tests updated")


if __name__ == "__main__":
    main()
