"""Build RESULTS-FIFTH-FLOAT-1.md from the cases table and the run tables of this folder (haiku, 23 Dec 2026).

The native value is the verdict. The python reference is a check in C semantics only (float32 rounding by struct)."""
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
runs = {}
for path in sorted(glob.glob(os.path.join(HERE, "results", "floats-%s-*.tsv" % COMMIT))):
    for row in read_rows(path):
        prog, status, trans, value, check, detail = (row + [""] * 6)[:6]
        runs[prog] = dict(status=status, trans=trans, value=value, check=check, detail=detail)
assert len(runs) == len(cases) == 49, (len(runs), len(cases))

ran = [c for c in cases if runs[c[0]]["status"] == "ran"]
refused = [c for c in cases if runs[c[0]]["status"] == "refused"]
crashed = [c for c in cases if runs[c[0]]["status"].startswith("CRASH")]
differs = [c for c in ran if runs[c[0]]["check"].startswith("DIFFERS")]
agree = [c for c in ran if runs[c[0]]["check"].startswith("same")]
assert len(ran) + len(refused) + len(crashed) == 49

out = []
out.append("# FIFTH-FLOAT-1: нативная сторона вещественных и bool-случаев\n")
out.append("Запрос: fifth, FIFTH-FLOAT-1 (haiku, 23 декабря 2026). Нативный продукт переводит и запускает каждый "
           "случай отдельной программой (`programs/F01.lm2` … `F49.lm2`). Программа печатает строку `value N`: N — целое "
           "от результата, умножённого до `(cast: (int) …)`, чтобы была видна точность. **Значение — от нативного "
           "продукта.** Столбец «опорный» — только сверка, он посчитан в C-семантике (округление float эмулировано через `struct`).\n")
out.append("Инструмент: коммит `%s` (один на обе половины). Драйвер: `run_float_set.py`. Набор случаев: `cases.tsv`. "
           "Сырые строки: `results/floats-%s-0-25.tsv`, `results/floats-%s-25-49.tsv`.\n" % (COMMIT, COMMIT, COMMIT))
out.append("## Итого\n")
out.append("- Всего случаев: 49.")
out.append("- Переведены и запущены, значение получено: %d." % len(ran))
out.append("  - значение совпало с опорным расчётом: %d;" % len(agree))
out.append("  - расходится с опорным расчётом (объяснено ниже): %d — %s." % (len(differs), ", ".join(c[0] for c in differs)))
out.append("- Отказ по имени (переводу не дано): %d — %s." % (len(refused), ", ".join(c[0] for c in refused)))
out.append("- Авария транслятора (код выхода 139, «Segmentation fault»): %d — %s; это не отказ." % (
    len(crashed), ", ".join(c[0] for c in crashed)))
out.append("")
out.append("## Таблица всех 49 случаев\n")
out.append("| id | случай | нативный результат | опорный | совпало |")
out.append("|---|---|---|---|---|")
for cid, title, source, printed, ref in cases:
    r = runs[cid]
    if r["status"] == "ran":
        res = r["value"]
        same = "да" if r["check"].startswith("same") else "**нет**"
        opp = ref
    elif r["status"] == "refused":
        res, same, opp = "отказ по имени (см. ниже)", "—", ref
    else:
        res, same, opp = "авария транслятора (см. ниже)", "—", ref
    out.append("| %s | %s | %s | %s | %s |" % (cid, title.replace("|", "/"), res, opp, same))
out.append("")
out.append("## Расхождения с опорным расчётом\n")
out.append("Пять случаев: F02, F06, F14, F24, F40. Во всех пяти произведение `float`-места с вещественным литералом "
           "(`* 1000000000.0`) округляется до `float`: `0.1` как `float` умножается на `1e9` и даёт `100000000` вместо "
           "`100000001`. В C-семантике произведение `float` на `double` считается в `double`.\n")
out.append("Зонды подтверждают механизм:")
out.append("- F46: тот же `float`-случай, но через `(cast: (double) x)` → `100000001` (совпадает с опорным);")
out.append("- F47: `float`-место × `double`-место (1e9 записано местом, а не литералом) → `100000001` (совпадает).")
out.append("")
out.append("Наблюдение: при умножении `float`-места на вещественный литерал нативный продукт округляет результат до "
           "`float`; с `double`-местом — нет. F14 (`x :float 0.1 + 0.2`) даёт `300000000` вместо `300000011` по той же "
           "причине: сумма уже округлена до `float`. F05 (`y :double x` из `float`) даёт `100000001`, как опорный: "
           "`double`-место умножается в `double`. Закон, по которому литерал принимает точность `float`, я не сверяла "
           "с книгой: решение за автором и Опусом.\n")
out.append("## Отказ по имени (дословно)\n")
for c in refused:
    out.append("- **%s** (%s): `%s`" % (c[0], c[1], runs[c[0]]["detail"]))
out.append("")
out.append("F44: `x :ldouble 0.1`, `y :double x`. В таблице преобразований нет строки `ldouble` → `double`.\n")
out.append("## Аварии транслятора (не отказы)\n")
for c in crashed:
    out.append("- **%s** (`%s`): %s." % (c[0], c[1], runs[c[0]]["status"]))
out.append("")
out.append("F48 (`x :double 1.0 / 3.0`) падает сам по себе; F13 (`x :double 1.0 / 3.0 * 3.0`) падает по той же причине. "
           "Контроль: F12 (`x :double 7.0 / 2.0`, точное частное) переводится и даёт `35`; F49 (`1.0 * 3.0 * 3.0`) даёт "
           "`9000000`. Причина не выделена. Гипотеза, не проверена: авария связана с частным, которое не конечно в двоичной "
           "записи (1/3).\n")
out.append("## Значения, принятые без отказа, которые стоит проверить законом\n")
out.append("- F34 (`b :bool 1`) и F37 (`b :bool 0.0`): число пишется в `bool`; нативный продукт принимает, значения "
           "совпадают с опорными (0 и 0).")
out.append("- F35 (`i :int b`) и F36 (`i :int b + 1`): `bool` в `int` и в арифметике; значения 1 и 2.")
out.append("Законность этих переходов по таблице преобразований я не сверяла.\n")
out.append("## Что не проверено\n")
out.append("- Опорный столбец — C-семантика. Расхождение в пяти случаях означает расхождение с C, а не обязательно ошибку.")
out.append("- `ldouble` переводится только в тождественных формах (F04, F43, F45); переход `ldouble` → `double` отказан (F44).")
out.append("- Значения читаются через `(cast: (int) …)`, а не напрямую; точность видна через умножение до cast.")

path = os.path.join(HERE, "RESULTS-FIFTH-FLOAT-1.md")
with io.open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("written", path, "| ran", len(ran), "agree", len(agree), "differs", len(differs),
      "refused", len(refused), "crashed", len(crashed))
