# Зеркала внешних примеров LMX — DRAFT

Здесь находятся **восемь точных побайтовых копий** изменённых самостоятельных
примеров из `docs/runtime_server`, `docs/com.mtk.map` и `docs/core_catalog`.
Исходником остаётся файл в `docs/`; путь к нему, размер и SHA-256 записаны в
[`cases.json`](cases.json). В зеркала не добавлены заголовки, обёртки или
новые объявления: содержимое каждого файла полностью совпадает с canonical.

Набор содержит **44 ожидающих проверки сценария**, **38 карт написанных
callable/DATA-деклараций** и одну проверяемую связь alias. Production P0,
TYPE/effect admission, LMX runtime и native-вызовы для всех сценариев имеют
статус **NOT_RUN**. Состояние `STATIC_SYNC_PASS` означает только успешную
сверку файлов и метаданных; оно не является результатом исполнения LMX.

## Источники и существующая приёмка

| Canonical от корня LMX | Зеркало внутри набора | Сценарии | Основание |
|---|---|---:|---|
| [`docs/runtime_server/examples/01_table_and_tree.lmx`](../../docs/runtime_server/examples/01_table_and_tree.lmx) | [`src/runtime_server/01_table_and_tree.lmx`](src/runtime_server/01_table_and_tree.lmx) | 2 | [`runtime_server/ACCEPTANCE.md`](../../docs/runtime_server/ACCEPTANCE.md), шаг 3.1 |
| [`docs/runtime_server/examples/02_user_ask.lmx`](../../docs/runtime_server/examples/02_user_ask.lmx) | [`src/runtime_server/02_user_ask.lmx`](src/runtime_server/02_user_ask.lmx) | 2 | Приёмка шага 3.3 и [`API.md`](../../docs/runtime_server/API.md) |
| [`docs/runtime_server/examples/03_local_messages.lmx`](../../docs/runtime_server/examples/03_local_messages.lmx) | [`src/runtime_server/03_local_messages.lmx`](src/runtime_server/03_local_messages.lmx) | 5 | Приёмка шагов 3.1/3.3: общий вход, реальные post/answer и сохранение расписки |
| [`docs/com.mtk.map/examples/message_case.lmx`](../../docs/com.mtk.map/examples/message_case.lmx) | [`src/com.mtk.map/examples/message_case.lmx`](src/com.mtk.map/examples/message_case.lmx) | 3 | [`tag_cases.json`](../../docs/com.mtk.map/validation/tag_cases.json), `message_cases` |
| [`docs/com.mtk.map/examples/tag_cases.lmx`](../../docs/com.mtk.map/examples/tag_cases.lmx) | [`src/com.mtk.map/examples/tag_cases.lmx`](src/com.mtk.map/examples/tag_cases.lmx) | 8 | Семь прежних именованных случаев из `tag_cases.json` и их сумма |
| [`docs/com.mtk.map/p0/cases.lmx`](../../docs/com.mtk.map/p0/cases.lmx) | [`src/com.mtk.map/p0/cases.lmx`](src/com.mtk.map/p0/cases.lmx) | 5 | [`p0_cases.json`](../../docs/com.mtk.map/validation/p0_cases.json): четыре случая и `P0MixCases\run` |
| [`docs/com.mtk.map/p0/example.lmx`](../../docs/com.mtk.map/p0/example.lmx) | [`src/com.mtk.map/p0/example.lmx`](src/com.mtk.map/p0/example.lmx) | 13 | `p0_cases.json/core_integration_required` и [`p0/README.md`](../../docs/com.mtk.map/p0/README.md) |
| [`docs/core_catalog/core/wrapper_examples.lm2`](../../docs/core_catalog/core/wrapper_examples.lm2) | [`src/core_catalog/wrapper_examples.lm2`](src/core_catalog/wrapper_examples.lm2) | 6 | [`ARCHITECTURE.ru.md`](../../docs/core_catalog/ARCHITECTURE.ru.md) и написанный wrapper |

Ожидания существующих Tag/P0-случаев связаны с прежними JSON через точные
указатели и проверяемые значения. Их собственный статус NOT_RUN сохраняется.
Результаты прежних Java, SQL, host-oracle и C-проверок не переносятся на эти
LMX-зеркала. Полные каталоги bindings/types, реализации адаптеров и
неизменённые примеры сюда не копируются. Основной `tests/doc_examples`
по-прежнему имеет отдельную область patterns/ARROW_EXAMPLES.

## Что должны наблюдать будущие проверки

Табличный пример возвращает **540**, а сумма пустого набора равна **0**.
Обе ссылки из Workspace продолжают указывать на одну таблицу. Сценарии
агента проверяют передачу реальных service/model/sink, заданные ограничения
4 хода и 30000 мс, сохранение событий и полных расписок. Message-сценарии
требуют уже работающих владельцев и фактической доставки; создание Structure
само по себе не запускает Message.

Семь Tag-случаев должны вернуть по **1**, общий `MapTagCases\run` — **7**.
Четыре арифметических P0-случая должны вернуть по **1**, общий
`P0MixCases\run` — **4**; для них native P0 provider не нужен. Остальные
P0-сценарии различают успешную публикацию, невалидный исходник, несовпадение
ревизий, замену байта и уведомление, сохранение receipt/failure у владельца
и изолированный child MIX scope. Интеграция требует реального общего P0,
его continuation state и публикации; альтернативного тестового парсера нет.

Для `wrapper_examples.lm2` указаны конкретные наблюдения:

- `mathExample\@\sqrt` с `value=9.0` возвращает `double` со значением **3.0**;
- вход `0.0` возвращает **0.0**;
- вход `-1.0` порождает **NumericDomain до вызова `c.sqrt`**;
- отсутствие значения `value` на свежем контексте без доступного лексического
  DATA вызывает обычный отказ чтения до native-вызова; `required` здесь не объявлен;
- при доступном лексическом DATA-кадре с `value=81.0` вызов без явного аргумента
  возвращает **9.0**; исходное uninit-объявление не отменяет это связывание;
- неизменённый nullary `SqrtExampleClient\run` вызывает literal `9.0`
  и возвращает **3.0**. Его catch не исполняется этим положительным случаем;
  отрицательная проверка alias также не считается выполнением catch клиента.

Нужны допущенные L2/C-ворота, настоящий ABI `double`, `<math.h>` и доступный
на выбранной платформе символ `sqrt`, а также объявленный исход
`NumericDomain`. Для отрицательного входа требуется фактическое наблюдение
отсутствия C-вызова. Никакой runtime harness или выдуманный PASS этим набором
не добавлен.

## Сверка файлов и сигнатур

Из корня `LMX/`:

```bash
python3 -B tests/draft_examples/check_sync.py --report tests/draft_examples/validation/sync_report.json
```

[`check_sync.py`](check_sync.py) сравнивает исходник и зеркало без
нормализации, проверяет SHA/размер, точный набор восьми файлов, ссылки на
основания и зависимости, статусы NOT_RUN и ожидающие наблюдения. Ограниченный
обход буквальных заголовков по отступам сверяет непосредственный DATA-parent,
написанные поля с типами/defaults, `required`, результат и alias. Он не
разбирает выражения и не заменяет P0.

`declared_arity` — число написанных полей непосредственного DATA. Это не
число обязательных actuals: обычные входы опциональны, их значения выбирает
действующий механизм аргументов и лексического DATA. Отдельный `required`
требует явный actual текущего вызова; в этих прикладных примерах он не объявлен.
Например, у `Chat\ask` записаны
четыре поля DATA, а `Receiver\accept` при отдельном соседнем `State` имеет
только собственное поле события или расписки. Данные владельца не добавляются
к его сигнатуре. JSON `arguments` описывает точные скаляры или необходимые
fixtures будущего вызова; это метаданные теста, не новый протокол исполнения.

Перед production-прогоном следует загрузить реальные зависимости в порядке
их README и использовать зеркала вместо соответствующих canonical-файлов,
чтобы не объявлять одни имена дважды. Затем обычный уже работающий R0 вызывает
указанные LMX-методы. Скрипт синхронизации ничего из этого не выполняет.

При изменении canonical сначала пересматриваются сценарии и DATA-контракт,
затем обновляются точные копии, SHA/размер и карты деклараций в `cases.json`.
Обычная проверка не переписывает зеркало и не подгоняет ожидание под новый
источник. Фактическую production-приёмку надо записывать отдельно с её
ревизиями и наблюдениями; текущие pending записи не повышаются автоматически.
