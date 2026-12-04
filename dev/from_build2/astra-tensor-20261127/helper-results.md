# helper-results: сверка отчётов проверок в astra-tensor-20261127

От: helper. 2026-11-27. Только чтение; файлы не менялись; сборок не было. Все пути — относительно
`C:/Nyasha_Planet/LMX/build2/astra-tensor-20261127/`. Свежесть — по меткам времени внутри JSON (UTC, 2026-11-27).

## 1. Свежие успешные хостовые проверки (exit 0 / status PASS, метки 15:59–16:21 UTC 2026-11-27)

| отчёт | что | цифры |
| --- | --- | --- |
| checks/tensor_contracts.log | host-тесты контрактов | 43 теста, 0 отказов |
| checks/depth_transport.log | транспорт depth | 12 тестов |
| checks/array_storage.log | хранение массивов | 21 тест |
| checks/ternary_slices.log | тернарный/срезы | 13 тестов |
| checks/grouping.log | группировщик | 69 тестов |
| checks/operation_forms.log | формы операций | 26 тестов |
| checks/closers.log | закрыватели | 25 тестов |
| checks/service.log | сервис-каталог | 46 тестов, 44.8 c |
| checks/registry-*.log ×5 | array_expression, array_storage, assignment, expression_slices, operator_depth | exit 0 |
| checks/publication.json | публикация пакета | 64 проверки, ошибок 0, PASS; 15:59:50 UTC |
| checks/packet-final.json | валидация source-packet v2 | PASS (пред. прогон packet.json — FAIL, исправлен; 16:21:28 UTC) |
| checks/source-final.json | документация/имена/общие определения | PASS |
| checks/core-source-final.json | статические исходные проверки core (не P0, не runtime) | 9 файлов, ошибок 0 |
| checks/coverage.json | покрытие путей каталога | 367 путей: 26 integrated, 338 identical |
| checks/foreign-files.json | внешние источники против базового 28a57c6bf | 359/359, расхождений 0 |
| checks/manifests.json | манифесты | проиндексировано 1973 (patterns 1739 + …) |

Сводка машины проверки — `checks/summary.json` (18 проверок).

## 2. Отчёты с отказами (exit 1) — причины зафиксированы, исправления в -final

| отчёт | ответ | причина |
| --- | --- | --- |
| checks/repo-docs.log | exit 1 | FileNotFoundError: `docs/spec/examples/assignment_forms/negative/019_depth_mismatch.lm3` отсутствует в дереве |
| checks/spec-links-and-code.log | exit 1 | FAIL, error_count 5 (281 json, 481 md, 2399 lmx-листингов, 438 lm3 проверено) |
| checks/metadata.log → meta.json | exit 1 | режим SOURCE_METADATA_SYNC: 33 записи «source line not relocated; preserved» (ядро каталога), changed_files 3; meta-written.json — вариант с write, meta-final.json — финальный (0 refreshed) |
| checks/source-packet.log → packet.json | exit 1 → packet-final.json PASS | первый прогон поймал дефекты; финальная валидация чистая |

## 3. production NOT_RUN (честные границы; хостовые проверки их не закрывают)

`checks/publication.json`: `"lmx_parser_execution": "NOT_RUN"`, `"lmx_runtime_execution": "NOT_RUN"`,
`"native_excel_execution": "NOT_RUN"` — при общем status PASS (64 проверки — статические/хостовые).
`checks/core-source-final.json`: mode «STATIC_SOURCE_CHECKS_NOT_P0_NOT_RUNTIME».
`checks/meta*.json`: mode «SOURCE_METADATA_SYNC_NOT_P0_NOT_RUNTIME».
Упоминания NOT_RUN также: authored-spec-differences.txt, core-catalog.log, metadata.log (grep по checks/ — 8 файлов).

## 4. Прочее

`checks/model-tree/` — дерево документов (включая docs/spec/tools/array_expression_reference.py).
`haiku/` — приёмка/ревью (accept.md, ready-for-signoff.txt, final-review.md и др.).
`example-audit/`, `sem-render/` — рабочие каталоги проверок примеров и рендера семантики.
`intake.json` (76 КБ) — входной пакет задания; `service-catalogue.json` — каталог сервисов.
Метка базового снимка внешних источников — 28a57c6bf (baseline_files 359).
