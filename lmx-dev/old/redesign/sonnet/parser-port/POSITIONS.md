# Позиции для диагностик без структур рядом с графом (этап 2)

Заметка Sonnet по заданию Opus, 7 декабря 2026 года. Только отчёт, кода нет. Исходники прежней линии — замороженный
этап `493f3d277` ([FREEZE-FILES](../../haiku/stage-0/FREEZE-FILES.tsv)): `l2_frontend_types` — слой pf/sonnet,
`l2_frontend_context` — selfbuild, `l2_graph_tool`, `l2_graph_build`, `l2_graph_emit` — s5/sonnet, `lmx_graph_run` —
s5/helper.

## 1. Что требуют нормы

| № | Норма | Слова |
|---|---|---|
| 1 | [kernel-implementation §1a](../../../../docs/spec/kernel-implementation.en.md), таблица стадий | P0: «Preserve written Frames, groups, order, source positions, and lexical links»; после стадии остаются «The clean Lmx graph, typed records, ordinary address-to-name rows» |
| 2 | там же, абзац о закрытии уровней | «LF, CRLF, and standalone CR retain their original byte widths in diagnostics» |
| 3 | там же, §11, строка Parser closure | «comments/literals/Mix/pairs/EOF/source coordinates retain their contracts» |
| 4 | [грамматика §3](../../../../docs/spec/LMX_grammar.en.md#positions) | «P0 positions and spans refer to original bytes. For diagnostics, CRLF is one line break of width two bytes; LF and lone CR are breaks of width one byte»; координаты от 1:1 |
| 5 | грамматика §24, автомат P0 | «State S contains source position/span base, lexical mode, normalized level, form stack, and output insertion cursor» |
| 6 | [квадратный подпарсер](../../../../docs/spec/BRACKET_SUBPARSER.en.md), §3 и проверки | подпарсер возвращает «source span»; «A missing closer is an error with its source location»; недопустимую продукцию P0 отвергает «at its source location» |
| 7 | [семантика, Failure and uncertain outcome](../../../../docs/spec/LMX_semantics.en.md) | «Diagnostics report the real stage and location, not invented success» |
| 8 | семантика §15 | ошибка построения графа при трансляции, неверный граф или нарушенный инвариант — «a diagnostic of the corresponding stage», `catch` программы её не ловит |
| 9 | [PORT, решения 3 и 6](../../../../design/stage-2-parser/PORT.md) | дерева `LmP0*` нет; диагностика — «результат разбора (код, позиция, текст), а не содержимое графа» |
| 10 | автор, 7 декабря (там же, «Разделитель») | «Не нужна никакая таблица в арене […] вся логика заключена в графе. Вы опять заводите теневые структуры» |

Итого. Ошибка P0 несёт строку и колонку по байтам исходника. Следующая стадия обязана назвать своё настоящее место.
Позиции же стадию P0 не переживают: по строке 1 после неё остаются только граф, записи и строки имён.

Три места читать так, чтобы это не нарушать:

- Грамматика §2, §19, §22, §23: P0 строит «Mix nodes with source spans», Mix хранится «with its source span», P0
  «retains the complete group, its source positions», «its source span». Это свойства времени разбора; саму привязку
  метки Mix грамматика задаёт местом в структуре (§19: перед следующим полем своего уровня или в конце документа).
- `end: head` «checks its source position» ([грамматика 2.6.2](../../../../html/LMX_grammar.en.md)) — место в
  структуре (уровень и порядок), его граф хранит.
- [Квадратный подпарсер, §1](../../../../docs/spec/BRACKET_SUBPARSER.en.md): «The grouper receives the clean graph
  with spans and contexts». Группировщик работает и в интерпретаторе, на графах без текста, а хранить диапазоны негде.
  **Эти слова «with spans» нужно поправить или уточнить**; буквально они требуют таблицу рядом с графом.

## 2. Как прежняя линия находила место семантической ошибки

- Ошибка P0: `l2_graph_tool.lm2:289` — «P0 parse error %d at %zu:%zu: %s».
- Транслятор: `lm_compiler_error(path, source_node, msg)` (`l2_frontend_types.lm2:11`, печать `:49`) —
  «l2trans error: файл:строка:колонка: сообщение». Строка и колонка — из `source_node\span` узла дерева P0, которое
  транслятор держал в памяти; файл — поиском части программы, где лежит узел (`l2_frontend_context.lm2:10`). Вызовов
  `lm_compiler_error` в `l2_frontend_*` — 1065.
- Построитель графа: «graph: строка:колонка: …» из того же дерева (`l2_graph_build.lm2:432` и далее).
- Проверки по самому графу места уже не называли: «graph: a second declaration of the variable 'x' on one level»
  (`lmx_graph_run.lm2:1549`), «graph: call: refused at translation, answer 3: …» (`l2_graph_emit.lm2:1397`).

Перенос убирает дерево P0 (PORT, решение 3), поэтому у `source_node` преемника нет: перенесённые проверки должны
называть место иначе.

## 3. Два способа без структур рядом с графом

Общее для обоих. Свои ошибки P0 печатает сразу, со строкой и колонкой, как раньше. Проверка этапа 3 знает путь,
которым она дошла от корня документа (номера полей; имена — где у слота есть имя), и называет место этим путём.
Её собственный стек обхода и есть замена `source_node`.

Пример, файл `main.lm2`:

```lmx
Main:
    return: int
    run:
        int: count 0
        return: cuont
```

**A. Только путь.** Этап 3 печатает путь; к тексту никто не возвращается.

```
error: unknown name 'cuont' in Main\run, field 1, field 0
```

Ничего не нужно строить. Место ищет человек, считая поля, — в большом файле это тяжело.

**B. Путь, а строку находит тот же парсер.** Инструмент, который разбирал эти байты, после проверок отдаёт парсеру
пути отказов. Парсер читает те же байты ещё раз в черновую арену; когда его курсор вывода (строка 5 таблицы) доходит
до запрошенного пути, он отвечает диапазоном. Черновая арена освобождается.

```
main.lm2:5:17: error: unknown name 'cuont'
```

У графа без текста (письмо, построенный программой) остаётся вывод A.

Что нужно для B: у вызова разбора — необязательный список путей и ответ с диапазонами; один тот же разбор тех же
байтов даёт тот же граф (это и так требуется от `fromLmx`); этап 3 чистый граф не переписывает (kernel §11, Source
graph: «namespace processing preserves it»), поэтому путь по графу совпадает с путём по тексту. Второй разбор идёт
только при ошибках. Байты берутся из буфера, а не читаются из файла заново.

## 4. Выбор: B

Строка и колонка остаются, как у прежней линии, а в графе и рядом с ним ничего не появляется: координаты по-прежнему
знает только парсер и только пока читает. A входит в B как вывод для графа без текста.

Третьего способа — проверять во время разбора, пока позиции под рукой, — не предлагаю: это семантика внутри P0
(PORT, решение 5), и графам без текста он не даёт ничего.

Открытым остаётся только вид пути в сообщении: нормы его не задают.
