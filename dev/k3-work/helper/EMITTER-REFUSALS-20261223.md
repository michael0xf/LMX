# Отказы эмиттера L1, по которым сейчас выходит 11 (список для Опуса, 23 декабря 2026)

Источник: `lmx-dev/kernel-3/kernel/l1_*.lm2` на `38aefbaf2`. Каждое сообщение ниже пишется в `refused_rule` и становится
диагностикой `errors`; инструмент отвечает кодом 11 (отказ программы). Категории даны по тексту сообщения. Того, что
обход пропускает такое место, я по каждому не проверял: это нужно сделать отдельным случаем на место.

## A. Форма не записана (кандидаты на код 15, а не 11)

Тексты этих сообщений сами говорят «не записано» или «нужна группировка P4». Если обход пропустил такую форму, это
отказ по незаписанной форме, а не по правилу языка.

| место | сообщение |
|---|---|
| l1_emit_decl.lm2:31 | a head that is no word (a group or a language Array) has no C header form (L1_spec section 20) — **случай B4** |
| l1_emit_decl.lm2:34 | a type has no C header spelling |
| l1_emit_expr.lm2:52 | a character, string, hexadecimal, octal or floating literal is not written in this slice |
| l1_emit_expr.lm2:55 | a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs |
| l1_emit_expr.lm2:58 | a dereference followed by a step, an index, a call or ++ needs the grouping of P4 (section 7l) |
| l1_emit_expr.lm2:61 | a leading \ starts from lexical scope (LMX_grammar.en.md:1110), which this writer does not write |
| l1_emit_expr.lm2:64 | a call of a dereferenced callee needs the grouping of P4 (section 7l) |
| l1_emit_expr.lm2:67 | a call of a call's result needs the grouping of P4 (section 7l) |
| l1_emit_expr.lm2:73 | an assignment is written only as the first operator of its stream, with one operand before it (section 7l) |
| l1_emit_expr.lm2:76 | the sys operations are not written in this slice (section 7l) |
| l1_emit_expr.lm2:79 | a cast TYPE that is not one system TYPE name is not written in this slice |
| l1_emit_expr.lm2:82 | a cast value that is a compound expression needs its tree from P4 (section 7l.2) |
| l1_emit_expr.lm2:100 | sys\c\callback needs the callback runtime of the bootstrap, which has no LMX description (section 7r) |
| l1_emit_fn.lm2:53 | a method of os: whose branches declare different signatures is not written yet |
| l1_emit_header.lm2:219 | a predef or external item is not written by the header unit yet |
| l1_emit_stmt.lm2:44 | a composite head is printed only as a square glued after a word ...; the occurrence form [N]f is not printed yet |
| l1_emit_stmt.lm2:50 | a dereference followed by a step or an index needs the grouping of P4 (section 7l) |
| l1_emit_stmt.lm2:53 | a call through a dereference is not printed yet |
| l1_receivers.lm2:29 | a system TYPE has no C spelling |

## B. Правило языка (код 11 верен, если обход этого правила не пропустил)

| место | сообщение |
|---|---|
| l1_emit_decl.lm2:37, 46, 49, 52, 55, 58 | a declaration / alias / function pointer / prototype / enumeration / enumerator has no name, part or value (шесть сообщений) |
| l1_emit_expr.lm2:70 | a call through a C place needs a function pointer type |
| l1_emit_fn.lm2:44, 47 | a unit holds a group with no name ...; a member of a unit group has no name |
| l1_emit_header.lm2:341, 364 | an enumeration / a struct or a function pointer has no name |
| l1_emit_stmt.lm2:47, 56, 59, 65, 68, 74, 80, 83 | a head is names joined ...; a statement is ...; a cell has no name; an assignment has no value; a block needs ...; a label needs one identifier; a jump target is not declared; no reconstructible lexical context |
| l1_headers.lm2:619, 657 | an os: branch that has no row in the table of targets; a declaration spells a type word that is no system TYPE and no type of the unit |
| l1_path.lm2:48, 57, 61 | a method is not under the root of its unit (три места) |
| l1_receivers.lm2:32 | a record has no name, or its name is a reserved word of C99 |
| l1_unit.lm2:51 | a unit that uses the thread-local places needs the method Platform\tls_block\current beside it |

## C. Память, предел и ввод-вывод: по смыслу не 11

Эти сообщения тоже выходят кодом 11. По смыслу «нет памяти» — код 3, «читать/писать импорт не удалось» — код 8 или 12.

| место | сообщение |
|---|---|
| l1_emit_header.lm2:30, 72, 189 | out of memory for a header unit / a header text (три места) |
| l1_emit_header.lm2:374, 383 | too many names emitted (предел) |
| l1_headers.lm2:810, 822, 825, 873 | cannot allocate / read / store import path (память и импорт) |
| l1_path.lm2:70 | out of memory for the path of a method |

## Что дальше

- Случай B4 уже в таблице (`b4_array_input_emitter`, ожидание `refused:15`).
- По списку A нужно решение: все они сейчас дают 11. Опус решает, какие из них получают код собственной вины (14), какие 15.
- По списку C: отказ памяти должен давать код 3; это отдельное решение, в этом шаге не делаю.
