# Шаг `p\b` через указатель в поле группы с головой, 228 (origin/main eddcac239)

Таблица [POINTER-GROUP-228.tsv](POINTER-GROUP-228.tsv): 17 шагов. Просмотрено: `lmx-dev/libraries`, `docs/com.mtk.map`, `tools/lm3`, `tools/lmx_dev`, `tools/astra_mcp`, `docs/runtime_server`, `docs/core_catalog` (`.lm2`, `.lmx`), `html/` и `docs/spec`, `tests/doc_examples` (примеры — только блоки кода в `.md`); дополнительно `lmx-dev/kernel-3` и `src/` (запускаемый код ядра, не в перечне).

## Итог: шаги `p\b` через указатель в поле группы с головой

| Папка | Файлов | Шагов | Что |
|---|---:|---:|---|
| `lmx-dev/kernel-3/kernel` | 102 | **0** | ядро |
| `lmx-dev/kernel-3/programs` | 507 | 5 | программы-примеры `block_computed_behind`, `field_path_null`… (`q\x`, `b\b`) |
| `lmx-dev/kernel-3/tests` | 1492 | 6 | `block_pointer_call`, `block_pointer_field` (`p\b`) |
| `src/tests` (копия) | — | 6 | те же файлы, копия самосборки |
| `lmx-dev/libraries`, `docs/com.mtk.map`, `tools/lm3`, `tools/lmx_dev`, `tools/astra_mcp`, `docs/runtime_server`, `docs/core_catalog`, `html/`, `docs/spec`, `tests/doc_examples` | — | **0** | ни одного |

**В работающем коде вне тестов и программ ядра шагов нет.** Все шаги — в тестах и программах `kernel-3` и в копии `src/tests`. Программ, которые работают вне ядра (mix, lmx_commander, pair, loader), шагов нет.

## Структуры, которые держат указателем и которые объявлены группой с головой (пункт 1)

- `lmx-dev/kernel-3`: `Box` (block_pointer_call, block_pointer_field), `S` (block_computed_behind), `Body` (field_path_null, field_read_group), `Grid` (array_length_*, указатель `link`, шагов нет), `SljitEmit` (sljit_emit, шагов нет), `one` (method_ref_*, шагов нет).
- `docs/com.mtk.map`: `CommanderTools` (player.lm2:173, tests/tools.lm2:38), `Chain` (http/shared/secure/registry.lm2:41) — шагов нет.
- `docs/spec` и `tests/doc_examples` (примеры): `RxSelectAt`, `apply`, `split` — шагов нет.

## Что это значит для 228

Шаги из таблицы — формы, которые 228 отвергнет (`p\b` вместо `p\int\b`). Строки приёмки, которые их проверяют, меняются:
- `block_pointer_call` (ожидание 68) и `block_pointer_field` (ожидание 69) — их `p\b` надо записать `p\int\b`;
- `field_read_group` (ожидание 24) — `b\b` и `Body\int\b` уже записаны через голову, но `b\b` в начале — шаг, который надо переписать;
- `block_computed_behind` (строка `refused:15`) — отказ уже есть, по этой строке 228 ничего не меняет.

## Как считалось

- Группа с головой: строка `ТИП:` с именами на той же строке или с вложенными именами, у которых не меньше двух полей; ТИП — примитивный (`int`, `double`, `char`, `size_t`, …).
- Владелец группы — ближайшая структура выше по отступу. Указатель: `имя :@Тип` (объявление, вход, поле). Тип — структура из того же файла; если в файле её нет, то только если такая структура с группой одна во всём перечне.
- Шаг — первая ступень `имя\поле`, где `имя` — указатель, объявленный выше в том же файле; в примерах `.md` — только блоки кода.

## Ограничения

- Только первая ступень пути: `p\read\it()`, `p\a\b` проверяются по первой ступени.
- Указатели через `(cast: ...)`, через функции-возвраты и через переменные других файлов не связываются: такой шаг останется без строки.
- Структуры с одним полем в группе не считаются (по условию «одно поле не группа»).
