# acoustic:liquid_dsp

[Первичный LMX-каталог](../catalog/acoustic_liquid_dsp.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio\dsp](../bindings/audio.lm2#L5157).

Версия: `1.8.3`.
Записей: **2610**; кандидатов вызова: **2390**; scalar prototypes: **0**.

Пакеты: `audio\dsp`.
CMake: `LMX::liquid_dsp`.

| Категория | Записи |
|---|---:|
| callback | 12 |
| function | 2393 |
| function_macro | 194 |
| template | 11 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Матричный профиль — проверка 2026-11-28

Dense real/complex и sparse families реально включены в `LMX::liquid_dsp`. У pinned версии `matrixcf_trans` выполняет adjoint, `matrixcf_hermitian` — transpose без conjugation. `div` считает правое произведение с inverse; HTML-описание порядка устарело. Solver/QR/LU ограничения и воспроизведённая потеря status описаны в обзоре.

[Точные ограничения, альтернативы и существующее подключение](../matrix/README.ru.md#liquid) · [LMX-профили и ссылки на CODE](../matrix/backend_profiles.lmx) · [Результаты ограниченных native-проб](../matrix/validation_report.json).

Статус `[op]`/LMX runtime остаётся `NOT_RUN`; native host probe и проверка CMake-adapter учитываются отдельно. Полные C-сигнатуры выше сохраняются без переименования.

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/acoustic_liquid_dsp.lmx) описывают все **2610** записи этого компонента. Для **2390** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Уточнение native-допуска — 30 ноября 2026

В выбранной сборке 41 сохранённых деклараций этого компонента не предоставляют вызываемую реализацию. Они остаются в каталоге с прежними ID и C-сигнатурами; native shim возвращает `LMXC_REVIEW_REQUIRED` и не содержит включаемой ветки вызова недоступной функции.

- `liquid_vectorcf_init`: `declared_unimplemented`.
- `liquid_vectorcf_pnorm`: `declared_unimplemented`.
- `liquid_vectorcf_sumsq`: `declared_unimplemented`.
- `liquid_vectorf_init`: `declared_unimplemented`.
- `liquid_vectorf_pnorm`: `declared_unimplemented`.
- `liquid_vectorf_sumsq`: `declared_unimplemented`.
- `modem_copy`: `declared_unimplemented`.
- `poly_findroots_bairstow`: `declared_unimplemented`.
- `poly_findroots_durandkerner`: `declared_unimplemented`.
- `polyc_findroots_bairstow`: `declared_unimplemented`.
- `polyc_findroots_durandkerner`: `declared_unimplemented`.
- `polycf_findroots_bairstow`: `declared_unimplemented`.
- `polycf_findroots_durandkerner`: `declared_unimplemented`.
- `polyf_findroots_bairstow`: `declared_unimplemented`.
- `polyf_findroots_durandkerner`: `declared_unimplemented`.
- `resamp_cccf_get_scale`: `outside_selected_profile`.
- `resamp_cccf_set_scale`: `outside_selected_profile`.
- `resamp_crcf_get_scale`: `outside_selected_profile`.
- `resamp_crcf_set_scale`: `outside_selected_profile`.
- `resamp_rrrf_get_scale`: `outside_selected_profile`.
- `resamp_rrrf_set_scale`: `outside_selected_profile`.
- `symtrack_rrrf_adjust_frequency`: `declared_unimplemented`.
- `symtrack_rrrf_adjust_phase`: `declared_unimplemented`.
- `symtrack_rrrf_create`: `declared_unimplemented`.
- `symtrack_rrrf_create_default`: `declared_unimplemented`.
- `symtrack_rrrf_destroy`: `declared_unimplemented`.
- `symtrack_rrrf_execute`: `declared_unimplemented`.
- `symtrack_rrrf_execute_block`: `declared_unimplemented`.
- `symtrack_rrrf_get_bandwidth`: `declared_unimplemented`.
- `symtrack_rrrf_get_beta`: `declared_unimplemented`.
- `symtrack_rrrf_get_ftype`: `declared_unimplemented`.
- `symtrack_rrrf_get_k`: `declared_unimplemented`.
- `symtrack_rrrf_get_m`: `declared_unimplemented`.
- `symtrack_rrrf_get_modscheme`: `declared_unimplemented`.
- `symtrack_rrrf_print`: `declared_unimplemented`.
- `symtrack_rrrf_reset`: `declared_unimplemented`.
- `symtrack_rrrf_set_bandwidth`: `declared_unimplemented`.
- `symtrack_rrrf_set_eq_cm`: `declared_unimplemented`.
- `symtrack_rrrf_set_eq_dd`: `declared_unimplemented`.
- `symtrack_rrrf_set_eq_off`: `declared_unimplemented`.
- `symtrack_rrrf_set_modscheme`: `declared_unimplemented`.

Точные исходные позиции, причины и ссылки на реализацию/выбранный профиль: [реестр допуска](../validation/native_admission_findings_20261130.json). Отсутствие символа в одной библиотеке само по себе не было основанием для этого решения: header-only, macro и платформенные варианты проверялись отдельно. Будущий иной профиль требует собственной проверки. Исполнение LMX остаётся `NOT_RUN`.
