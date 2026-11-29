"""Test adjustments: marks of runs already made, the unknown-name case, spellings of the snapshot and the inventory."""
import io
import sys
from pathlib import Path


def main():
    folder = Path(sys.argv[1])
    path = folder / "closures.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    old = r'''    outside = sorted(p for p in expected if not p.startswith(source))
    if outside:
        raise Refused(f"Closure {chosen!r}: the stage manifest lists a file outside stage/src: {outside[0]}")'''
    new = r'''    outside = sorted(expected[p][1] for p in expected if not p.startswith(source))
    if outside:
        raise Refused(f"Closure {chosen!r}: the stage manifest lists a file outside stage/src: {outside[0]}")'''
    if text.count(old) != 1:
        raise SystemExit("closures.py: outside check not found")
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))

    path = folder / "tests" / "test_closures.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    rep(r'''                        "pinsManifest": str(self.artifacts)}
        self.fresh()
''', r'''                        "pinsManifest": str(self.artifacts)}
        self.marked = set()
        self.fresh()
''')
    rep(r'''        write_json(self.config, data)
        self.permit.unlink(missing_ok=True)
        shutil.rmtree(self.root / "runs", ignore_errors=True)
''', r'''        write_json(self.config, data)
        self.permit.unlink(missing_ok=True)
        shutil.rmtree(self.root / "runs", ignore_errors=True)
        self.mark_runs()
''')
    rep(r'''    def runs(self):
        folder = self.root / "runs"
        return sorted(folder.iterdir()) if folder.exists() else []

    def assertNothingStarted(self, answer, *words):
        self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"), answer)
        for word in words:
            self.assertIn(word, answer["message"])
        for run in self.runs():
            self.assertFalse((run / "output.log").exists(), "a producer was started for a refused request")

    def assertRefusedBeforeAnyProcess(self, answer, *words):
        self.assertNothingStarted(answer, *words)
        self.assertEqual(self.runs(), [], "a run folder was made for a refused request")
''', r'''    def runs(self):
        folder = self.root / "runs"
        return sorted(folder.iterdir()) if folder.exists() else []

    def mark_runs(self):
        """The runs made so far; the next refusal must add none that started a producer."""
        self.marked = {run.name for run in self.runs()}

    def new_runs(self):
        return [run for run in self.runs() if run.name not in self.marked]

    def assertNothingStarted(self, answer, *words):
        self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"), answer)
        for word in words:
            self.assertIn(word, answer["message"])
        for run in self.new_runs():
            self.assertFalse((run / "output.log").exists(), "a producer was started for a refused request")

    def assertRefusedBeforeAnyProcess(self, answer, *words):
        self.assertNothingStarted(answer, *words)
        self.assertEqual(self.new_runs(), [], "a run folder was made for a refused request")
''')
    rep(r'''            "unknown name": (candidate, "Unknown producer closure", None),''',
        r'''            "unknown name": (lambda: self.runner.run("check:syntax", str(self.source), closure="nope"),
                              "Unknown producer closure", None),''')
    rep(r'''        snapshot = json.loads(Path(answer["inputSnapshot"]).read_text(encoding="utf-8"))
        verified = [self.config, self.source, self.stage_file, self.extra_file, self.candidate_tool,
                    self.manifest, self.artifacts, Path(sys.executable)]
        self.assertEqual(set(snapshot), {str(p) for p in verified})
        for path in verified:
            self.assertEqual(snapshot[str(path)], sha(path))''', r'''        snapshot = json.loads(Path(answer["inputSnapshot"]).read_text(encoding="utf-8"))
        verified = [self.config, self.source, self.stage_file, self.extra_file, self.candidate_tool,
                    self.manifest, self.artifacts, Path(sys.executable)]
        self.assertEqual({key(p) for p in snapshot}, {key(p) for p in verified})
        by_path = {key(p): digest for p, digest in snapshot.items()}
        for path in verified:
            self.assertEqual(by_path[key(path)], sha(path))''')
    rep(r'''        # The current runner admits exactly what the permit names.
        self.assertEqual(self.candidate()["result"], "passed")
        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
''', r'''        # The current runner admits exactly what the permit names.
        self.assertEqual(self.candidate()["result"], "passed")
        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.mark_runs()
''')
    rep(r'''                                 ("passed", CANDIDATE, "graph"))
                for bad in ("nope", "../../elsewhere", "C:/Windows/notepad.exe", "--closure=x"):''', r'''                                 ("passed", CANDIDATE, "graph"))
                self.mark_runs()
                for bad in ("nope", "../../elsewhere", "C:/Windows/notepad.exe", "--closure=x"):''')
    rep(r'''        asyncio.run(scenario())
        self.assertEqual(len(self.runs()), 1, "an unknown name started nothing")''', r'''        asyncio.run(scenario())
        self.assertEqual(len(self.runs()), 1, "an unknown name started nothing")''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("tests updated")


if __name__ == "__main__":
    main()
