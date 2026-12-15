"""Round 2 of review fixes for the static-phase scripts (written as a file: a shell heredoc halves backslashes).

  1. patch_static_service.py: the fixture line whose escape the heredoc halved (a raw newline inside the fixture string);
  2. patch_static_service.py: the imported `key` is bound as `same_path` -- run() has a loop variable named `key`;
  3. test_static.py: the translation-phase assertion (the fixture's diagnostic names the checked file).
"""
import io
import sys

T = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
P = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
     "w-lmx-dev-static-coder/out/tools/lmx_dev/tests/test_static.py")


def edit(path, pairs):
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit("%s: found %d times: %r" % (path.rsplit("/", 1)[-1], text.count(old), old[:80]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("edited", path.rsplit("/", 1)[-1], len(pairs))


edit(T + "patch_static_service.py", [
    # 1. the raw string of the patch script must hold the two characters backslash and n
    ('''        (Path("l2src") / "lmx_dev_static_left_behind.lm1").write_text("written into a folder of the stage source tree
",
                                                                      encoding="utf-8")
''', '''        (Path("l2src") / "lmx_dev_static_left_behind.lm1").write_text("written into a folder of the stage source tree\\n",
                                                                      encoding="utf-8")
'''),
    # 2. no clash with the loop variable of run()
    ("from .closures import (Refused, admit, key, listing, require, select, stage_inventory, validate, verify_pins,",
     "from .closures import (Refused, admit, key as same_path, listing, require, select, stage_inventory, validate,"),
    ("                        same = next((name for name in guard if key(name) == key(label)), None)\n",
     "                        same = next((name for name in guard if same_path(name) == same_path(label)), None)\n"),
])

edit(P, [
    # 3. the diagnostic of the fixture names the checked file in both phases
    ('''        self.assertEqual((located["diagnostics"][0]["phase"], located["diagnosticsOutsideSource"]), ("translate", 1),
                         "a line of the translation phase keeps its phase; the fixture's diagnostic is not a file")
''', '''        self.assertEqual((located["diagnostics"][0]["phase"], located["diagnosticsOutsideSource"]), ("translate", 0),
                         "a located line of the translation phase keeps its phase")
'''),
])


if __name__ == "__main__":
    pass
