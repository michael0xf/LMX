"""Build RESULTS-FIFTH-FLOAT-1.md from the cases table and the run tables of this folder (haiku, 23 Dec 2026).

The native value is the verdict. The reference column is a hand check written from the common-type rule of the book
(LMX_semantics :607: a free numeral takes the float type beside a float operand). The agreement is recomputed here
from cases.tsv, so a corrected reference needs no new run."""
import glob
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "a707d4970"


def read_rows(path):
    with io.open(path, encoding="utf-8") as f:
        next(f)
        return [line.rstrip("\n").split("\t") for line in f]


cases = read_rows(os.path.join(HERE, "cases.tsv"))
ref = {c[0]: c[4] for c in cases}
runs = {}
for path in sorted(glob.glob(os.path.join(HERE, "results", "floats-%s-*.tsv" % COMMIT))):
    for row in read_rows(path):
        prog, status, trans, value, check, detail = (row + [""] * 6)[:6]
        runs[prog] = dict(status=status, trans=trans, value=value, detail=detail)
assert len(runs) == len(cases) == 49, (len(runs), len(cases))
for cid, r in runs.items():
    if r["status"] == "ran":
        r["check"] = "same as reference" if r["value"] == ref[cid] else "DIFFERS from reference %s" % ref[cid]

ran = [c for c in cases if runs[c[0]]["status"] == "ran"]
refused = [c for c in cases if runs[c[0]]["status"] == "refused"]
crashed = [c for c in cases if runs[c[0]]["status"].startswith("CRASH")]
differs = [c for c in ran if runs[c[0]]["check"].startswith("DIFFERS")]
agree = [c for c in ran if runs[c[0]]["check"].startswith("same")]
assert len(ran) + len(refused) + len(crashed) == 49

out = []
out.append("# FIFTH-FLOAT-1: нативная сторона вещественных и bool-случаев\n")
out.append("Запрос: fifth, FIFTH-FLOAT-1 (haiku, 23 декабря 2026). Нативный продукт переводит и запускает каждый случай "
           "отдельной программой (`programs/F01.lm2` … `F49.lm2`). Программа печатает строку `value N`: N — целое от "
           "результата, умноженного до `(cast: (int) …)`, чтобы была видна точность. **Значение — от нативного продукта.** "
           "Столбец «опорный» — ручной расчёт по правилу общего типа книги (`LMX_semantics` :607): свободный числовой "
           "литерал берёт `float` рядом с `float`-операндом.\n")
out.append("Инструмент: коммит `%s` (один на обе половины). Драйвер: `run_float_set.py`. Набор случаев: `cases.tsv`. "
           "Сырые строки: `results/floats-%s-0-25.tsv`, `results/floats-%s-25-49.tsv`.\n" % (COMMIT, COMMIT, COMMIT))
out.append("## Итого\n")
out.append("- Всего случаев: 49.")
out.append("- Переведены и запущены, значение получено: %d; совпало с опорным расчётом: %d; расходится: %d."
           % (len(ran), len(agree), len(differs)))
out.append("- Отказ по имени (переводу не дано): %d — %s." % (len(refused), ", ".join(c[0] for c in refused)))
out.append("- Авария транслятора (код выхода 139, «Segmentation fault»): %d — %s; это не отказ."
           % (len(crashed), ", ".join(c[0] for c in crashed)))
out.append("")
out.append("## Таблица всех 49 случаев\n")
out.append("| id | случай | нативный результат | опорный | совпало |")
out.append("|---|---|---|---|---|")
for cid, title, source, printed, opp in cases:
    r = runs[cid]
    if r["status"] == "ran":
        res = r["value"]
        same = "да" if r["check"].startswith("same") else "**нет**"
    elif r["status"] == "refused":
        res, same = "отказ по имени (см. ниже)", "—"
    else:
        res, same = "авария транслятора (см. ниже)", "—"
    out.append("| %s | %s | %s | %s | %s |" % (cid, title.replace("|", "/"), res, opp, same))
out.append("")
out.append("## Опорный расчёт поправлен по правилу общего типа\n")
out.append("Пять случаев (F02, F06, F14, F24, F40) сначала расходились с опорным расчётом: я считал произведение `float` "
           "с вещественным литералом в `double`, как в C. По правилу общего типа LMX (`LMX_semantics` :607) свободный "
           "числовой литерал без собственного типа берёт `float` рядом с `float`-операндом, поэтому произведение "
           "округляется до `float`: `0.1` (float) × `1e9` даёт `100000000`. Нативный продукт был прав с самого начала; "
           "опорный расчёт я исправил. Опус подтвердил: ядро верно, опорный расчёт неверен.\n")
out.append("Зонды, которые это подтверждают:")
out.append("- F46 (`(cast: (double) x)` перед умножением) → `100000001`: операция в `double`;")
out.append("- F47 (`double`-место вместо литерала) → `100000001`: операция в `double`;")
out.append("- F05 (`y :double x` из `float`, затем умножение на литерал) → `100000001`: операнд уже `double`.")
out.append("")
out.append("Интерпретатор должен делать так же, как нативный продукт (указание Опуса).\n")
out.append("## Отказ по имени (дословно)\n")
for c in refused:
    out.append("- **%s** (`x :ldouble 0.1`, `y :double x`): `%s`" % (c[0], runs[c[0]]["detail"]))
out.append("")
out.append("Это дыра нашей таблицы преобразований (в `kernel/conversion_table.lm2` нет строки `ldouble` → `double`), "
           "а не правило языка. Опус поручил дополнить таблицу арифметических типов: отдельная задача Haiku после S-D3-1.\n")
out.append("## Аварии транслятора (не отказы)\n")
out.append("- **F48** (`x :double 1.0 / 3.0`) и **F13** (`x :double 1.0 / 3.0 * 3.0`): `translation exit 139` "
           "(«Segmentation fault» в `run_family.sh`) за 11 с.")
out.append("- Контроль: F12 (`x :double 7.0 / 2.0`) переводится и даёт `35`; F49 (`1.0 * 3.0 * 3.0`) даёт `9000000`.")
out.append("")
out.append("Опус (ruling): частное без точной записи — тот же корень, что у длинной числовой записи mac (запись без точной "
           "формы читается как число). Передано mac; здесь не правится.\n")
out.append("## Значения без отказа, законность которых проверить по книге\n")
out.append("- F34 (`b :bool 1`) и F37 (`b :bool 0.0`): число пишется в `bool`; нативный продукт принимает, значения "
           "совпадают с опорными (0 и 0).")
out.append("- F35 (`i :int b`) и F36 (`i :int b + 1`): `bool` в `int` и в арифметике; значения 1 и 2.")
out.append("Законность этих переходов по таблице преобразований я не сверял.\n")
out.append("## Что не проверено\n")
out.append("- Опорный столбец — ручной расчёт. При расхождении решает нативный продукт и правило книги, а не опорный столбец.")
out.append("- `ldouble` переводится только в тождественных формах (F04, F43, F45); переход `ldouble` → `double` отказан (F44).")
out.append("- Значения читаются через `(cast: (int) …)`, а не напрямую; точность видна через умножение до cast.")

path = os.path.join(HERE, "RESULTS-FIFTH-FLOAT-1.md")
with io.open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("written", path, "| ran", len(ran), "agree", len(agree), "differs", len(differs),
      "refused", len(refused), "crashed", len(crashed))
