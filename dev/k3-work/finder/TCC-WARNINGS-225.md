# Предупреждения TinyCC в прогоне таблицы 225

Для opus, только чтение. Данные: WSL `/tmp/k3-coder-fast-j225d/generations/acceptance`, снимок 27 декабря 00:10: 1866 папок случаев с `tool.out`, `compile.out` есть в 1620 (пустой у зелёных случаев, которые не собирались). Таблица строк: [TCC-WARNINGS-225.tsv](TCC-WARNINGS-225.tsv).

## 1. Виды предупреждений

**TinyCC: предупреждений нет.** В `compile.out` ни одного «warning» и ни одного «incompatible» по всем папкам. Два непустых `compile.out` содержат ошибки, а не предупреждения, и обе ожидаются таблицей (`cc:refused`):
- `layout_scalar_wrong`: `error: invalid array size`, `product/lmx.c:3315`;
- `implicit_declaration`: `error: implicit declaration of function 'lmx_undeclared_probe'`, `product/lmx.c:161238`.

Сборка идёт с `-Werror` (`seed/linux/lmx.build`), поэтому предупреждение TinyCC печаталось бы как строка `error:` и валило сборку. Таких строк нет. Не проверено: как именно эта сборка TinyCC обрабатывает предупреждение «incompatible pointer type». Без запуска это не выяснить.

**Переводчик LMX (строки `warning:` в `tool.out`, не TinyCC): два вида, 28 строк в 22 случаях.**
- **P1, указатель:** «a number that is no literal comes to a pointer place and is taken as an address» — 13 строк в 7 случаях; 6 `PASS`, `yield_frame` отказан (exit 15).
- **A1/A2, массив:** «an Array whose length is known only when the program runs goes into a place of N elements» — 15 строк в 15 случаях, все `PASS`; из них 9 для места в 2 элемента и 6 для места в 3.

## 2. Примеры (строка LMX; строки C не сохранены)

Зелёные случаи стирают свой C (`drop_green`), поэтому строк C нет ни для одного случая с предупреждением. Строки LMX взяты из `join225/lmx-dev/kernel-3/tests` по имени случая и проверены чтением.

- **P1:** `adm_assign:6` `p := n` (число в указатель, `p :@int 0` на строке 5); `cast_places:53` `p :@int a` с чтением `p@` на строке 54; `routed_places:16` `p := a`.
- **A1 (место в 2):** `array_dynamic_fits:10` `target := source` (примечание случая: «one warning», ожидаемо); `leap_hidden:13` `target := source`; `leap_nested` той же формы.
- **A2 (место в 3):** `group_run_length:10` `(a c n) := (a u 6)`; `array_group_fixed` (примечание: «`c :[3]int (a)` is `c :[3]int a`»); `array_run_length_short` (примечание: «a source known short only at run time: the run ends, named»).

## 3. Случаи с указателем: вероятный сбой

Ни один из 7 случаев P1 не упал в этом прогоне.
- `adm_assign`, `adm_size_t`, `adm_slip`, `adm_var_warn` (`PASS`): число уходит в указательное место, но через указатель не читается (`p@` нет). Примечания таблицы говорят «admitted»: это проверка допуска, не ошибка. Сбоя нет, пока адрес не разыменован.
- `cast_places` (`PASS`, ожидание 0): адрес получен приведением `(cast: (size_t) @x)`, `p@` читается на строках 54 и 57. Значение — настоящий адрес, предупреждение о том, что число стало адресом, верно по смыслу, но безопасно.
- `routed_places` (`PASS`): адрес проходит через `size_t` (`a :size_t (cast: (size_t) p)`) и читается `p@` на строке 17. Тоже настоящий адрес.
- `yield_frame` (`REFUSED`, exit 15): предупреждение на `me :@KernelLmx Thread\ref_lmx\current()`, строка 20. Переводчик отказал до C, поэтому программа не запускалась.

Вывод: вероятного сбоя от предупреждений о указателе в этом прогоне нет. Риск есть там, где число, не являющееся адресом, разыменовано; в шести зелёных случаях такого нет.

## 4. Оговорки
- Строка `sys.fromLmx("…")`, о которой пишет Opus, в этих папках и в тестах `join225` не найдена: в `tests` нет `fromLmx("`, в таблице две строки с `fromLmx`, обе без литерала. Возможно, случай был в другом прогоне или в незаписанном C.
- Прогон не закончен: 1866 из 2358 по снимку, остальное ещё идёт.
- Строки P1 и A1/A2 взяты из исходников `join225`, не из копии, которую запускала приёмка (в папках случаев исходников нет).
