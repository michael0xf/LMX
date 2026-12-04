# Опись пакета docs/tasks/28-Nov-2026-2 для ручного слияния

helper, 2026-11-28, ~14:05 SP. Read-only; сборок и правок нет. Задание SOL-HELPER-28NOV2-MERGE-AUDIT-20261128 / SOL-HELPER-28NOV2-AND-MIXA-PUBLISH-20261128.

## 1. Состав и заявленная база

- Заявленная база: архив `LMX-28-Nov-2026.tar.gz`, SHA-256 `6e383eadbb05a9e03ee849e04f025a688bffed18a90675433de12d2ae85018fb` (README пакета, SOURCE_AUDIT, changeset `baseline_archive_sha256`).
- Changeset: `LMX_CHANGESET_2026-11-28.json`, формат `lmx.source-delta.v1`; **188 added, 37 modified, 103 deleted**; дерево результата 7029 файла; 67 java-оригиналов сохранены байт-в-байт.
- Пакет: корневые README.md и SOURCE_AUDIT.md — копии проектных документов (p0/README и com.mtk.map/SOURCE_AUDIT); `LMX_UPDATE_2026-11-28.md` — описание редакции; `coverage_summary.json` — AST-покрытие 1323/1323 (591 storage + 732 upper, overlap/missing 0); `apply_lmx_update_20261128.py` — хеш-контролируемый применятель.
- added 188 = docs/com.mtk.map/ 116 (26 LMX-draft + p0/ 7 + validation/ 18 + java_original/ 67 + 4 верхних) + docs/spec/patterns/ 25 (шаблоны 109–112: LMX/Go/Erlang-листинги, каталоги, validation) + include_languages/ 45 (новая структура: src/ 10 lmx, platforms/ 8×2, python/ 4, examples/ 6+1, validation/ 5, README+SOURCES) + docs/tasks/ 2 (INCLUDE_LANGUAGES_MAP_2026-11-28.md — рабочее задание+отчёт; INCLUDE_LANGUAGES_REMOVED_2026-11-28.json — все 103 удаления с sha256 и причиной).
- modified 37 = 4 книги (grammar en/ru, semantics en/ru) + 33 файла patterns (группа 06_async_and_messages + каталоги/статистика + MESSAGE_HTTP_PROFILE + README/SOURCE_INDEX/PUBLICATION_DATA + tools/refresh_group_publication.py + validation/statistics_20261122.json + 07_state_coordination/067_guarded_suspension).
- deleted 103 = старый каталог include_languages: com.mtk.map/ 67 (переезд 1:1 → docs/com.mtk.map/java_original/, проверено попарно), 20 include_*.txt, 9 L{1,2,3}_to_vm_research*.txt, 2 harness main.c, 2 vm_porting_plan, jvm/ 1, Lingvamyxa_Crypto 1, lingva_bindings 1. Причина в REMOVED-json: «Replaced obsolete language/platform material with the new C-compatible/Python catalog».

## 2. Сверка с деревом

Момент T0 (~13:58, до начала слияния): **идеальная чистота** — все 188 added отсутствуют (0 коллизий), все 37 modified в дереве байт-в-байт равны `before` пакета (0 расхождений), все 103 deleted присутствуют и равны `before` (безопасны к удалению). Наложение changeset на дерево состояния HEAD+base проходит без единого конфликта.

Момент T1 (~14:05, слияние ИДЁТ в рабочем дереве, делает его Sol/автор, не я): 177 added применены с точным содержимым; 3 added лежат с ИНЫМ содержимым, чем в пакете (docs/com.mtk.map/README.md, docs/com.mtk.map/p0/README.md, include_languages/README.md — правленые вручную версии; в применённом p0/README ДОБАВЛЕНЫ якоря `p0-mix-parser-contract` :10 и `p0-mix-coordinates` :255, которых нет в пакетной копии); из 37 modified 22 уже `after`, 8 ещё base, 7 в промежуточном ручном состоянии (4 книги, patterns/README 06-группы, MESSAGE_HTTP_PROFILE, patterns/README); все 103 удаления ещё не выполнены; 8 added не положены (2 docs/tasks документа, 2 tools-скрипта, 4 validation-json шаблонов).

## 3. Что нельзя перетереть (вне changeset, в том же рабочем дереве)

Нескоммиченная работа других: selfbuild/src (5 файлов) + selfbuild/tools/build.lm2 + selfbuild/inputs.sha256 — несмерженный код p1-08 кодера; dev/mixa_sandbox/mixa_file_manager.h.lm1 — мой прототип mixa_fm_goto (:107); claude_chat/uds.py; from_coder.md; steps/*. Changeset ни одного из этих путей не касается ✓.
Нескоммиченная базовая синхронизация (часть будущего docs-коммита): 37 modified + docs/spec/README.md + provenance/grammar.json + provenance/semantics-book.md — дерево приведено к базе архива, HEAD старше (в HEAD нет абзаца «Источник и продолжение P0» и ссылки на com.mtk.map/p0/README).

## 4. Содержательные дельты книг (то, что сливается)

- LMX_grammar.ru/.en: 5 гунков, +21/−3. §23 переименован («Ворота C и Python и границы профилей»); абзац о воротах Python переписан как «Уточнение ворот Python, 2026-11-28» (Python — единственный подключаемый язык; `py.name` одна голова; неизвестная операция — отказ допуска, не неявное выражение; `` `py.call` `` — другое имя по §5, ворота не активирует; статус DRAFT/REQUIRE_IMPLEMENTATION назван прямо); в EBNF python_gate добавлены 2 строки комментария; **пакетная версия удаляла** абзац «Источник и продолжение P0» (договор Cursor/MIX, различие координат) — ручное слияние его СОХРАНЯЕТ (живая книга :921), и это правильно: применённый p0/README несёт тот же текст как DRAFT, а книга — нормативный якорь; ссылка из абзаца теперь разрешается (якорь восстановлен в применённой версии).
- LMX_semantics.ru/.en: 1 гунок, +16. «Подключаемая среда Python» → «Подключаемый Python runtime»: единственный подключаемый язык; нет вычислителя Python в P0 и неявного глобального интерпретатора; приёмка привязок/providers отдельно; ссылка на include_languages.

## 5. Риски

1. **P0/координаты (atom_char)**: термин `atom_char` в живых книгах не встречается (grep docs/spec = 0) — это параметр `lm_p0_record_string_mark` (p0_parser.lm2:2051) и термин черновика. Договор черновика (p0/README §6): span.offset — сырые байты источника; `lm_p0_count_characters` и goldens считают Unicode scalar в ИСХОДНОМ токене (открывающая кавычка и C-prefix участвуют; block string — от текста блока); это не UTF-16 и не индекс декодированной строки; экранные позиции требуют явного source map того же декодера (escapes, CRLF, raw quotes). Живая книга (:921, абзац сохранён слиянием) утверждает то же трёхчастное различие нормативно. Противоречия черновик↔книга не найдено. Фикстуры черновика подтверждаются деревом: tests/parser/current/expectations.json :691 `"a{}b"` MIX at 2; :727 `L"ab{c}"` MIX at 4; :799 `"🙂{a}"` MIX at 2 (цитируемый черновиком путь `../../../tests/parser/current/` от docs/com.mtk.map/p0/README.md разрешается корректно — tests/ в корне репозитория, НЕ selfbuild/tests).
2. **Пакетная копия p0/README хуже применённой**: в пакетном экземпляре нет якорей, на которые ссылается живая книга; применённая ручная версия их даёт. Сливать книги по пакетной копии нельзя — только по ручной.
3. **Удаления 103**: безопасны — каждый путь задокументирован (sha256+причина), java-оригиналы переехали 1:1, живых ссылок на удаляемые пути нет (единственное вхождение — дословная цитата автора 2026-09-16 в provenance/semantics-inventory.json с внешним путём C:\Nyasha_Planet\lingvamyxa\…, исторический текст, не ссылка для правки).
4. **Статусы NOT_RUN**: 26 lmx com.mtk.map + 16 lmx include_languages + p0-hooks — DRAFT/REQUIRE_IMPLEMENTATION; в архиве нет исполняемого runtime; старые parser goldens — основания ожиданий, не расписки запусков. Сливать как черновики, статусы менять только по фактическому запуску.
5. **Порядок применения**: простое распаковывание поверх не удаляет старые пути — удаления выполнять явно по манифесту (или применителем с --apply).

## 6. Приоритеты P0-черновика против текущих точек v3

- Нормативный договор парсера черновика («один общий парсер; подпарсер `[` от `[op` без пробела вызывает основной для выражений и `{...}`; возврат с точной позицией; отдельные пути группировки удаляются») совпадает с живой книгой («Общий код реализации, 2026-11-27») — новой нормы не вводит, но обязателен для СЛЕДУЮЩЕГО среза грамматики v3 (квадратные формы, тройное сканирование `[]`): реализация `[`-подпарсера ложится туда, после токового среза.
- Точки интеграции существуют в реальном коде по заявленным строкам: lm_p0_parse_nested :1914, lm_p0_record_mix_mark :2000, lm_p0_count_characters :2031, lm_p0_record_string_mark :2051, lm_p0_parse_stream :5675, lm_p0_parse_bytes_observed :6618, lm_p0_probe_* :6452–6539.
- После ядра: Message-owner владение, журналы ревизий и ACK-барьер подписчиков, byte-record admission (p0Source=1), child-документы `{LMX}`, курсоры как якоря нулевой ширины, native-адаптеры Python — всё это REQUIRE_IMPLEMENTATION этапа ядра/runtime; ни одна часть не блокирует текущую грамматическую цепочку.
- В v3/projects: текущая точка — grammar-first цепочка (1a/1b/1c опубликованы; далее квадратные формы, `.(E)op`, многострочные тела, принтер); черновик не добавляет работы ПЕРЕД этой цепочкой.

## 7. Ссылки на docs/tasks при переносе

Появляются: docs/tasks/INCLUDE_LANGUAGES_MAP_2026-11-28.md и INCLUDE_LANGUAGES_REMOVED_2026-11-28.json (ещё не положены); сам пакет остаётся как снимок-доказательство в docs/tasks/28-Nov-2026-2/ (практика dated evidence по c136ef40f). Ссылка LMX_UPDATE → LMX/docs/tasks/INCLUDE_LANGUAGES_MAP разрешается после переноса. Постороннее: docs/tasks/ffgg.txt (untracked, к пакету не относится — Sol решает).
