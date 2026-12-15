"""Refresh notes.md of the lmx-dev package after the exact-scope permit change (313)."""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "notes.md"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:70]))
        text = text.replace(old, new)

    rep("`-LEGACY-PERMIT-BOUNDARY-…-311`, `-EXACT-ARGV0-…-312`. Итоговые пути — `tools/lmx_dev`.",
        "`-LEGACY-PERMIT-BOUNDARY-…-311`, `-EXACT-ARGV0-…-312`, `-PERMIT-EXACT-LIST-…-313`. Итоговые пути — `tools/lmx_dev`.")
    rep("| `tools/lmx_dev/__main__.py` | `cac0795a4ba73572…` | `38339c4fb344539fcc49d34e16678e1afedff2aaef014685faba3f66a5462750` |",
        "| `tools/lmx_dev/__main__.py` | `cac0795a4ba73572…` | `2014581ec29017bb33b1b0e377d5b1d7132d300f7940fbcb77a9f486fac4b2ed` |")
    rep("| `tools/lmx_dev/tests/test_closures.py` | новый | `daafef765d6aaa0fd658be908e1c6002ba6aaf68ffb502126e7901d0c517ed78` |",
        "| `tools/lmx_dev/tests/test_closures.py` | новый | `af9aaae24f75e643112bebcd86000ecd48550f4a46e7e0291de620556bd939c5` |")
    rep("| `tools/lmx_dev/USAGE.md` | `c62772d3f045ba01…` | `1296cf1098f7220bb1a66fa7e481214daca13f37c230f0f7607fe12ca69aa204` |",
        "| `tools/lmx_dev/USAGE.md` | `c62772d3f045ba01…` | `bf20330a9404182b4d452a7d671f1a4c3f50513ffff598e0a8a50a58f37ad4d4` |")
    rep("| `tools/lmx_dev/README.md` | `17abfcd233eae8fb…` | `b3659c4189cfed2a3845c841ab2ee7411bc3a15c88afc52bebe49e4106fe06e5` |",
        "| `tools/lmx_dev/README.md` | `17abfcd233eae8fb…` | `b070d050eb6caaf3b36bf8cc3c93d3bcc88458c5e8662fa052be098189d2e4d6` |")
    rep("`files.tsv` — `16fee550055bac4a6286547214cbc19a1bbf4210643aa9a626ff00deed037270`; `apply.py` — тот же guarded-скрипт",
        "`files.tsv` — `c4e6357ea4142e59c6a6e835d21f863f582361876d0979b20f4ad142f33ec310`; `apply.py` — тот же guarded-скрипт")
    rep('''2. Открыть окно с именем: `entry.py permit --seconds 300 --reason "…" --closure return-at-graph05`
   (без `--closure` — прежний permit, только `accepted`).''', '''2. Открыть окно. Permit с `--closure` допускает **ровно** перечисленные имена:
   - только кандидат: `entry.py permit --seconds 300 --reason "…" --closure return-at-graph05`
     (проверка без `closure`, то есть принятый комплект, в этом окне закрыта);
   - оба, каждый назван явно: `… permit --seconds 300 --reason "…" --closure accepted --closure return-at-graph05`;
   - без `--closure` — прежний permit, только `accepted`, прежней формы.''')
    rep("- Permit с именами (scoped): `{expires, reason, scopedConfigHash, closures, effectiveHashes}`, без `configHash`.\n  Прежний runner не находит привязки и держит окно закрытым (311). Permit без имён — прежней формы.",
        "- Permit с именами (scoped): `{expires, reason, scopedConfigHash, closures, effectiveHashes}`, без `configHash`;\n  допускает ровно перечисленные имена, `accepted` — только если назван явно (313). Прежний runner не находит\n  привязки и держит окно закрытым (311). Permit без имён — прежней формы.")
    rep("26 tests OK (три подряд прогона; последний — `evidence/unit-tests-last-run.log`). Прежние 11 не менялись.\nНовые 15 (`test_closures.py`, только fixture-процессы):",
        "27 tests OK (два подряд прогона после последней правки; последний — `evidence/unit-tests-last-run.log`).\nПрежние 11 не менялись. Новые 16 (`test_closures.py`, только fixture-процессы):")
    rep("| scoped permit не принимается прежним gate (прямой предикат) | `test_permit_is_scoped_and_an_older_runner_does_not_accept_it` |",
        "| scoped permit не принимается прежним gate (прямой предикат) | `test_permit_is_scoped_and_an_older_runner_does_not_accept_it` |\n| permit только для кандидата: принятый комплект не запускается ни одним маршрутом (check без closure, явный `accepted`, bootstrap); оба — только когда оба названы | `test_an_explicit_permit_admits_exactly_its_names_and_not_the_default` |")
    rep("проход «already applied»; на применённом дереве 26 tests OK.", "проход «already applied»; на применённом дереве 27 tests OK.")
    rep("- 312: буквальная проверка `argv[0] == graph/fe`; scope манифеста — ровно `stage/src`; ссылка или junction в\n  дереве — отказ.",
        "- 312: буквальная проверка `argv[0] == graph/fe`; scope манифеста — ровно `stage/src`; ссылка или junction в\n  дереве — отказ.\n- 313: permit с `--closure` допускает ровно переданные имена; `accepted` — только явно (`--closure accepted`).")
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("notes refreshed")


if __name__ == "__main__":
    main()
