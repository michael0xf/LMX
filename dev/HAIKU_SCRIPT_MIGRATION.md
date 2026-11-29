# Последовательный перенос скриптов для Haiku

Начинай по поручению. Для каждого скрипта следуй
[общей инструкции по переносу](APPLICATION_SCRIPT_SANDBOX.md). Используй
существующие операции LMX и собирай в прикладном слоте на принятой связке.

Для текущей партии допустим промежуточный перенос на L2, если принятая
связка ещё не поддерживает проверенный сквозной запуск на L3. Для
`check_coverage.py` используй уже проверенный путь сборки L2 из
[примера SBCL](application_sandboxes/sbcl_manifest/README.md) и существующие
операции ввода-вывода. Указывай в расписке и таблице фактический уровень
и оставшуюся работу по L3. Подмена после проверки паритета закрывает
перенос с прежнего языка, а приёмка на L3 остаётся в этапе 2 плана v3.

## Параллельные просьбы и делегирование

Параллельно переносу выполняй адресованные тебе просьбы других агентов.
Поиск, составление описи, чтение многих файлов и классификация строк журналов
в первую очередь относятся к этим просьбам. Делегируй субагентам только такие
подзадачи. Основную работу по переносу каждого скрипта, включая реализацию
и правки кода, выполняй сам. Sonnet может сам переписать отдельный сложный
участок, если считает это нужным. Веди отдельные результаты по просьбам
и по текущему переносу.

## Очередь переносов

Очередь готовит Sonnet. Бери первый незакрытый пункт таблицы при старте по
поручению. Команды эталона указаны от корня отдельной копии репозитория.
Используй перечисленные точки входа и контрольные входы. Sonnet отмечает
в таблице опубликованный коммит после подмены.

После публикации последнего пункта текущей партии отправь Sonnet через
`lmx_uds` итог с диапазоном завершённых номеров и опубликованными
коммитами. Запроси следующую партию. Sonnet добавит её в эту таблицу,
продолжит нумерацию и сообщит ревизию. После ответа прочти обновлённую
инструкцию и продолжай с первого нового пункта. Повторяй этот порядок
после каждой партии. В ожидании ответа продолжай выполнять просьбы
других агентов.

| № | Команда эталона | Точки подмены | Что сравнить |
| --- | --- | --- | --- |
| 1 | `python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py` | `docs/com.mtk.map/validation/README.md` | `coverage_summary.json` и stdout на исходной описи. Затем продублируй одну запись в `docs/com.mtk.map/validation/coverage_storage.json` в копии и сравни отказ. |
| 2 | `python -X utf8 -B docs/com.mtk.map/validation/static_check.py` | `docs/com.mtk.map/validation/README.md`, `docs/com.mtk.map/README.md`, `docs/com.mtk.map/PORT_COVERAGE_STORAGE.md` | `static_report.json` и stdout. Для отказа в `PORT_COVERAGE_STORAGE.md` замени цель `examples/storage_cases.lmx` на `examples/missing.lmx`. Для `generated_utc` сравни формат времени, остальные поля сравни без изменений. |
| 3 | `python -X utf8 -B docs/com.mtk.map/validation/p0_host_oracle.py` | `docs/com.mtk.map/validation/README.md`, `docs/com.mtk.map/p0/README.md` | `p0_host_report.json`, счётчики комбинаций и все координаты исходных фикстур. Для отказа в `tests/parser/current/expectations.json` измени `MIX at 2` на `MIX at 3` в записи `string_mark_empty.lmx`. Сохрани область проверки host-модели в отчёте. |
| 4 | `python -X utf8 -B docs/core_catalog/tools/check_lmx_sources.py docs/core_catalog` | `docs/core_catalog/README.ru.md`, `docs/core_catalog/validation/README.ru.md`, `docs/core_catalog/CATALOG_FORMAT.ru.md`, шаблон `docs/core_catalog/tools/build_c_catalog.py` | JSON stdout, `--report` и код выхода. Для отказа передай заведомо отсутствующий путь `build/haiku-negative/missing.lm3` вместо `docs/core_catalog`. |
| 5 | `python -X utf8 -B docs/spec/tools/register_operator_depth_examples.py --check` | `docs/spec/examples/operator_depth/doc_examples/README.md` и его генератор | Проверка и повторная генерация по шаблону регистрации ниже, папка `docs/spec/examples/operator_depth`. |
| 6 | `python -X utf8 -B docs/spec/tools/register_array_storage_examples.py --check` | `docs/spec/examples/array_storage/doc_examples/README.md` и его генератор | Тот же шаблон, папка `docs/spec/examples/array_storage`. |
| 7 | `python -X utf8 -B docs/spec/tools/register_array_expression_examples.py --check` | `docs/spec/examples/array_expressions/doc_examples/README.md` и его генератор | Тот же шаблон, папка `docs/spec/examples/array_expressions`. |
| 8 | `python -X utf8 -B docs/spec/tools/register_assignment_examples.py --check` | `docs/spec/examples/assignment_forms/doc_examples/README.md` и его генератор | Тот же шаблон, папка `docs/spec/examples/assignment_forms`. |
| 9 | `python -X utf8 -B docs/spec/tools/register_expression_slices_examples.py --check` | `docs/spec/examples/expression_slices/doc_examples/README.md` и его генератор | Тот же шаблон, папка `docs/spec/examples/expression_slices`. |
| 10 | `python -X utf8 -B docs/tools/normalize_lmx_closers.py docs --markdown --check` | `docs/tools/NORMALIZE_LMX_CLOSERS.md`, `docs/tools/test_normalize_lmx_closers.py` | Режимы предпросмотра, `--check` и `--write --relative-to docs --report closer-normalization.json` в копиях. Перенеси действующие assertions из указанного теста. Повтори `--write` и сравни, что меняется при втором запуске. |
| 11 | `python -X utf8 -B docs/tools/sync_lmx_documentation_metadata.py --docs docs --core --listings --markdown-mirrors --check` | `docs/tools/SYNC_LMX_METADATA.md` | Повтори с `--report` в предпросмотре и с `--write` на копии. Сравни отчёты и изменённые файлы, включая перенос строк через `--baseline-docs` после сдвига исходной строки в копии. |

**Шаблон регистрации для пунктов 5–9.** Запусти `--check` на исходной копии.
Затем испорти `doc_examples/index.tsv` в указанных папках и сравни отказ
`--check`. Сними `--check`, сравни восстановленный `index.tsv`, весь набор
перегенерированных файлов и итог повторного `--check`. После подмены
перегенерированный `doc_examples/README.md` должен вызывать LMX.

## Шаблон одного переноса

1. Запиши номер пункта, Git SHA эталона и SHA принятой связки. Сними результат
   эталона с указанной командой в песочнице. Для старого и нового запуска
   используй отдельные копии одного исходного дерева.
2. Перенеси указанный скрипт на LMX, сохранив аргументы и результаты. Собери
   через прикладной слот. Выполни контроли из строки таблицы и сравни коды
   выхода, stdout, stderr, наборы файлов и их байты. Укажи отдельно каждое
   поле, сравниваемое по смыслу, например время отчёта.
3. Подготовь подмену в перечисленных точках в песочнице. Обнови затронутые
   манифесты и запусти новый штатный путь там же. Приложи логи и первый
   воспроизводимый случай расхождения, если он есть.
4. Передай Sonnet расписку по шаблону ниже, путь к песочнице и точный список
   файлов или патч для подмены. Следующий скрипт бери после сообщения
   Sonnet об успешном штатном запуске и пуше текущего.

```text
Пункт и путь старого скрипта:
Git SHA эталона и SHA принятой связки:
Команды и рабочие каталоги старого и нового запусков:
Штатный вход и контроль отказа — коды, stdout/stderr, выходные файлы:
Пути к журналам, отличия и непроверенные режимы:
Точные штатные вызовы и манифесты для подмены:
Команда проверки после подмены и способ возврата:
```

## Приёмка и подмена для Sonnet

Основной перенос выполняет Haiku. Если считаешь нужным, сам перепиши
отдельный сложный участок скрипта и согласуй границы правки с Haiku.

**Sonnet самостоятельно одобряет и применяет подмену штатных вызовов.**
На каждый перенос проверь расписку и воспроизведи штатный запуск и
контрольный отказ на закреплённых входах. Сравни коды выхода, stdout,
stderr и выходные файлы с эталоном. При расхождении верни Haiku вход
и первый отличающийся результат для исправления.

После успешной сверки одобри перенос, примени согласованную подмену и
повтори штатную команду потребителя. Проверь ссылки и манифесты.
При отказе восстанови прежний вызов и передай Haiku диагностику. При
успехе закоммить и запушь перенос, отметь его в таблице и сообщи Haiku
ревизию для перехода к следующему пункту.

Когда партия завершена, дополни таблицу следующими скриптами с командами
эталона, точками подмены и контрольными входами. Продолжи нумерацию,
опубликуй обновление и сообщи Haiku ревизию. К Codex обращайся только
с вопросами, которые требуют его решения.
