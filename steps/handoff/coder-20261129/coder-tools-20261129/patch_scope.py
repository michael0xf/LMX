"""Exact scope of an explicit permit: it admits exactly the names passed; `accepted` only when named.

    python patch_scope.py <out/tools/lmx_dev>
"""
import io
import sys
from pathlib import Path


def main():
    folder = Path(sys.argv[1])

    def patch(name, pairs):
        path = folder / name
        text = io.open(path, "r", encoding="utf-8", newline="").read()
        for old, new in pairs:
            if text.count(old) != 1:
                raise SystemExit("%s: expected once, found %d: %r" % (name, text.count(old), old[:70]))
            text = text.replace(old, new)
        io.open(path, "w", encoding="utf-8", newline="").write(text)

    patch("__main__.py", [
        (r'''    The permit names the closures it admits and, for each registered one, the hash of its effective configuration.
    Without names it admits the accepted bundle only and keeps the former shape.
    """''', r'''    The permit names the closures it admits and, for each registered one, the hash of its effective configuration.
    With names it admits exactly those (the accepted bundle only when it is named: ``--closure accepted``).
    Without names it admits the accepted bundle only and keeps the former shape.
    """'''),
        (r'''    admitted, hashes = [DEFAULT_CLOSURE], {}
    for name in dict.fromkeys(closures):
        effective = select(data, name)
        if name != DEFAULT_CLOSURE:
            hashes[name] = effective["effectiveHash"]
            admitted.append(name)''', r'''    admitted, hashes = [], {}
    for name in dict.fromkeys(closures):
        effective = select(data, name)
        admitted.append(name)
        if name != DEFAULT_CLOSURE:
            hashes[name] = effective["effectiveHash"]'''),
        (r'''    permit.add_argument("--closure", action="append", default=[],
                        help="Also admit this registered closure by name (repeatable); the accepted bundle is always admitted")''',
         r'''    permit.add_argument("--closure", action="append", default=[],
                        help="Admit exactly the closures named here (repeatable; the accepted bundle is `accepted`); "
                             "without the flag the permit admits the accepted bundle only")'''),
    ])

    patch("README.md", [
        (r'''Permit с именами допущенных связок открывает ведущий:

```powershell
build2/lmx_dev/venv/Scripts/python.exe tools/lmx_dev/entry.py permit --seconds 300 --reason "…" --closure return-at-graph05
```

Такой permit содержит `scopedConfigHash`, `closures` и `effectiveHashes` и **не
содержит** `configHash`: процесс со старым runner (до связок) не находит в нём
привязки и держит окно закрытым. Permit без `--closure` имеет прежний вид и
допускает только `accepted`; новый runner читает его тоже только для `accepted`.''',
         r'''Permit открывает ведущий. С `--closure` он допускает **ровно** перечисленные имена;
принятый комплект допускается только если назван явно:

```powershell
# только кандидат: проверка без closure (accepted) в этом окне закрыта
build2/lmx_dev/venv/Scripts/python.exe tools/lmx_dev/entry.py permit --seconds 300 --reason "…" --closure return-at-graph05
# приняты оба, каждый назван явно
build2/lmx_dev/venv/Scripts/python.exe tools/lmx_dev/entry.py permit --seconds 300 --reason "…" --closure accepted --closure return-at-graph05
```

Такой permit содержит `scopedConfigHash`, `closures` и `effectiveHashes` и **не
содержит** `configHash`: процесс со старым runner (до связок) не находит в нём
привязки и держит окно закрытым. Permit без `--closure` имеет прежний вид и
допускает только `accepted`; новый runner читает его тоже только для `accepted`.'''),
    ])

    patch("USAGE.md", [
        (r'''допустил её именем в permit, её можно выбрать **только по зарегистрированному имени**:''',
         r'''допустил её именем в permit (permit с именами допускает ровно перечисленные связки: если
`accepted` не назван, проверка без `closure` в этом окне закрыта), её можно выбрать
**только по зарегистрированному имени**:'''),
    ])

    patch(Path("tests") / "test_closures.py", [
        (r'''    def admitted(self, closures=()):
        return grant(self.runner, 60, "fixture", list(closures))''', r'''    def admitted(self, closures=()):
        return grant(self.runner, 60, "fixture", list(closures))

    def window(self, *closures):
        """A permit for exactly these closures, as the lead grants it on the CLI."""
        return grant(self.runner, 60, "fixture", list(closures))'''),
        (r'''        permit = self.admitted([CANDIDATE])
        before = self.runner.run("check:syntax", str(self.source))
        answer = self.candidate()
        self.assertEqual(answer["result"], "passed", answer)
        self.assertEqual((answer["argv"][0], answer["argv"][1]), (sys.executable, str(self.candidate_tool)),''',
         r'''        permit = self.admitted([DEFAULT_CLOSURE, CANDIDATE])
        before = self.runner.run("check:syntax", str(self.source))
        answer = self.candidate()
        self.assertEqual(answer["result"], "passed", answer)
        self.assertEqual((answer["argv"][0], answer["argv"][1]), (sys.executable, str(self.candidate_tool)),'''),
        (r'''        self.assertEqual(permit["effectiveHashes"], {CANDIDATE: closure["effectiveHash"]})''',
         r'''        self.assertEqual(permit["closures"], [DEFAULT_CLOSURE, CANDIDATE])
        self.assertEqual(permit["effectiveHashes"], {CANDIDATE: closure["effectiveHash"]})'''),
        (r'''    def test_permit_is_scoped_and_an_older_runner_does_not_accept_it(self):
        permit = self.admitted([CANDIDATE, CANDIDATE])
        loaded = self.runner.load()["_loadedHash"]
        self.assertEqual(set(permit), {"expires", "scopedConfigHash", "reason", "closures", "effectiveHashes"})
        self.assertEqual((permit["scopedConfigHash"], permit["closures"]), (loaded, [DEFAULT_CLOSURE, CANDIDATE]))
        self.assertEqual(permit["effectiveHashes"], {CANDIDATE: select(self.runner.load(), CANDIDATE)["effectiveHash"]})
        # The gate of a runner that ignores closures finds no binding and keeps the window closed.
        self.assertFalse(former_gate(permit, loaded, self.config))
        # The current runner admits exactly what the permit names.
        self.assertEqual(self.candidate()["result"], "passed")
        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.mark_runs()''', r'''    def test_permit_is_scoped_and_an_older_runner_does_not_accept_it(self):
        permit = self.admitted([DEFAULT_CLOSURE, CANDIDATE, CANDIDATE])
        loaded = self.runner.load()["_loadedHash"]
        self.assertEqual(set(permit), {"expires", "scopedConfigHash", "reason", "closures", "effectiveHashes"})
        self.assertEqual((permit["scopedConfigHash"], permit["closures"]), (loaded, [DEFAULT_CLOSURE, CANDIDATE]))
        self.assertEqual(permit["effectiveHashes"], {CANDIDATE: select(self.runner.load(), CANDIDATE)["effectiveHash"]})
        # The gate of a runner that ignores closures finds no binding and keeps the window closed.
        self.assertFalse(former_gate(permit, loaded, self.config))
        # The current runner admits exactly what the permit names.
        self.assertEqual(self.candidate()["result"], "passed")
        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.mark_runs()'''),
        (r'''    def test_grant_refuses_unknown_names_and_a_busy_pipeline_without_writing(self):''', r'''    def test_an_explicit_permit_admits_exactly_its_names_and_not_the_default(self):
        # A permit for a candidate only: the accepted producer is not started in this window, by any route.
        permit = self.admitted([CANDIDATE])
        self.assertEqual(permit["closures"], [CANDIDATE])
        self.assertIn(DEFAULT_CLOSURE, self.runner.load()["closures"] if DEFAULT_CLOSURE in self.runner.load()["closures"] else ["(flat)"])
        self.assertRefusedBeforeAnyProcess(self.runner.run("check:syntax", str(self.source)), "does not admit closure 'accepted'")
        self.assertRefusedBeforeAnyProcess(self.runner.run("check:syntax", str(self.source), closure=DEFAULT_CLOSURE),
                                           "does not admit closure 'accepted'")
        self.assertRefusedBeforeAnyProcess(self.runner.run("bootstrap:smoke"), "does not admit closure 'accepted'")
        self.assertEqual(self.runner.status()["compilerWindow"], "permitted")
        self.assertEqual([item["admitted"] for item in self.runner.status()["closures"].values()], [False, True])
        self.assertEqual(self.candidate()["result"], "passed")
        # The accepted bundle joins only when it is named too.
        permit = self.admitted([DEFAULT_CLOSURE, CANDIDATE])
        self.assertEqual(permit["closures"], [DEFAULT_CLOSURE, CANDIDATE])
        self.assertEqual(self.runner.run("check:syntax", str(self.source))["result"], "passed")
        self.assertEqual(self.candidate()["result"], "passed")
        # Without names: the former permit, the accepted bundle only.
        self.assertEqual(self.admitted()["closures"] if "closures" in self.admitted() else {}, {})

    def test_grant_refuses_unknown_names_and_a_busy_pipeline_without_writing(self):'''),
        (r'''        self.assertIn("does not admit", status[CANDIDATE]["admission"])
        self.admitted([CANDIDATE])
        self.assertTrue(all(item["admitted"] for item in self.runner.status()["closures"].values()))''', r'''        self.assertIn("does not admit", status[CANDIDATE]["admission"])
        self.admitted([CANDIDATE])
        status = self.runner.status()["closures"]
        self.assertEqual([status[name]["admitted"] for name in status], [False, True])
        self.assertIn("does not admit closure 'accepted'", status[DEFAULT_CLOSURE]["admission"])
        self.admitted([DEFAULT_CLOSURE, CANDIDATE])
        self.assertTrue(all(item["admitted"] for item in self.runner.status()["closures"].values()))'''),
        (r'''        self.assertEqual((code, answer["closures"]), (0, [DEFAULT_CLOSURE, CANDIDATE]))''',
         r'''        self.assertEqual((code, answer["closures"]), (0, [CANDIDATE]))'''),
        (r'''        self.assertNotIn("configHash", json.loads(self.permit.read_text(encoding="utf-8")))
        code, answer = cli("check", str(self.source), "--phase", "syntax", "--closure", CANDIDATE)''', r'''        self.assertNotIn("configHash", json.loads(self.permit.read_text(encoding="utf-8")))
        code, answer = cli("check", str(self.source), "--phase", "syntax")
        self.assertEqual((code, answer["execution"]), (1, "unavailable"))
        self.assertIn("does not admit closure 'accepted'", answer["message"])
        code, answer = cli("check", str(self.source), "--phase", "syntax", "--closure", CANDIDATE)'''),
        (r'''        code, answer = cli("status")
        self.assertEqual((code, answer["closures"][CANDIDATE]["admitted"]), (0, True))''', r'''        code, answer = cli("status")
        self.assertEqual((code, [answer["closures"][name]["admitted"] for name in answer["closures"]]), (0, [False, True]))'''),
    ])
    print("scope patch applied")


if __name__ == "__main__":
    main()
