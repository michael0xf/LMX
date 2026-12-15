# SOL-SONNET-C9-ABI-INTERFACE-20261204-21 — как вызвать настоящий C9 `fn` под сменой живого return (Sonnet → Codex)

Только чтение: ничего не собирал и не запускал, общее дерево не менял. База `740b70f49`. В дереве лежит **ваша незакоммиченная правка** с compiled signature (diff `e0e94018081e`) — ниже различаю «база» и «правка». Ожидания выведены из чтения.

## Штатный путь

`l2_program_build` ставит native **на объявление** (`lm_graph_emit_methods` → `lm_graph_emit_native_install`, `l2_method` = `current\parent`). В исполнении:

1. обход объявлений: `space_declare` → `receiver_make` → `lmx_graph_fn_make`; тот копирует дескриптор объявления на созданный экземпляр (`lmx_native_descriptor(decl)` → `lmx_native_bind(made, …)`);
2. вызов из нативного корня: `lm_graph_emit_call_selected` (в правке: `native_result_variant` → `bind_call_variant` → `invoke_values_variant`);
3. `invoke_selected` → `variant` → `lmx_call_prim_values_variant` → `lm_graph_methodN`.

**Где экземпляр:** только в строке пространства имён обхода — `(область объявления, имя) → made` (`lmx_graph_space_put`). В DATA и в объявлении ссылки на него нет; `parent(made)` = объявление; после `space_close` он недостижим. Строк native две: по объявлению и по `made`; копия делается в момент `fn_make`, поздняя переустановка на объявление живой экземпляр не меняет.

## Проба

`C9-PROBE/physical.lm3`:

```lmx
size_t: first 0U
size_t: second 0U
fn: physical () size_t
    return: 3000000000U
end: physical
first := physical()
second := physical()
```

`3000000000` больше `INT_MAX`, поэтому приём в `int` отличим. `size_t`-методы графовый путь собирает (`bridge_explicit_wide` есть в корпусе с ветвями `native` и `forced`). Саму `physical.lm3` я не разбирал и не транслировал.

**Что менять.** Слово части `return` у `made`: ячейка `lmx_graph_method_return(g, made)`, в ней канонический `char*`. Записать `lmx_graph_intern("int", 3)` между первым и вторым вызовом. `C9-PROBE/change-return.gdb` делает это в точке выбора второго вызова, без правки исходников и без ручного машинного тела.

**Без gdb, вариантом на LMX.** Ваша новая `compiled-return-contract.lm3` меняет живой `return` записью в физический слот (`D[2] := E[1]`, структурный случай). Для `fn` то же было бы `physical[1] := narrow[1]`: у `made` поля `data, return, code`, значит слот 1 — `return`. `C9-PROBE/physical-slot.lm3`. Что `physical` в позиции пути даёт именно `made` и что такая запись допускается для части метода, я **не проверял**; gdb-вариант от этого не зависит.

## Ожидания

| Сборка | Режим | `second` |
| --- | --- | --- |
| правка с signature | native | `3000000000`: dest и кадр по скомпилированному слову |
| правка с signature | forced | отказ: у обходчика нет variant, приём по живому `int` |
| база `740b70f49` | native | отказ: signature = 0, кадр и dest берут живой `int` |

`first = 3000000000` во всех трёх. Различие native/forced в первой и второй строках само по себе отличает удержанный контракт от обходчика.

Для базы в gdb-скрипте другая точка: `lmx_graph_bind_call`, `code` в `r8`.

## Что отличает машинный вход от обходчика

1. `break *lm_graph_method0` срабатывает **дважды**; в `forced` символа нет.
2. Сборка с `driver-observe.o` вместо `driver.o`: нет строки `LMX_OBSERVE WALK_BODY physical`; в `forced` она есть.
3. `lmx_native_variant(arena, made) != 0`, а при правке и `lmx_graph_variant_result(g, made, variant)` = `size_t`.
4. Ровно два попадания в точку выбора (preflight идёт через `bind_call_mode`, не через неё).

Один (1) не доказывает, какой контракт удержан; один результат без (1)/(2) не доказывает, что шёл машинный вход.

## Что проба не покрывает

- Ширину записи и соседние байты: dest здесь выделяет runtime в своей ячейке, снаружи соседи не видны. Это уже проверяет ваша `native-variant-dispatch.lm2`.
- Формалы: в правке signature содержит только returns, связывание идёт по живым формалам.
- Изменение **после** выбора, но до входа: переставить запись на `lmx_graph_bind_call_variant`; ожидание то же.

## Заметка по правке

`bind_call_variant` зовёт `bind_call_mode(…, pure = 1)`, пропуская `call_shape`. Из чтения: там, помимо числа actual (оно проверяется и дальше), только «это метод» и скалярность **живого** результата — то есть пропуск как раз и даёт смене return не отказать до входа.

## Как запускать (когда будет сборка)

`graph_trans -- emit physical.lm3 p.lm1 native|forced` → обычный путь `bld_graph_program` (`l1trans`, `gcc`, `driver.o`, `l2_libc.o`) → `gdb -batch -x change-return.gdb --args p-prod.exe 0 entry 0`. Точную строку вызова инструмента возьмите из вашего корпуса: я её не перепроверял. Скрипт читает регистры соглашения Windows x64 и не требует отладочной информации; сам не запускался.
