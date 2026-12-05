# TRIPLE-QUOTES-INVENTORY — места с фиксированной длиной ограничителей и состояние проверок D-96 (CODER-HELPER-TRIPLE-QUOTES-INVENTORY-20261204-15)

helper, 4 декабря 2026. Собрано тремя рабочими агентами (workflow wf_6381846f-2d0); только чтение; кода нет; сборок нет. Активные копии — по sha256 против build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256.

## B1 — места с фиксированной длиной 3 / правилом «от четырёх» / сокращением серии

ЗАДАЧА B1 — места с фиксированной длиной ограничителя 3, правилом «от четырёх» или сокращением серии на один знак. Только факты, кода нет, сборок нет.

АКТИВНЫЕ КОПИИ (правило active-file, база build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256):
- selfbuild (HEAD-хэш совпал с записанным): C:/Nyasha_Planet/LMX/selfbuild/src/l2src/p0_text.lm2, l2_frontend_alloc.lm2, l1_backend_text.lm2, l1_backend_state_helpers.lm2 (также соседи l1_backend_emit.lm2, l2_frontend_intern.lm2, p0_own.lm2).
- Наложение dev/pointer_forms/sonnet/src (хэш совпал, позже совпадений нет): C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2, l2_frontend_helpers.lm2 (также l2_frontend_resolve/types/values/views.lm2).
- Наложение dev/pointer_forms/sonnet/s5: C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2, l2_frontend_core.lm2, l2_frontend_emit.lm2 (также l2_frontend_lower/graph.lm2).
- Константа потолка: C:/Nyasha_Planet/LMX/l1src/p0.h.lm1:39 — LM_P0_MAX_FENCE_LENGTH 80U.

ТАБЛИЦА ФАКТОВ (файл:строка | что предполагает | форма | вход)

ОБЩИЙ ПАРСЕР / ПОТОКОВЫЙ РАЗБОР
1. dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:723-726 (lm_p0_find_python_string_end) | закрывающая серия кавычек ТОЛЬКО ровно 3 (run_length = 3U); серия 4+ пропускается целиком, не закрывает | кавычки " и ' (тройные) | буферный (text + byte_count, самой функции правила неполного входа нет)
2. там же :716 | начало чтения тела со start + 3U — открывающий ограничитель ровно 3 | кавычки | буферный
3. там же :3377 (lm_p0_scan_python_string) | незакрытая тройная строка = диагностике 4; конец ищет find_python_string_end | кавычки | буферный
4. там же :1373-1375 (lm_p0_layout_scan_run, токен PYTHON) | правило «от четырёх»: при неполном входе решение откладывается, пока серия < 4 и не дошла до конца буфера; закрывает серия ровно 3 | кавычки | потоковый (record + ответ 3 «нужно больше», incomplete)
5. там же :1490 | класс кавычки (" или ') решается только когда пришли 3 байта (i + 2U >= byte_count → ждать) | кавычки | потоковый
6. там же :1506 и :1556 | после распознанной тройной строки индекс сдвигается ровно на 3 | кавычки | потоковый
7. там же :1431-1435 (токен FENCE, стадия OPENER) | серия ограничителя растёт, при > 80 токен отменяется | = и * | потоковый
8. там же :1441 | серия < 3 — не ограничитель | = и * | потоковый
9. там же :1476-1479 | закрывающая строка обязана иметь ТОТ ЖЕ счёт, что открыл (scan\fence_count передаётся в match_*_fence_line) | = и * | потоковый
10. там же :1495 | ограничитель блока начинается только с '=' или '*' в начале строки внутри { }-метки | = и * | потоковый
11. там же :1937-1943 (lm_p0_fence_scan_run) | серия > 80 = диагностике 23 «fence length exceeds 80 characters» | = (блочный текст) и * (raw-комментарий) | потоковый (record, ответ 3)
12. там же :1947 и :1967 | серия < 3 — строка не ограничитель | = и * | потоковый
13. там же :1996-1999 | закрывающий ограничитель сверяется с тем же счётом (тот же fence_count) | = и * | потоковый
14. там же :1976-1977, :2011-2012 | границы содержимого блока (MIX-содержимое) пишутся в content_start/content_end и попадают в событие BLOCK_STRING | = | потоковый
15. там же :6607-6611 (lm_p0_stream_fence_finish) | потоковый шаг блока идёт от записи состояния, ответ 3 держит фазу FENCE | = и * | потоковый
16. там же :876-879 (lm_p0_dash_fence_status) | серия '-' : < 3 → NONE (не уровень), > 80 → TOO_LONG | - (маркеры уровня) | буферный
17. там же :902-906 (lm_p0_validate_dash_fence_line) | диагностикам 25/26 предшествует тот же статус серии тире | - | буферный
18. там же :79-81 (lm_p0_trailer_role) и :5885 | валидная тире-линия (тот же статус) = DASH_CUTTER / событие DELIM | - | :79 буферный; :5885 потоковый
19. там же :914 (lm_p0_match_block_string_fence_line) | eq_count в [3, 80]; байт сразу за серией, равный '=', запрещён (серия точная, не «от 3 с хвостом»); остаток строки — только пробелы | = | буферный
20. там же :936 (lm_p0_match_raw_comment_fence_line) | star_count в [3, 80]; лишний '*' за серией запрещён; остаток — пробелы | * | буферный
21. там же :1179 (lm_p0_skip_fence_block_unchecked) | открывающая серия < 3 или > 80 — не блок; закрытие требует ту же длину (вызовы :1200, :1208 с тем же fence_count) | = и * | буферный
22. там же :2670-2672 (lm_p0_scan_quoted_atom_marks) | тройной атом: конец раньше start + 6U запрещён; метки читаются в теле start+3 .. end−3 (ровно 3+3) | кавычки | буферный

ПОТОКОВЫЙ СКАНЕР P0
23. dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2:294 (lm_p0_scan_compact_atom_piece) | одиночная ' читается как C-литерал только если НЕ стоит тройная серия (c.lm_p0_starts_python_string = 0) | кавычки | буферный срез (text + end_index)

ТЕКСТОВЫЕ ПРАВИЛА P0
24. selfbuild/src/l2src/p0_text.lm2:64-69 (lm_p0_starts_python_string) | открывающая серия ровно 3: кавычка 34/39 и два таких же байта; до конца буфера меньше 3 байтов — «не начинается» | кавычки | буферный

ФРОНТЕНД (декодирование)
25. dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:536-548 (lm_compiler_triple_fence_n) | фикс: первые три байта равны между собой (34/39), последние три равны им же, длина >= 6; возвращает ровно 3U | кавычки | буферный (атом LmP0Text)
26. там же :556-566 (lm_compiler_quoted) | простой "..."-атом отвергается, если length >= 6 и байты 1-2 тоже '"' (три кавычки в начале = тройная форма) | кавычки | буферный
27. там же :2560-2566 (lm_compiler_char_literal) | ровно 3 байта: 39 по краям — символьный литерал | кавычки ' | буферный
28. selfbuild/src/l2src/l2_frontend_alloc.lm2:71-74 (lm_compiler_decode_triple_body) | тело = длина − nfen − nfen, nfen взят из triple_fence_n (3) | кавычки | буферный
29. там же :83-88 | правило «от четырёх» + сокращение серии на один знак: серия кавычек в теле, при run >= 4U пишется run − 1U (emitn := run − 1U) | кавычки | буферный
30. там же :297-298 и :424-426 (lm_compiler_tok_text, lm_compiler_tok_tx) | декодирование тройного атома идёт через decode_triple_body | кавычки | буферный
31. dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:5429 | атом длиной >= 3 с 39 на обоих концах считается символьным литералом (минимум 3, не ровно) | кавычки ' | буферный
32. dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2:3331-3337 | ячейка таблицы: тройная форма распознаётся triple_q (фикс 3); комната = длина×4 + 3 (кавычки и экранирование) | кавычки | буферный

L1 (бэкенд)
33. selfbuild/src/l2src/l1_backend_text.lm2:633-641 (l1_python_triple_quote) | длина >= 6; байты 0-2 равны между собой и 34/39; последние три равны первому (фикс 3+3) | кавычки | буферный
34. там же :662-676 (l1_emit_triple_body) | правило «от четырёх» + сокращение серии на один знак: внутренняя серия кавычек печатается целиком, при run >= 4U печатается run − 1U | кавычки | буферный
35. там же :687-707 (l1_source_is_eq_fence) | '='-ограничитель в начале строки исходника: серия < 3U → не блок; после серии только пробелы/конец строки | = | буферный (весь файл исходника)
36. selfbuild/src/l2src/l1_backend_state_helpers.lm2:547, 563-565 (l1_atom_is_raw_string, l1_emit_atom_node) | тройное тело = data + 3U .. длина − 6U (ровно 3+3); блок-строка по eq-fence (:538) | кавычки, = | буферный

ЗАМЕТКИ ВНЕ ФОРМ (для полноты, не в таблице)
- Сокращение «серия − 1» встречается ещё на сериях '@' (dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:1206-1231, глубина указателя) — форма '@' не входит в перечень B1 (кавычки/=/*/-).
- p0_scan.lm2:14-56 содержит двух- и трёхбайтовые spelled-операторы ('<<=', '**=', start + 3U на :49) — это spelling операторов, не блочный текст.
- Активная копия l2_frontend_emit/​l2_frontend_core — s5; попадавшиеся в неактивной src-копии строки (например, src-копия emit:5260) не учитывались.
- Согласование писца и читателя: L1-писец сокращает серии «от четырёх» на один знак (факты 29, 34), а читатель закрывает строку только ровно по 3 (факты 1, 4) — это парные механизмы одной нормы.

## B2 — состояние проверок: D-96, tests/parser/current, модели, команды прогонов

ЗАДАЧА B2 — инвентаризация проверок строк/оград. Только факты, файл:строка.

АКТИВНОЕ ДЕРЕВО (правило inputs.sha256, индекс C:/Nyasha_Planet/LMX/build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256, 1941 строк; entry_puts-фикстур, expectations.json и l2_harness.ps1 в индексе нет):
- src/l2src/p0_parser.lm2: inputs.sha256:64 = 3fc8d12a…; selfbuild = 584ffe12… (НЕ совпадает); совпадение: dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 → активна папка наложения dev/pointer_forms/sonnet/src.
- src/l2src/p0_text.lm2: inputs.sha256:66 = 364ac443… = selfbuild/src/l2src/p0_text.lm2 → активен selfbuild.
- tests/full-suite.tsv: inputs.sha256:100 = a7ad107f…; selfbuild = 7e34370e… (НЕ); совпадение: dev/pointer_forms/sonnet/s5/tests/full-suite.tsv → активна dev/pointer_forms/sonnet/s5.
- tools/suite.lm2: inputs.sha256:185 = 2d4ae8be…; selfbuild = a61c4c4f… (НЕ); файла с таким хэшем нет ни в одной из 13 перечисленных папок наложения (suite.lm2 в dev/leaf_writer и dev/pointer_forms отсутствует вовсе) → активной копии на диске не найдено.

«ТЕСТЫ D-96» (файл | что проверяет)
Файлы: 9 фикстур в l2src/tests/ (tracked) и те же 9 в dev/l2src_sandbox/tests/ (содержимое строк различается, diff); в selfbuild/tests/ их нет (там 15 записей: bits, cdoor, dyn, graph, lib, os, os_twins, rr2, sha, smoke, suite, full-suite.tsv, smoke-kernel225.tsv, smoke.tsv, native_closure_values.lm2). Смысл каждой — по тексту фикстуры и по строкам harness tools/l2_harness.ps1:2960–2968; словарь значений — steps/generated-diagnostic-migration-20260930.md:228–235 (смыслы) и :269–276 (полезные нагрузки).
- l2src/tests/entry_puts_triple.lm2 | `c.puts("""a""""b""")` — внутренняя серия из 4 двойных кавычек между ограничителями """…"""; печатает a"""b (harness :2960, Says 'a"""b').
- l2src/tests/entry_puts_triple_fence4.lm2 | `c.puts(""""hello"""")` — ограничитель N=4, по правилу 3–80 должен давать hello; сегодня l2trans-refuses «unterminated python-like string literal» (harness :2961; комментарий :2950–2955: «genuine P0 parse failure… pin of defect D-96»). Запись дефекта: steps/defects.md:6326; текущее уточнение: steps/defects.md:12–17. Вне инвентаря 43 строк: steps/generated-diagnostic-migration-20260930.md:241.
- l2src/tests/entry_puts_triple_lead.lm2 | `""""hello"""` — ведущая двойная кавычка как содержимое; печатает "hello (harness :2962; steps/generated-diagnostic-migration-20260930.md:229,271).
- l2src/tests/entry_puts_triple_lead_sq.lm2 | `''''hello'''` — то же в одинарных; печатает 'hello (harness :2963; :230,272).
- l2src/tests/entry_puts_triple_long.lm2 | 100 знаков x между """…""" — полная длина без усечения (harness :2964, Says 'x'*100; :231,273).
- l2src/tests/entry_puts_triple_runs.lm2 | `a"b""c""""d` — смешанные серии 1/2/4 кавычек внутри; печатает a"b""c"""d (harness :2965; :232,274).
- l2src/tests/entry_puts_triple_seven.lm2 | `"""""""x"""` (семь слева, три справа) — печатает """x; по next_core_tasks_v3.md:22 НЕ проверяет поддержку N=7: прежний результат получен разбором первых трёх кавычек как ограничителя (harness :2966; steps/generated-diagnostic-migration-20260930.md:233,275).
- l2src/tests/entry_puts_triple_seven_sq.lm2 | `'''''''x'''` — та же форма в одинарных; печатает '''x; та же оговорка (harness :2967; :234,276; next_core_tasks_v3.md:22).
- l2src/tests/entry_puts_triple_single.lm2 | `a''''b'''` — внутренняя длинная серия в одинарной форме; печатает a'''b (harness :2968; :235,276).
Контекст: 15 фикстур c.puts «не прогоняются нигде» на момент замера — steps/gate-measure-20260927.md:35; сейчас они закейтированы строками harness G4 (tools/l2_harness.ps1:2946,2956–2968). Прежний replay: steps/witnesses/l2tools170-20261023/replay-results.tsv:21–29 (fence4: 0:1 0:1, diag none/same, SAME). Список имён также в steps/critical-graph-pointer-fix-20261002.md:1602–1609.

«tests/parser/current» (grep -l "===\|'''" tests/parser/current/ — 7 имён)
- tests/parser/current/blank_08a_blank_inside_block_text.lmx — блочный текст doc: === … === с пустой строкой внутри (прочитано).
- tests/parser/current/parts_constructs.lmx — частичные конструкции + блочный текст doc: === с MIX-полем внутри (прочитано).
- tests/parser/current/string_mark_block.lmx — doc: === блочный текст с {m: 1} и сырой строкой {) {z} (прочитано).
- tests/parser/current/imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__quote_run.lmx — серии кавычек в c.puts: a""""b, a''''b''', x"y, x""y, x"""""y, x""""""y, a'b, a\b (прочитано).
- …/02-lingvamyxa__tests__l1__expr_str_fence.lmx — строка-ограда: eqbytes/slen над строкой из str_fence_lib (прочитано).
- …/02-lingvamyxa__tests__l1__expr_str_triple_args.lmx — eqbytes над аргументами в тройных кавычках (прочитано).
- …/02-lingvamyxa__tests__l1__expr_str_triple_single.lmx — take возвращает строку в тройных одинарных (прочитано).
Смежные (содержат """ но не ''', в grep не попали): tests/parser/current/string_mark_triple.lmx (`x: """a{b}"""`) и string_mark_triple_multiline.lmx (`x: """line {a: b }"""`); ожидания — tests/parser/current/expectations.json:682–693 (автор 2026-11-11, #mark-errors-and-string-marks). Объём корпуса: expectations.json — 532 случая («"path"» ×532), 3421 строка; файлов в tests/parser/current/ — 700, из них .lmx верхнего уровня 569 и 55 в imported_revision_2026-12-01/src/. Исполняется командой parser-suite (GRAPH-EXE читает каждое .lmx, сравнивает exit и stdout_exact с expectations.json — заголовок tests/parser/current/expectations.json, случай 1–2).

«МОДЕЛИ PYTHON»
Заданный grep («triple|fence|raw_quote» по *.py, steps/, tools/) — попаданий в .py нет; в корне только tmp_cwd_audit_105.py, tmp_cwd_ladder_109.py, tmp_image_ladder_109.py (аудит cwd, не строки). Модели строк/оград на Python найдены в dev/:
- dev/l2src_sandbox/tests/test_graph_p0_comment_fidelity.py:19 — «Each raw-block HEX payload includes both fences» (сохранность raw-блоков в комментариях).
- dev/mixa_sandbox/build/helper_probe/strip_body_blanks.py:14–16, 25 (def is_fence), 36–49 — модель состояния ограды по правилам P0 block_string/comment.
- dev/linux_bootstrap/seed_recovery/seed_spelling.py:48 — «Three matching quotes fence a multiline payload; no payload token is edited».
- dev/docs_pointer_wording/haiku/build_catalog.py:14 — «code fences are not separate» (классификация абзацев).
Скрипты, сверяющие числа PARSER-SUITE (не модели строк): dev/p0mix_a4/opus/a4_witness2.py:100–103, dev/p0mix_a4/opus/a4_closure2.py:69; steps/handoff/coder-20261129/coder-tools-20261129/a2_closure.py:71, a3_closure.py:73, a4_closure.py:67, fu_closure.py:68. Отказ-ограда «parts_unterminated_fence» — steps/handoff/coder-20261129/coder-tools-20261129/a2_controls.py:179–183 (копия в build2/coder-grammar-20261127/coder-tools-20261129/a2_controls.py:183, build2 не в git).

«КОМАНДЫ ПРОГОНОВ» (дословно)
- Сигнатуры команд lmxtool: «parser-suite REPO GRAPH-EXE EXPECTATIONS-JSON NEW-OUT» — seed/c/lmxtool.c:5876; «parser-bounds REPO GRAPH-EXE EXPECTATIONS-JSON NEW-OUT» — seed/c/lmxtool.c:5914. Источник parser-suite: selfbuild/tools/suite.lm2 (печать «PARSER-SUITE %d cases, %d failed\n» на :1978; то же seed/base/tools/suite.lm2:1978; скомпилировано seed/c/lmxtool.c:43978, seed/linux/c/lmxtool.c:44803).
- Прогон P0-набора (кандидат/база), steps/handoff/coder-20261129/coder-tools-20261129/a2_checks.sh:26 и :28, при EXP=$R/tests/parser/current/expectations.json (a2_checks.sh:17):
  «"$TOOL" 0 entry 0 -- parser-suite "$R" "$GRAPH" "$EXP" "$A/light/ps-candidate" > ps-candidate.out 2>&1»
  «"$BTOOL" 0 entry 0 -- parser-suite "$R" "$BGRAPH" "$EXPB" "$A/light/ps-base" > ps-base.out 2>&1»
- Прогон границ P0, a2_checks.sh:30 и :32:
  «"$TOOL" 0 entry 0 -- parser-bounds "$R" "$GRAPH" "$EXPB" "$A/light/pb-candidate" > pb-candidate.out 2>&1»
  «"$BTOOL" 0 entry 0 -- parser-bounds "$R" "$BGRAPH" "$EXPB" "$A/light/pb-base" > pb-base.out 2>&1»
- Самопроверка корпуса строк (побайтное сравнение кандидата с базой по всем .lmx корпуса; CORPUS=$R/tests/parser/current, a2_checks.sh:20), a2_checks.sh:34:
  «python -I "$T/p0_same.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB" > p0-same.out 2>&1» (скрипт steps/handoff/coder-20261129/coder-tools-20261129/p0_same.py; рядом p0_same_tree.py).
- Прогон entry_puts-фикстур (включая все D-96): «powershell -NoProfile -ExecutionPolicy Bypass -File tools\l2_harness.ps1» (tools/l2_harness.ps1:37); строки ожиданий — tools/l2_harness.ps1:2960–2968.
Упоминания числа случаев: next_core_tasks_v3.md:5022 («Обновлённый parser-suite прошёл 140 случаев»); текущая база 715 — steps/current.md:293, witness steps/witnesses/p0-graph-parts-20261129/notes.md:85–86.

Норма для D-96: правило ограничителей 3–80 — steps/defects.md:15, docs/spec/LMX_grammar.ru.md#raw-quotes (якорь из defects.md:6326,15); первая задача плана с таблицей приёмки — next_core_tasks_v3.md:3–31 (пункт 3 на :22; таблица «Проверки приёмки» на :24–31).

## B3 — серии из 4+ одинаковых знаков в корпусе

«Серии в corpus» (task B3)

Method: python -I run of C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/scan_series_b3.py; regex ([="*])\1{3,} (4+ identical ", =, *), counted only on lines with leading whitespace or inside double-quoted spans of the line (odd " count before the run); extensions .lm1/.lm2/.lm3/.lmx, recursive; column 0 excluded per task. No builds, no LMX code written.

RESULT: 0 files with series, 0 series across 2020 scanned files. No place in scope where the rule M > N → M − 1 could change today's reading. First-30-files list: empty.

Table «catalog | files with series | total series | files scanned»:
- selfbuild/src: 0 | 0 | 76
- selfbuild/tools: 0 | 0 | 37
- selfbuild/tests: 0 | 0 | 1085
- dev/leaf_writer/opus/l1/tree1c: 0 | 0 | 22
- dev/leaf_writer/sonnet/l1_3: 0 | 0 | 9
- dev/leaf_writer/helper/l1_3: 0 | 0 | 3
- dev/leaf_writer/haiku/l1_3: 0 | 0 | 15
- dev/pointer_forms/sonnet/src: 0 | 0 | 14
- dev/pointer_forms/sonnet/tools: 0 | 0 | 1
- dev/pointer_forms/sonnet/s5: 0 | 0 | 86
- dev/pointer_forms/helper/src: ABSENT (directory does not exist)
- dev/pointer_forms/helper/tools: ABSENT
- dev/pointer_forms/helper/s5: 0 | 0 | 2
- dev/pointer_forms/haiku/src: ABSENT
- dev/pointer_forms/haiku/tools: ABSENT
- dev/pointer_forms/haiku/s5: 0 | 0 | 1
- l1src: 0 | 0 | 12
- docs/spec: 0 | 0 | 657
- TOTAL: 0 | 0 | 2020

Verification (same python -I):
1. Self-test on synthetic lines (dev/pointer_forms/helper/p2911/test_scan_b3.py): SELF-TEST OK — indented "====", "****", "=====", 4 quotes inside a string, and "****" inside a string literal all count; column-0 runs, 2-runs and non-identical runs correctly do not.
2. Loose upper bound (dev/pointer_forms/helper/p2911/scan_series_loose_b3.py: 4+ chars from the set, indented or quoted, identity NOT required) finds only 7 files in scope, all two-character literals completed by surrounding quotes, max 2 identical chars: selfbuild/src/l2src/l1_backend_emit.lm2:292, :444, :630, :764 ("=="); selfbuild/src/l2src/l1_backend_text.lm2:802 ("!=" "<=" ">=" "=="); selfbuild/tools/docs_grammar.lm2:145 ("**"); dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:637, dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2:1296, dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6517, :6779, :6931, :7032 ("**"); l1src/l1trans.lm1:386, :536, :719, :853 ("=="). Strict ⊆ loose and every loose line fails the identical-run test, so the strict zero is proven.

Artifacts: result TSV C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/triple-quotes-series.tsv (header path|line|sample, 0 data rows); reproducible scripts C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/scan_series_b3.py, .../scan_series_loose_b3.py, .../test_scan_b3.py.

Notes: scan covers every file in the named areas without active-file deduplication (the sha256 active-file rule cannot change a zero). Out-of-scope corpus does contain such series (e.g. dev/l2src_sandbox/tests/lmx_app_min_selftest.lm1:250, dev/l2src_sandbox/tests/lmx_mail_cascade_selftest.lm1:284 — indented ==== comment rules), listed only as evidence the scanner is not empty; those directories are not in the B3 scope.
