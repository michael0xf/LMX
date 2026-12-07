# Пробы журнала приёмки первого пункта (H28)

Все пробы переводят LMX в C и считают выдачу. C-компилятор и запуск программ в них не используются:
нативные прогоны — это строки [VERIFICATION](../../../../kernel-draft/VERIFICATION.md), их выполняет WSL.

Проба запускается из корня экспорта бутстрапа на нужной ревизии, поэтому результат относится к этой ревизии.

## Экспорт ревизии

```bash
git archive --format=tar <commit> lmx-dev/bootstrap | tar -x -C <dir>
```

## Astra: основная проба («Одна команда», пробы 1–5)

Скрипт — команда из [astra-reproductions](../../../../review/2026-12-07-astra-reproductions.md) (раздел «Одна команда»).
Единственное отличие проверено построчным diff: `abi=` передаётся в `analyze` только тогда, когда функция его принимает
(с `c8a6a37ba` `analyze` требует `abi`; раньше параметра не было).

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/astra_probe_abi.py
```

Вариант для второй модели ABI — `astra_probe_llp64.py` (единственное отличие — `llp64`):

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/astra_probe_llp64.py
```

Метки: `actuals_1`…`actuals_4`, `pointer_1`…`pointer_4`, `axis`, `callee_1`…`callee_5`, `lexical`, `callback`.

## Astra: выдача callback и счёт

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/astra_callback_c.py
python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/count_callback.py <dir>/callback_full.c
```

`astra_callback_c.py` — тот же скрипт, что и `astra_probe_abi.py`, но сохраняет полный C метки `callback`
в `callback_full.c` в каталоге экспорта. `count_callback.py` считает вызовы имён, которые отслеживает Astra.

## Fable: счётчики по коммитам

Из корня репозитория:

```bash
bash lmx-dev/redesign/haiku/first-item/probes/counters.sh <OUTDIR> <commit> [<commit> ...]
```

Для каждого коммита скрипт экспортирует бутстрап, переводит `lmx-dev/review/fable-20261207/calls.lm2`
через `probes/emit_abi.py` и считает `measure_c.py` (сам файл не изменён). `emit_abi.py` — `emit.py` из
`lmx-dev/review/fable-20261207/` с тем же изменением `abi=`, что и у пробы Astra (проверено diff).

## ABI: протяжённость, зависящая от модели данных (ASTRA-05)

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/abi_extent.py MODEL TARGET_OS
```

`MODEL` — `lp64` или `llp64`, `TARGET_OS` — `linux` или `win`. Скрипт переводит объявление `[4294967295UL + 2UL]int: a`
и печатает протяжённость, которую вычислил транслятор, и вызов `lm_array` в выдаче. С суффиксом `U` (как в пробе 3)
модели не различаются: `unsigned int` 32-битный в обеих, поэтому здесь `UL`. Результаты — в разделе «Пример ABI»
журнала.

## Фикстура с условным оператором (F5)

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/fixture_translate.py \
    'probe\run' lmx-dev/bootstrap/tests/fixtures/conditional_statements.lm2
```

Переводит фикстуру с точкой входа теста (`ENTRY` в `lmx-dev/bootstrap/tests/test_bootstrap.py`).
До `32388f762` фикстуры в дереве нет: для сравнения её копируют из `HEAD` в каталог экспорта старой ревизии.
Сам репозиторий при этом не меняется.

## Пробы Астры для цели win (ASTRA-04, ASTRA-06; H30)

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/astra_probe_target.py lp64 linux
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/astra_probe_target.py llp64 win
```

Это копия [пробы Астры](../../../../review/2026-12-07-astra-reproductions.md), у которой модель и цель берутся из командной строки;
источники и метки те же. Выдача C по метке `callee_*` — строки вызовов после `C_EMITTED`.

## Сырой указатель и предел `sys\c\callback` (A2, H30)

```bash
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/typing_raw_pointer.py
cd <dir> && python -B <repo>/lmx-dev/redesign/haiku/first-item/probes/callback_in_wrapper.py
```

`typing_raw_pointer.py`: сырой указатель `@` в типизированный параметр группы принимается без приведения.
`callback_in_wrapper.py`: оператор `sys\c\callback` внутри обёртки без объявленной сигнатуры метода отвергается
(`sys\c\callback needs a declared method signature`).

## Что не делается здесь

- Нативная компиляция и запуск C (WSL): только строки VERIFICATION.
- Сверка по коммиту, которого нет в экспорте: экспорт делается отдельно для каждой ревизии.
