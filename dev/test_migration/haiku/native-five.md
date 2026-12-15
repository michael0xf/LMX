# Пять нативных файлов tests/l2 — класс B (правило 30, Codex через Соннета, 6adc2d133)

База: коммит 2b3f59f0a. Файлы не регистрируются в `tests/l2/suite.tsv` (колонка «зарегистрирован» — «не зарегистрирован»).
Ни одна команда инструмента их не переводит и не запускает: `selfbuild/README.md:769` — «translated by no command of
the tool and is left as it was». Ниже для каждого файла: потребители, контракт C, способ запуска, утверждения.
Все пять оставлены без переписи (класс B). Прогонов не было.

Общее для всех пяти: вход C — `fn: main` с C-сигнатурой, вспомогательные `fn` с C-указателями (`@: c.LmxArena`,
`@@: argv char`). Тело читает `c.*` вызовы, которые правило 8 не трогает. Потребители по аудиту
`docs/tasks/29-Nov-2026-2/LMX/tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.json`: записи `baseline_sha256` совпадают с
текущими байтами (`byte_identical_to_uploaded_baseline: true`).

## 1. `tests/l2/native_closure_values.lm2`

- Байты: 600 строк, SHA-256 `0ac54a83a42aa0748911af049094191955beeffa989f8c9ccd025ee6d136bda0`.
- Потребители: `selfbuild/inputs.list:106` и `selfbuild/inputs.sha256:106` (копия selfbuild, SHA-256
  `9d7c663d…`); `optimization_design_from_fable.md:1063` — fixture `native_closure_values` среди вызывающих (ядро,
  driver, эмиттеры); `steps/closure-map.md:395`, `:416` — inherited snapshot 225/226, не равен canonical (all78 не заявлен).
- Контракт C: `fn: main (int: argc; @@: argv char) int` (строка 576); 13 верхнеуровневых `fn`, 90 `@`-объявлений.
- Способ запуска: нет (ни `suite.tsv`, ни команды инструмента).
- Утверждения: возвращаемое значение `main` (в `suite.tsv` не записано); 24 строки `c.printf`; inherited snapshot
  225/226 — отдельное сравнение, не утверждение.

## 2. `tests/l2/child/reserve_values.lm2`

- Байты: 108 строк, SHA-256 `b50daddfa46690a0a41098ffb268601c7431982ad95fd53c2406acdc3189730a`.
- Потребители: `LEGACY_CALL_DATA_AUDIT_2026-11-29.json:557`; `BINDING_REVISION_2026-11-29.md:114` (комментарий
  «private prefix» — внутренний префикс C-конструктора).
- Контракт C: `fn: main (int: argc; @@: argv char) int` (строка 22); возвращает `failed` (строка 108); `child_binding`
  (строка 7) и `child_parent` (строка 16) — C-указатели.
- Способ запуска: нет.
- Утверждения: возвращаемое `failed` (ожидание 0); 4 строки `c.printf` (102, 103, 104, 107); внутренние счётчики
  `failed` (строки 56, 63, 65, 73, 79, 90, 95, 101, 106).

## 3. `tests/l2/mail/post_transport.lm2`

- Байты: 162 строки, SHA-256 `d117cc22f61552a4309fdabc1450a1ff442cca7758a585692a08144af9de26d1`.
- Потребители: `LEGACY_CALL_DATA_AUDIT_2026-11-29.json:1072`.
- Контракт C: `fn: main () int` (строка 33) — без `argc`/`argv`; вспомогательная `fn: post_produce (@: raw void) ulong`
  (строка 8).
- Способ запуска: нет.
- Утверждения: возвращаемое значение `main`; 3 строки `c.printf`.

## 4. `tests/l2/manager/running_values.lm2`

- Байты: 85 строк, SHA-256 `645221232c11cb70c71291c665d1255bf9f590f06d92bf90fa74d63245fbd928`.
- Потребители: `LEGACY_CALL_DATA_AUDIT_2026-11-29.json:1169`.
- Контракт C: `fn: main (int: argc; @@: argv char) int` (строка 36); `lane_body` (строка 10), `lane_thread` (строка 24).
- Способ запуска: нет.
- Утверждения: возвращаемое значение `main`; 2 строки `c.printf`.

## 5. `tests/l2/call/status_transport.lm2`

- Байты: 93 строки, SHA-256 `b565e648a35cdc62a78c68adb0a18eb5198f2085bab41c28a3f579fefe0bc9f2`.
- Потребители: `LEGACY_CALL_DATA_AUDIT_2026-11-29.json:334`.
- Контракт C: `fn: main () int` (строка 41) — без `argc`/`argv`; `status_entry` (строка 8), `status_fields` (строка 24),
  `status_program` (строка 37).
- Способ запуска: нет.
- Утверждения: возвращаемое значение `main`; 3 строки `c.printf`.

## Что нужно решить (вопрос Q15 закрыт классом B; эта запись — данные для решения)

Переписать C-вход `main` в области нельзя без формы для C-сигнатуры; запуск этих файлов тоже не зарегистрирован.
Поэтому класс B. Решение о способе запуска (регистрация в `suite.tsv` или отдельная команда) — за Codex.
