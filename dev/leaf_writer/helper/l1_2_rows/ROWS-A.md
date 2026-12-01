# L1.2 (lw12g vs pwc02): разбор 12 строк helper — OPUS-HELPER-L1-2-ROWS-20261130-02

helper, 30 ноября 2026. Сравнение чеков `build2/opus-lw/lw12g/` с `build2/opus-pw/pwc02/`; программы
и ожидания — `selfbuild/tests/graph/`. Предсказания — `dev/leaf_writer/opus/l1/OUTCOMES-L1-2.md`.
Чтение только; сборок и прогонов нет. Счёт: **A 1 / B 8 / C 3**.

## 1. literal_typed_spellings (graph-part2) — класс A

Литералы строк печатаются каноническим текстом без суффикса — ровно предсказание OUTCOMES
(«печать канонического текста без суффикса — ожидание закрепляет написанную форму, строка уходит
в перевод тестов»). Статус interp FAIL против `.expected` — закреплённая написанная форма.

Доказательство (diff interp.log, pwc02 → lw12g):

```text
<     unsigned: a 3U          >     unsigned: a 3
<     ulong: b 5UL            >     ulong: b 5
<     llong: c 3000000000LL   >     llong: c 3000000000
<     ullong: d 18446744073709551615ULL  >  ullong: d 18446744073709551615
<     unsigned: e 4294967295U >     unsigned: e 4294967295
```

Пути: build2/opus-pw/pwc02/graph-part2/graph-rows/literal_typed_spellings/interp.log,
build2/opus-lw/lw12g/graph-part2/graph-rows/literal_typed_spellings/interp.log; вердикты:
pwc02 interp=PASS ok dd20341d8c8ca4cf → lw12g interp=FAIL ok a6922221b58111d9.

## 2. cdoor_declarations (graph-part1) — класс B

interp побайтно равен базе (ok, caaa791a2be1fe12 оба); native и forced отказали.

Первая строка ошибки (native/emit.log и forced/emit.log): `FAIL [exit] the launch's exit code is
the expected one: R0's exit letter, or its success` — `l2_eternal_driver: exit 5, expected 0`,
последняя строка `graph: emit answered 5`.

Причина: выпущенный образ/нативное снижение не знает запись листа — эмиттер отвечает 5 (места
эмиттера, часть 6, ещё не проводят вид 10).

## 3. formal_declarations (graph-part2) — класс B

interp побайтно равен базе (ok, 77067bbc4e55301e оба; печать `T: x` в интерпретаторе не
наблюдается — программа не печатает эти объявления). native/forced отказали.

Первая строка ошибки: как в п.2 — `graph: emit answered 5` (native/emit.log, forced/emit.log).

Причина: эмиттер отвечает 5 на запись листа без значения.

## 4. formal_quoted_node_refused (graph-part1) — класс B

interp побайтно равен базе (ans5, PASS, 03796624c1d8023e оба — отказ строки и в базе).
native/forced отказали.

Первая строка ошибки: `graph: emit answered 5` (native/emit.log, forced/emit.log; до неё
`FAIL [exit]… exit 5, expected 0`).

Причина: эмиттер отвечает 5; отказ interp не менялся.

## 5. checks_data_read_not_reference (graph-part1) — класс B

interp побайтно равен базе (ans2, PASS, 22ac832b83fa9dfd оба). native/forced отказали на
КОМПИЛЯЦИИ C.

Первая строка ошибки (native/CC.log:179): `p.c:396:28: error: invalid type argument of '->'
(have 'LmxScalarLiteral')`.

Причина: выпущенный C-код разыменует значение как `LmxScalarLiteral` — снижение чтения листа
(`char` с целым литералом) порождает неверный тип указателя.

## 6. receiving_names (graph-part2) — класс B

interp побайтно равен базе (ok, 02944d479552b41e оба; interp FAIL был и в pwc02 — строка
отказывала и в базе). native/forced отказали на компиляции C.

Первая строка ошибки (native/CC.log): `p.c:1017:29: error: invalid type argument of '->'
(have 'LmxScalarLiteral')`.

Причина: та же — снижение листа `char` порождает неверное разыменование `LmxScalarLiteral`;
`c.uint8_t` — прежний путь до L1.3.

## 7. c6_call_result_type (graph-part1) — класс B

interp побайтно равен базе (ok, PASS, f10b11628e0ca682 оба). native/forced отказали.

Первая строка ошибки: `graph: emit answered 5` (native/emit.log, forced/emit.log).

Причина: u8-результат вызова — запись листа; эмиттер отвечает 5.

## 8. c6_decl_folded (graph-part2) — класс B

interp побайтно равен базе (ans4, PASS, 6ce487e6863e9334 оба). native/forced отказали.

Первая строка ошибки: `graph: emit answered 5` (native/emit.log, forced/emit.log).

Причина: свёрнутое объявление u8 — запись листа; эмиттер отвечает 5.

## 9. c6_fncall_result (graph-part2) — класс B

interp побайтно равен базе (ans3, FAIL и в базе, 944d6fd196dab566 оба). native/forced отказали.

Первая строка ошибки: `graph: emit answered 5` (native/emit.log, forced/emit.log).

Причина: результат fncall u8 — запись листа; эмиттер отвечает 5.

## 10. c6_expr_type_selects (graph-part1) — класс C

Ответ interp изменился так, как OUTCOMES не предсказывает: там для u8-строк — «лист без
значения u8; где программа читает число — отказ (нет значения)», а наблюдаемый отказ — не чтение
числа, а выбор из двух пар: формал u8, допускающий примитив (L1.2), больше не снимает пару
`f(u8: a)` до вычисления, обе пары допущены — выбор отвечает 3 (неоднозначность) до вычисления.
Подополагающее изменение допуска следует из правила листа, но в OUTCOMES не предсказано.

Наблюдаемое (diff interp.log, pwc02 → lw12g):

```text
<         int: seen 1        >         int: seen 0
<         int: r 4           >         int: r 0
                             >  FAIL [exit] the launch's exit code is the expected one…
                             >  l2_eternal_driver: exit 3, expected 0
```

Ожидаемое (`.expected`, выполнялось в pwc02): `int: seen 1`, `int: r 4` (зелёная строка —
инт-пара). Вердикты: pwc02 interp=PASS ok 8ac7633c8474c5ab → lw12g interp=FAIL ans3
875d7fa047801789. Место отказа: interp.log, `l2_eternal_driver: exit 3` (выбор до вычисления).

## 11. select_operator_long (graph-part1) — класс C

Ответ (ans4) не изменился, но наблюдаемый вывод изменился непредсказанно: фактический
примитив теперь допускается листовым формалом `long`, пара больше не снимается до вычисления,
`tick` выполняется.

Наблюдаемое (diff interp.log, pwc02 → lw12g): `int: seen 0` → `int: seen 1` (tick +1).
Ожидаемое по пину (`.expected`, pwc02): `int: seen 0` — «сегодняшний допуск не наполняет формал
long, tick не бежит». Вердикты: pwc02 interp=PASS ans4 93bcd2c01a9a7b4f → lw12g interp=FAIL
ans4 26059511f66b7cfc. Место отказа: отказ 4 остаётся (приём в long — таблицы конвертации нет,
L1.4); изменение — факт выполнения tick до отказа, в OUTCOMES не предсказано. Шапка самой
программы отмечает: пин держится на сегодняшнем допуске (fable Р129), норма выводится заново
на шаге 21.8 (a) — строка уходит в перевод тестов вместе с 21.8.

## 12. sc_result_scalar_size_t (graph-part1) — класс C

Значение size_t теряется при возврате/приёме: OUTCOMES предсказывает «лист size_t; копия —
новая запись того же описания» (значение сохраняется), наблюдаемое — ноль и отказ 4.
(Предсказанная сторона тоже есть: суффиксы `0U`/`3000000000U` сняты — каноническая печать.)

Наблюдаемое (diff interp.log, pwc02 → lw12g):

```text
< size_t: r 0U              > size_t: r 0
<     size_t: n 3000000000U >     size_t: n 3000000000
< size_t: r 3000000000U     > size_t: r 0
```

Ожидаемое (`.expected`, pwc02): `size_t: r 3000000000` (канонически; в базе `3000000000U`).
Вердикты: pwc02 interp=PASS ok 371c90cb6a3b89ff → lw12g interp=FAIL ans4 9310044c67262dfa.
Место отказа: interp.log, `node\r := D\C()` — `graph: run answered 4` (конец лога); значение
n = 3000000000 в записи листа не доходит до приёмки r.
