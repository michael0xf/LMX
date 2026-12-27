# Проверки com.mtk.map и P0–MIX

**После ремонта LMX:** материал ниже сохраняет прежний проект и результаты его редакции. [Текущая граница применимости](../CURRENT_RULES_STATUS.md) перечисляет неперенесённые объявления, пути и кадры. Предлагаемые P0 hooks, статический reader и host oracle не являются проверкой нового production-ядра; старые PASS не переизданы.

Java/C/host receipts относятся к редакции 28 ноября 2026. Статическая
проверка исходников повторена после структурной записи `catch` и исправления
45 явных границ отступа 1 декабря; её
`input_sha256` фиксирует текущие LMX-файлы. Разные виды проверки учитываются
отдельно: успешный Java/C/host запуск не является запуском LMX.

Исправленные границы продолжают CODE внутри того же метода. Снижение уровня закрывает вложенные блоки на целевом уровне без отдельного `---`; тела и формы
на уровне открытия именованной Structure не менялись. Координаты LMX-целей
в обеих таблицах покрытия перенесены, затем полнота отображения перепроверена.

В [последующем уточнении `catch`](catch_groups_20261201.json) три соседних
обработчика одного `post` в `p0/example.lmx` объединены под общим DATA
`@: cause`. Имена, тела и область доставки сохранены. Разделители между
именованными CODE находятся внутри одного контейнера. Проверка исходника
повторена, текущие хеши обновлены; таблицы Java–LMX ссылаются на неизменённые
модули `src`, поэтому переноса их координат эта правка не потребовала.

| Материал | Что проверено | Статус |
| --- | --- | --- |
| [original_java_probe.json](original_java_probe.json) | Компиляция исходного core Java и 15 проверок структуры, Cursor, bunch и двух writers. | Реальный `PASS`. |
| [java_original_manifest.json](java_original_manifest.json) | 67 исходных файлов сохранены рядом с черновиком без изменения байтов. | Проверено SHA-256. |
| [java_method_inventory.json](java_method_inventory.json) | 1323 Java AST объявления, включая constructor/interface/nested/anonymous. | Получены через JDK parser. |
| [coverage_summary.json](coverage_summary.json) | 591 storage + 732 upper declarations, без пропусков и пересечений. | `EXACT_AST_COVERAGE_PASS`. |
| [coverage_storage.json](coverage_storage.json), [coverage_tags.json](coverage_tags.json) | Сопоставление исходных методов с общими LMX телами, исходными TODO и внешними зависимостями. | Полнота отображения; execution не утверждается. |
| [static_report.json](static_report.json) | Состав LMX, определённые имена/первые шаги путей, ограниченные delimiter/indentation checks, ссылки и Java hashes. | `STATIC_CHECKS_PASS`. |
| [source_locations_20261201.json](source_locations_20261201.json) | 1624 координаты объявлений/aliases после переноса строк и переименования локального `node` в `trieNode` в `MapKeyFind\find`; текущие хеши исходников и таблиц. | Ограниченная текстовая сверка; это не разрешение LMX-путей и не execution. |
| [p0_host_report.json](p0_host_report.json) | 10 220 комбинаций двух edits, 4096 наборов checkpoint, 6 исходных coordinate fixtures. | `HOST_ORACLE_PASS`. |
| [storage_cases.json](storage_cases.json), [tag_cases.json](tag_cases.json), [p0_cases.json](p0_cases.json) | Ожидания обычных LMX вызовов и интеграционных сценариев. | `NOT_RUN_PRODUCTION_LMX`. |

Из 1323 сопоставлений 1307 используют конкретные общие LMX операции,
8 отмечены `IMPLEMENTED_DRAFT`, 4 — `SOURCE_TODO`, 4 —
`EXTERNAL_DEPENDENCY`. Это не процент прошедших runtime-тестов.

## Повторить локальные проверки

Из корня `LMX/`:

```sh
sh docs/com.mtk.map/validation/run_host.sh "$TOOL" "$(mktemp -d)/static" static_check --report /tmp/static.json
sh docs/com.mtk.map/validation/run_host.sh "$TOOL" "$(mktemp -d)/coverage" check_coverage --report /tmp/coverage.json
sh docs/com.mtk.map/validation/run_host.sh "$TOOL" "$(mktemp -d)/p0" p0_host_oracle --report /tmp/p0_host.json
```

Команды перезаписывают только собственные JSON-отчёты. Первая не реализует
грамматику P0 и не проверяет TYPE/effect admission. Вторая сравнивает точные
source/class/method/line ключи. Третья проверяет модель вычислений dirty ranges
и checkpoint (host oracle, не P0); её Unicode-проверки читают уже существующие
parser fixtures.

Для [проверки исходников](static_check.lm2), [покрытия](check_coverage.lm2) и [модели P0](p0_host_oracle.lm2)
в Linux нужен Tool в переменной `TOOL`. [Сборщик](run_host.sh) принимает путь
к нему, новый каталог и имя проверки. Необязательный `--report` задаёт путь
относительно места запуска. Без этого параметра результат пишется в
`static_report.json`, `coverage_summary.json` или `p0_host_report.json` рядом с исходником.
[Чтение и вывод](host.lm2) используют пакет `check`, `cat`, `sha256sum` и `jq`
для форматирования JSON. Если покрытие не совпадает, программа печатает
отсутствующие и лишние ключи и оставляет прежний отчёт на месте.

[Шесть образцов](p0_coordinates.json) привязаны к прежнему выводу P0.
В `tests/parser/current/expectations.json` он теперь лежит в
`historical_expectation.stdout_exact`. Проверка сопоставляет этот архив
с координатами в байтах и символах исходных строк. Она не вызывает парсер
ядра 3 и не переносит на него ожидания старого ядра.

[Проверка черновиков](static_sources.lm2) собирает имена из `examples`,
`p0` и `src` до поиска неизвестных ссылок. Она игнорирует строки и комментарии
при проверке скобок и объявлений. [Проверка дерева](static_check.lm2)
использует GNU find и sort, сверяет локальные ссылки в Markdown и сопоставляет
состав каталога Java и хеши файлов с сохранённым манифестом.
Старые отчёты относятся к своим исходникам.

[MapJavaInventory.java](MapJavaInventory.java) — исходник извлечения AST.
Он вызывает `JavacTask.parse()` без подстановки отсутствующих внешних
библиотек и сохраняет объявления с исходными диапазонами. В нормализованном
inventory пути указывают `java_original/`, а тела представлены хешами;
полные тела находятся в сохранённом Java.

[OriginalMapProbe.java](OriginalMapProbe.java) компилируется вместе с
исходным `java_original/com/mtk/map` и его `i/`; `mtk/map` adapters с
отсутствующими зависимостями не входят в запуск. Фактические compiler/run
arguments и результаты сохранены в receipt; абсолютные пути в нём относятся
к проведённому запуску.

## Что нужно исполнять на полном ядре

Новые `.lmx` должны пройти production P0, общий translator/TYPE и затем
интерпретатор/native runtime. Сценарии вызываются обычным способом из уже
запущенного R0/Thread; имя case не заменяет entry. Новые P0 hooks требуют
подключения к существующему parser/builder.

В LMX-коде используются Message и явные состояния протокола. `synchronized`
принадлежит низкому уровню L2. Проверки сообщений должны подтверждать
правильные ответы, correlation/generation, сохранение событий, отсутствие
повторного эффекта и корректное завершение; они не являются поиском
«deadlock Message».
