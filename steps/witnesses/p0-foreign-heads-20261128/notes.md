# Головы `py.*` по границам `c.*` и пустой хвост: срез P0/MIX A3 (28 ноября 2026 года)

Ведущий `coder`. Приоритет автора (через Sol, `SOL-CODER-P0-MIX-PYTHON-PRIORITY-20261128`): подготовка общего P0 для
Cursor/MIX и `py.*`. План — [следующий срез общего P0](../../../next_core_tasks_v3.md#p0-mix-python-priority-20261128),
пункт 3: для `py.*` переиспользовать границы внешней поверхности `c.*` в общем P0. Норма — грамматика, раздел 23
([ворота C и Python](../../../docs/spec/LMX_grammar.ru.md#foreign)) в уточнении автора о прямом переходе в Python.
Рабочая запись дизайна — `build2/coder-grammar-20261127/DESIGN-P0MIX.md`, разделы 8–11; решения Sol:
`SOL-CODER-PY-DIRECT-REVISION-20261128` и `SOL-CODER-P0MIX-A3-EMPTY-TAIL-20261128`. База: набор `coder-p0a205`
(`9d0dbf6db`).

## Норма

- Грамматика, раздел 23. В L3 и L2 префикс `py.` передаёт обращение к пространству имён выбранной сессии Python.
  Общий P0 читает слитное написание по тем же границам, что у `c.*`: в `py.math.sqrt(9)` он сохраняет голову
  `py.math.sqrt`, её исходный диапазон и обычную группу аргументов LMX. Точка внутри цели сохраняется. Пробел завершает
  токен. Обратные кавычки в `` `py.abs` `` задают буквальный идентификатор LMX. Правило для произвольной головы `a.b`
  сохраняется.
- Допуск P0 не зависит от списка известных имён Python. Имя разрешается после разбора, в пространстве выбранной
  сессии ([договор доступа](../../../include_languages/python/API.md)).
- Хвост после префикса непуст: `foreign_head ::= ("c." | "py.") compact_foreign_tail`. Пустой хвост отвергается общей
  структурной проверкой с позициями, для `c.` и для `py.` одинаково. С добавляющимся входом A2 не дошедший фрагмент
  сначала даёт `need more`; отказ встаёт, когда следующий байт известен или источник завершён.

## Правило среза

Два правила, общие для обоих префиксов.

1. Префикс `c.` или `py.` в начале головы или атома открывает одну поверхность. Сканеры начинают читать сразу после
   префикса и идут до границы LMX: горизонтального пробела, переноса, `,`, `;`, `(`, `)`, `:`, начала комментария или
   конца элемента. Префиксом не отличается ничего, кроме написания.
2. Хвост непуст. Конец источника, перенос строки, граница поверхности или индексная скобка сразу после префикса — отказ
   на месте после префикса.

## Что сделано

- **`selfbuild/src/l2src/p0_scan.lm2`:** `lm_p0_surface_prefix_length` отвечает 2 для `c.`, 3 для `py.`, 0 иначе.
  `lm_p0_starts_c_surface_atom` истинно, когда длина не 0. Сканеры `lm_p0_scan_c_surface_atom` и
  `lm_p0_scan_c_surface_piece` начинают после длины префикса. `lm_p0_surface_tail_is_empty` говорит, что хвост пуст.
- **`selfbuild/src/l2src/p0_parser.lm2`:** один отказ, `lm_p0_surface_tail_refused`. Он спрашивается там, где голова
  поверхности становится узлом: `lm_p0_compact_piece` (каждый атом компактного ряда) и `lm_p0_scan_head` (каждая
  голова). `lm_p0_find_colon` и `lm_p0_dot_ends_piece` по-прежнему пропускают и защищают префикс и ничего не строят.
- **`selfbuild/tools/build.lm2`:** `scan_names` 6 → 8 — два новых имени модуля сканера.
- **Кодировки** (один ответ — одна кодировка; решил `coder`, сообщено Sol): код 6 — семейство структурных отказов
  формы; сообщение `surface head without a name after its prefix` не называет префикс, поэтому обе формы печатают одни
  слова; позиция — первый байт после префикса (в конце источника — колонка за последним байтом).
- **Пара h10** (`x: c. .abs(-7)`): атом `c.` с пустым хвостом встречается раньше точечной формы за ним. После среза обе
  формы отвергаются пустым хвостом на 1:6 и 1:7 (таблица раздела 8 дизайна говорила: один отказ на точке, колонки 7 и
  8). Это по-прежнему один отказ со сдвигом колонки на один.
- **`tests/parser`:** 21 исходник `foreign_*.lmx`, 34 случая, 11 печатей. Дерево py-формы — печать базы для c-формы с
  заменённым префиксом; 13 случаев читают исходник частями (свойство `parts` среза A2).

## Сдвиги, классифицированные до запуска

Срез допускает два сдвига чтения, и только их. Первый: форма `py.`, которую база отвергает на точке, кандидатом читается
как `c.`. Второй: префикс с пустым хвостом, который база принимает или читает раздельно (`py` и `.`), кандидатом
отвергается одним сообщением. Текстовый поиск (не парсер) по всем корням назвал до запуска файлы, где стоят эти
написания (`p0mix-a3/predict.tsv`). `a3_same_tree.py` сверяет каждое различие чтения целиком со списком и с видом
сдвига; всякое иное различие — проблема.

Чтение базы `x: c.` (атом `c.`, голова `c.`) — измеренное отклонение от нормы. Оно записано в базовом выводе парного
контроля (`p1-01/p0mix/py-pairs-base.out`) и не переносится.

## Проверки (ожидания записаны до запуска)

Условие приёмки двояко. Прежние ответы не меняются: каждый случай корпуса до среза, корпус по своим случаям, пробы,
реестры и размещённый frontend дают то же, что база. Новые правила держатся: парный контроль даёт одно чтение в каждой
паре, и чтение целиком отличается от базы только двумя сдвигами среза.

Легкие проверки `a3_checks.sh`, 22:21–22:25, кандидат против базы `coder-p0a205`. Ожидание каждой строки: как записано
до запуска.

| Проверка | Результат | Расписка (`p0mix-a3/a3-03/`) |
| --- | --- | --- |
| `parser-suite`, кандидат (34 случая среза среди них) | `PARSER-SUITE 664 cases, 0 failed` | `light/ps-candidate/` |
| `parser-suite`, база, ожидания до среза | `PARSER-SUITE 630 cases, 0 failed` | `light/ps-base.out` |
| `parser-bounds`, кандидат | `PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0` | `light/pb-candidate/` |
| `parser-bounds`, база | `PARSER-BOUNDS cases 507 rows 545 nested 100 empty 83 multiline 46 mix 79 failed 0` | `light/pb-base.out` |
| Корпус по своим случаям до среза, база против кандидата | `SAME 1833, DIFFERENT 0` | `light/p0-same.out` |
| Все исходники `selfbuild/src`, `selfbuild/tools`, `selfbuild/tests` и `tests/parser`, база против кандидата | файлов 2057: равны 2041 (приняты обоими 1897, отвергнуты обоими 144); сдвигов среза 16, проблем 0 | `light/tree-same.out` |
| Исходники `docs`, база против кандидата | файлов 2702: равны 2699 (приняты обоими 2636, отвергнуты обоими 63); сдвигов среза 3, проблем 0 | `light/tree-same-docs.out` |
| Парный контроль: 26 пар, 6 отдельных форм | EQUAL to the expected output (26 pairs, 6 alone forms) | `pairs.out`, `p0mix-a3/pairs-expected.out` |
| Корпус `tests/parser` частями (свойство A2) | по строкам: файлов без различий 632, с различиями 0, чтений 632, равных 632; по смещениям: файлов без различий 631, с различиями 0, чтений 631, равных 631; каждым разрезом отдельно: файлов без различий 99, с различиями 0, чтений 267, равных 267 | `light/corpus-parts.out` |
| 26 проб среза 1a | `SAME 26, DIFFERENT 0` | `light/probes.out` |
| Реестр ограниченных форм | `cases 598, cases with every row equal 598, bad 0` | `light/bounds-diff.out` |
| Размещённый frontend вручную с закреплёнными частями | `201 sources with a string literal, SAME 201, DIFFERENT 0` | `light/hosted-sweep.out` |

Сдвиги под `tests/parser` — 16 новых исходников среза, у которых чтение меняется по правилу (14 отказов пустого хвоста
и 2 формы `py.`). Сдвиги под `docs` — три файла примеров `include_languages` (`math_call.lmx`, `private_runtime.lmx`,
`system_python.lmx`): формы `py.`, которые база отвергала на точке. Четвёртый файл, названный текстовым поиском
(`src/gate_bindings.lmx`), держит свои написания `py.` в комментарии и в строковых литералах: оба читают его одинаково,
выход 0.

Процесс, который не стартовал (статус NT от `0xC0000000`, ни одного байта в обоих потоках: чтение не выполнялось),
не является ответом. Он запускается ещё раз, при втором отказе сравнение останавливается (`NOT READ`), и каждое
повторение считается в последней строке: в этом прогоне под своими корнями 0, под `docs` 0.
Два процесса, которые не стартовали, никогда не считаются одним ответом. Каждая строка проверок оканчивается кодом
выхода своего производителя.

Два счёта этой таблицы читаются из файлов ожиданий до запуска (`a3_counts.py`): корпус по своим случаям — 611
источников ожиданий до среза, каждый тремя способами (целиком, `flags`, `nodes`), 1833 чтения; границы и реестры — на
файле ожиданий без случаев чтения частями (файл до среза A2, 598 источников): `parser-bounds` спрашивает границы
каждого случая с ожидаемым выходом 0, и 12 отвергнутых случаев `parts` считались бы отказом у обоих производителей.
Парный контроль сверяется с ожидаемым выводом со свёрнутыми CR: ожидание записано с LF, расписка — концами строк
оболочки. У кандидата 3 один прогон (`checks.out`, `light/`), и он — расписка. У кандидата 2 прогонов было три: первый
(`p0mix-a3/a3-02/checks-run1.out`, `light-run1/`) дал те же сравнения, но его строка парного контроля напечатала
различие концов строк, и его сравнения ещё не имели защиты от не стартовавшего процесса; второй (`checks-run2.out`,
`light-run2/`) шёл уже с защитой, но четыре запуска инструмента (`parser-suite`, `parser-bounds` с обеих сторон) вышли
с кодом 1: их каталоги расписок существовали с первого прогона, а инструмент пишет только в новый каталог, — эти
четыре строки не чтение; третий (`p0mix-a3/a3-02/checks.out`) дан всеми защищёнными сравнениями. С тех пор сценарий
отказывается работать, если находит каталоги прежнего прогона.

### Что делает размещённый frontend с головой `py.`

В A3 не входит и записано как есть. База отвергает каждую форму `py.` ещё в P0, поэтому размещённый frontend до среза
такой головы не видел. Проба `a3_hosted_probe.py` (`hosted-probe.out`): переведено вручную обоими frontend с
закреплёнными частями `convert.lm2` и `primitive.lm2` программ — 5. Frontend узнаёт ворота C только по
написанию `c.` (`lm_compiler_c_stmt_door`), поэтому голова `py.` не становится вызовом C.

Кандидат пропускает голову `py.` в P0, и размещённый frontend отказывает уже своим понижением, без падения:
`x: py.abs(-7)` — `3:13: return value has incompatible type`; `return: py.math.factorial(6)` — `2:13: unknown method`;
`x: py.abs` — `2:8: unsupported body` (то же, что база отвечает на `x: py.`); `x: py.` — отказ P0 на `2:11` с сообщением
среза (база: `unsupported body`). Ни одна программа с головой `py.` не переводится до конца — шлюз Python после ядра.
Вызов C даёт тот же L1, что база. База на три формы с точкой отвечает отказом P0 на точке.

```text
== p1_py_call | fn: run () int /     x: py.abs(-7) /     return: x / end: run / send: exit(exit_code: run(); stdout: ""; stderr: "") / return /
   base      : exit 1 | L1 1 lines | l2trans parse error 6 at 2:10: unexpected dot before a designator; write .(expression)op for depth
   candidate : exit 1 | L1 1 lines | l2trans error: C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/p0mix-a3/a3-03/hosted-probe/p1_py_call.lm2:3:13: return value has incompatible type
== p2_py_dotted | fn: run () int /     return: py.math.factorial(6) / end: run / send: exit(exit_code: run(); stdout: ""; stderr: "") / return /
   base      : exit 1 | L1 1 lines | l2trans parse error 6 at 2:15: unexpected dot before a designator; write .(expression)op for depth
   candidate : exit 1 | L1 1 lines | l2trans error: C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/p0mix-a3/a3-03/hosted-probe/p2_py_dotted.lm2:2:13: unknown method
== p3_c_call | include: "<stdlib.h>" / fn: run () int /     return: c.abs(-7) / end: run / send: exit(exit_code: run(); stdout: ""; stderr: "") / return /
   base      : exit 0 | L1 906 lines |
   candidate : exit 0 | L1 906 lines |
   candidate L1, the lines with the name or the C door: # interned contract: rec.sig is translator intern id of the full canonical contract. ; # Runtime: no memcmp; closed-unit devirtualization. Formal names are the intern entry for rec.sig. const pointee forbids stores through the pointee; mutable poi ; # Backend method symbols are l2_m{i}; intern and find_method keep source names. c.malloc stays the foreign door. ; # Publication: write tmp; if dest.bak exists pick dest.bak.N; rename dest to that bak; rename tmp to dest; on fail restore bak or report its path. Not atomic. N ; # Lmx structural access stays child-index. Foreign C is spelled c.name and emitted as written; the C compiler checks it. A bare name is an L2 value; a callable  ; c.fprintf(c.stderr, "lmx: invariant: a method was entered without its occurrence\n")
   the C call gives the same L1 as the base: True
== p4_py_bare | fn: run () int /     x: py.abs /     return: 1 / end: run / send: exit(exit_code: run(); stdout: ""; stderr: "") / return /
   base      : exit 1 | L1 1 lines | l2trans parse error 6 at 2:10: unexpected dot before a designator; write .(expression)op for depth
   candidate : exit 1 | L1 1 lines | l2trans error: C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/p0mix-a3/a3-03/hosted-probe/p4_py_bare.lm2:2:8: unsupported body
== p5_py_empty | fn: run () int /     x: py. /     return: 1 / end: run / send: exit(exit_code: run(); stdout: ""; stderr: "") / return /
   base      : exit 1 | L1 1 lines | l2trans error: C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/p0mix-a3/a3-03/hosted-probe/p5_py_empty.lm2:2:10: unsupported body
   candidate : exit 1 | L1 1 lines | l2trans parse error 6 at 2:11: surface head without a name after its prefix
```

## Широкие проверки набора

Последовательность `seq05` того же набора после публикации, по [политике компонентной сборки](../../../to_fable2_fast_build.md):
на копии стадии (`stage-p0a3-03-wide`) и на чистой стадии `stage-p0a3-03-pure`, сделанной из неё, 23:00–00:06; стадия
зарегистрированной связки `foreign-heads-p0a303` осталась нетронутой. Ожидание каждой строки: равно базе
`coder-p0a205` (расписки базы — `p0mix-a2/a2-05/accept/`). Все части равны базе.

| Проверка | Результат | Расписка (`p0mix-a3/a3-03/accept/`) |
| --- | --- | --- |
| Полный список (`tests/full-suite.tsv`) | SUITE 237 rows, 48 failures (EXIT 30, L2 16, RUN 2); 1643 строки вердиктов равны базе как мультимножество; 48 строк отказов равны как мультимножество после свёртки пути каталога приёмки | `full/failures.tsv`, `full-compare.out` |
| Самопроверки ядра | SUITE 17 rows, 0 failures | `selftests/` |
| Набор графа | 665 вердиктов; сравнение с вердиктами базы: equal 665, changed 0, missing 0 (зелёные с обеих сторон 502, красные 163) | `graph-verdicts-vs-p0a205.tsv`, `graph/graph-compare.tsv` |
| Самосборка: `bootstrap quick` на чистой стадии `stage-p0a3-03-pure` | BOOTSTRAP quick 0 failures; два поколения целиком | `g12/bootstrap-quick.log` |
| Фиксированная точка G1 = G2 | SAME ×5, EXE-SAME ×3 (PE без двух меток времени: 0 различающихся байт); потреблённые входы 372 = 372, манифесты равны | `g12-compare.out` |

## Расписки

Кандидат 3 — стадия `build2/coder-grammar-20261127/stage-p0a3-03`, метка `coder-p0a303`, собран от набора `coder-p0a205`
(инструмент `31ea065f`, frontend `30e38320`, runtime `5df9544c` / `43499c91`). Цепочка `p0mix-a3/a3-03/chain.out`,
22:07–22:21; rt02 равен rt01 байт в байт.

| Производитель | SHA-256 |
| --- | --- |
| Инструмент `coder-p0a303-tool01/lmxtool-tool.exe` | `7fa7d627d1d31829aa9b7a64e5410f2c0d1ac9cae04fc32b166a30df6e1725d7` |
| Frontend `coder-p0a303-feh01/l2trans.exe` | `de850ad52462f5900b0b573c1946f20c0afd57ff4e0b893e62a460b2164babf1` |
| Runtime `coder-p0a303-rt02/driver.o` | `5df9544c1a6e54bbe5c6abdacf3a75eccdd9f3a61a66c6f5982aa9468e0e9399` |
| Runtime `coder-p0a303-rt02/driver-observe.o` | `43499c91dfbea22515250507403995090ba4478bcfe52bdb550486c39e699256` |
| Graph `coder-p0a303-graph02/graph_trans-prod.exe` | `2a9101a274610ecc62eb50ee777f58812f872730cf0ce4508057e98970f97e58` |

### Кандидаты 1 и 2, не опубликованные

Кандидат 1 (метка `coder-p0a301`, стадия `stage-p0a3-01`, расписки `p0mix-a3/a3-01/`) отвергнут своим набором: 664
случая, 19 отказов. Причина — мой предикат префикса: точка `py.` читалась на втором байте, поэтому `x: py.abs(-7)`
по-прежнему отвергался на точке, а `x: py.` принимался. Исправлен один предикат (`lm_p0_surface_prefix_length`); 34
случая написаны до первого кандидата и не менялись. Тот прогон (21:31–21:33) ещё и не годится как сравнение дерева:
процессы Graph не стартовали (статус `0xC0000142`; нагрузку на машину я не назвал), а сценарий сравнения того времени
не имел защиты и считал равными два процесса, которые не стартовали. Из 2057 файлов 1809 пар закончились ненулевым кодом
с обеих сторон, тогда как корпус держит 144 отвергнутых файла (строка таблицы): около 1665 пар не дали чтения и были
посчитаны равными; у трёх файлов не стартовала одна сторона, и они напечатаны как проблемы. Прочитанные по одному, эти
три источника дают то же дерево, что база. Сравнение под `docs` того прогона не напечатало последней строки, и код
выхода производителя не был записан.

Кандидат 2 (метка `coder-p0a302`, стадия `stage-p0a3-02`, расписки `p0mix-a3/a3-02/`; tool `d634b434`, Graph
`ce6671d7`) прошёл все проверки с теми же строками, что таблица выше (`p0mix-a3/a3-02/checks.out`). Он не опубликован:
перед коммитом найдено, что `lm_p0_surface_prefix_length` читает `text[start]` раньше своей границы, а заменённый им
предикат нёс границу сам, как всякий сканер модуля; `lm_p0_compact_piece` спрашивает хвост без границы своего.
Каждый вызывающий сегодня стоит внутри среза (ограничение стоит до вызова в `lm_p0_find_colon`,
`lm_p0_dot_ends_piece`, `lm_p0_scan_head`, в обоих циклах `lm_p0_compact_piece` и в голове
`lm_p0_scan_compact_atom_piece`), поэтому ни один ответ ни на каком входе не меняется. В кандидате 3 одна строка в
голове функции: `start >= end_index` отвечает 0.

Манифест: 1936 файлов, sha `3f18566bff4084ceb4ac8f6a243f1ae939ecb982c5d29890099c066f8d624dc5`, дерево и стадия равны. Исходники среза (sha256):
`selfbuild/src/l2src/p0_parser.lm2` — `16351b2026217c9354e08c718b631b47fa912dc36e008df5909f685cf10c9963`; `selfbuild/src/l2src/p0_scan.lm2` — `29c88ca2ec84b75da039f623ea9fb92b33a7ae92ec52ccf8ed2c16a822ead895`;
`selfbuild/tools/build.lm2` — `802fcc1774e7cf191f690a0a67869aa458188c59bbc4c4ef47edefc4e13f57a9`; `tests/parser/current/expectations.json` — `2ec7946f0f8be6646bd4e634508f3bac929f54b7d8d41bb8095169ca6fe373ec`.

Контроли записаны до запуска кандидата: `a3_controls.py` (случаи набора), `a3_pairs_expected.py` (ожидаемый вывод
парного контроля из базового), `a3_predict.py` (список файлов двух сдвигов).

## Что этим не заявлено

- Разрешение имени `py.*` в пространстве имён выбранной сессии Python, `installPython`, `openPython`, `closePython` и
  прямой переход из L2 и L3 — после ядра ([договор доступа](../../../include_languages/python/API.md)).
- Голова `py.` в понижении типов и в построителе графа — по пробе выше и в A4.
- Дополнение A2 (возобновляемый скан префикса, ожидание CR на границе) — отдельный кандидат; контроли графа и MIX — A4.
