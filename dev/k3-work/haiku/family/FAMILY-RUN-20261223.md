# Прогон семейств матриц и их контролей (haiku, 23 декабря 2026)

Корень: `/tmp/k3-root-haiku-b7e65946e-080827`, снят из `HEAD` b7e65946e (`git archive`, 100 модулей ядра).
Инструмент: общий `/home/mtk/k3-tool/lmx`, коммит 3635e48b2. Скрипт: `family/run_family.sh`, по одной программе за раз, одно окно WSL.
Журнал прогона (scratch, не в репозитории): `family-run/six-0808.log`.

| файл | группа | перевод | прогон | расхождения |
|---|---|---|---|---|
| `tests/family/int_family.lm2` | IntFamily | exit 0, 12 с | exit 0 | нет |
| `tests/control/int_control.lm2` | IntFamily | exit 0, 10 с | exit 1 | `int_return_L 6` (контроль ждёт 7) |
| `tests/family/double_family.lm2` | DoubleFamily | REFUSED-15, 7 с | не запускалась | — |
| `tests/control/double_control.lm2` | DoubleFamily | REFUSED-15, 8 с | не запускалась | — |
| `tests/family/pointer_family.lm2` | PointerFamily | exit 0, 9 с | exit 0 | нет |
| `tests/control/pointer_control.lm2` | PointerFamily | exit 0, 10 с | exit 1 | `pointer_pread_V 6` (контроль ждёт 7) |

## Отказ double

Текст переводчика: `a form is not written yet: sign 112 in DoubleFamily\d056`.
Ячейка d056 — это `d.dpow|L`: `d :double 6.5 ** 2.0`. Пять ячеек dpow (L, V, I, F, C) в `gen_pointer_double.py` ждут значение 6.
Переводчик отверг программу целиком на первой такой ячейке. Остальные 105 ячеек double не проверены.

Расхождение таблиц: в `gen_cells.py` для int `pow` стоит `refused:15` (binary `**`, см. LMX_blog/q/current/power-numeric-contract-20261222.md), и генератор int исключил эти ячейки. В `gen_pointer_double.py` для double `dpow` стоит 6. Ожидаемые значения не менялись, ячейки не исключались.

Варианты для решения Опуса:
- (а) dpow в double записать как `refused:15`, как pow в int;
- (б) оставить 6 и ждать ответа по контракту степени;
- (в) диагностический прогон семьи double без пяти dpow-ячеек, отдельно от приёмки.

## Двойные числа без степени (решение Опуса, вариант а)

Корень: `/tmp/k3-root-haiku-6d6c412bb-082506`, снят из `HEAD` 6d6c412bb; инструмент 3635e48b2; одно окно WSL, по одной программе за раз.
Журнал (scratch): `family-run/double-0825.log`.

| файл | группа | перевод | прогон | расхождения |
|---|---|---|---|---|
| `tests/family/double_family.lm2` (105 ячеек) | DoubleFamily | exit 0, 12 с | exit 0 | нет |
| `tests/control/double_control.lm2` | DoubleFamily | exit 0, 13 с | exit 1 | `d_dvalue_L 6` (контроль ждёт 7) |
| `tests/single/double_dpow_L.lm2` | Cell | REFUSED-15, 9 с | не запускалась | `a form is not written yet: sign 112 in Cell\calc` (ожидалось refused:15) |

Из семьи исключены пять ячеек dpow (L, V, I, F, C) как строки `DBL_REFUSED` в `gen_pointer_double.py` (ожидание `refused:15`); генератор пишет их в `excluded`. Ожидаемые значения остальных ячеек не менялись.

## Восемь строк (решение Опуса: три семьи, три контроля, две одиночные строки)

Корни: `6d6c412bb-082506` (double, dpow), `8515ee497-083112` (pow); семьи int, pointer и их контроли — `b7e65946e-080827`; инструмент 3635e48b2 везде.

| файл | группа | перевод | прогон | расхождения |
|---|---|---|---|---|
| `tests/family/int_family.lm2` (163 ячейки) | IntFamily | exit 0, 12 с | exit 0 | нет |
| `tests/control/int_control.lm2` | IntFamily | exit 0, 10 с | exit 1 | `int_return_L 6` (контроль ждёт 7) |
| `tests/family/pointer_family.lm2` (38) | PointerFamily | exit 0, 9 с | exit 0 | нет |
| `tests/control/pointer_control.lm2` | PointerFamily | exit 0, 10 с | exit 1 | `pointer_pread_V 6` (контроль ждёт 7) |
| `tests/family/double_family.lm2` (105) | DoubleFamily | exit 0, 12 с | exit 0 | нет |
| `tests/control/double_control.lm2` | DoubleFamily | exit 0, 13 с | exit 1 | `d_dvalue_L 6` (контроль ждёт 7) |
| `tests/single/int_pow_L.lm2` | Cell | REFUSED-15, 7 с | не запускалась | `a form is not written yet: sign 0 in Cell\calc` (ожидалось refused:15) |
| `tests/single/double_dpow_L.lm2` | Cell | REFUSED-15, 9 с | не запускалась | `a form is not written yet: sign 112 in Cell\calc` (ожидалось refused:15) |

Итог: 306 ячеек семей (163 + 38 + 105) без расхождений; каждый контроль даёт ровно одну строку; обе одиночные строки отвергнуты переводчиком.
