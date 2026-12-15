"""Round 4: two assertions of test_static.py (a P0 line names no file; the translation phase needs its own fixture answer)."""
import io

P = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
     "w-lmx-dev-static-coder/out/tools/lmx_dev/tests/test_static.py")
text = io.open(P, "r", encoding="utf-8", newline="").read()
pairs = [
    ('''            self.assertEqual((answer["diagnostics"][0]["message"], answer["diagnostics"][0]["phase"]), (message, phase))
            self.assertEqual(Path(answer["diagnostics"][0]["file"]), self.source)
''', '''            self.assertEqual((answer["diagnostics"][0]["message"], answer["diagnostics"][0]["phase"]), (message, phase))
            if phase == "static":
                self.assertEqual(Path(answer["diagnostics"][0]["file"]), self.source)
            else:
                self.assertIsNone(answer["diagnostics"][0]["file"], "P0 names no file; none is invented")
'''),
    ('''        self.configure("check_reject")
        located = self.runner.run("check:translate", str(self.source), closure=NEW)
''', '''        self.data["operations"]["check:translate"]["argv"][2] = "check_reject"
        self.write()
        self.window()
        located = self.runner.run("check:translate", str(self.source), closure=NEW)
'''),
]
for old, new in pairs:
    if text.count(old) != 1:
        raise SystemExit("found %d times: %r" % (text.count(old), old[:70]))
    text = text.replace(old, new)
io.open(P, "w", encoding="utf-8", newline="").write(text)
print("test_static.py repaired")
