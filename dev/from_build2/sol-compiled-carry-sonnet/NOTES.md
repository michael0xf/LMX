# SOL-SONNET-CARRY-PROOF-20261204-24 — замена и сборка регистрации позднего вложенного вызова (Sonnet → codex)

Только чтение: ничего не собирал и не запускал, отслеживаемые файлы не трогал. `HEAD` `76bced702`. `carry.lm3` и `fixture_replace.c` — черновики.

## Что есть сейчас (из чтения)

- Variant держат: `eval_call_value`, порождённый прямой вызов, `call_explicit`, структурные входы.
- **Путь отбора не держит.** `eval_selected` → `select_call` → `call_selected` → `invoke_values` (без variant) → `invoke_selected` ищет `lmx_native_variant` **после** всех actual.
- Carry хранит на actual два слота `{chosen, inner_carry}` (`described_value`), variant в нём нет; `carried_value` → `call_selected(code, args, inner_carry)`.
- `outer(first(), later(x))` идёт именно этим путём: actual с эффектом.

Поэтому проба на `76bced702` должна **падать**: `later` войдёт по новой регистрации, прежний variant будет собран. И у самого `outer` пара тоже выбирается после actual и связывается по живым формалам.

## Минимальная машинная проба

Обычный языковой путь, только настоящие порождённые входы; ручного машинного тела нет.

1. `carry.lm3`, вход `Trial`: `outer(first(), later(Wide\value))`.
2. `graph -- emit-check … native 1 Trial`, как в `check_argument_trial`.
3. Метки по слотам корня: `first` 2, `later` 3, `other` 4 (`l2_method: … get_in(l2_g, lmx_call_code, NU)` → `lm_graph_signature(K)`).
4. `stamp_method` для `later` (`ENTRY-LATER`) и `other` (`ENTRY-OTHER`).
5. Так же вставить в начало `lm_graph_method` у `first`:
   `if: fixture_replace(lmx_call_arena, lmx_call_code) != 0` / `return: 1`;
   прототип — в `ADAPTER` перед `fn: l2_program_qualified_count`:
   `fn: fixture_replace (@: LmxArena arena; @: Lmx code) int`.
6. `fixture_replace.c` собрать теми же `cc` (`-I stage/headers`) и передать в `compile_image(…, "fixture.o")`. Все нужные функции есть в `driver.o` и объявлены в `headers/l2src`.

`other` намеренно той же формы и того же ABI, что `later`: чужое тело, исполненное над CODE `later`, не должно ничего портить. **Решают метки, а не значение.**

| Наблюдение | `76bced702` | после переноса пары в carry |
| --- | --- | --- |
| `HELD` | 0 | 1 |
| `ENTRY-LATER` | 0 | 1 |
| `ENTRY-OTHER` | 1 | 0 |
| `Seen\result` | не показатель | 3000000000 |

Ожидания выведены из чтения.

## Сборка мусора

- `lmx_gc_collect(arena, lmx_thread_current())` — тот же приём, что `eg_lang_collect` в `tests/dyn/execution_gc_roots.lm2`; на `arena\simple != 0` он ничего не делает и отвечает OK, поэтому проверка и сирота.
- Перепривязать надо **и экземпляр, и объявление**: `fn_make` копирует тот же дескриптор, и строка объявления удержала бы старый variant — проба прошла бы без всякого удержания в carry.
- Что `lmx_range_cell_pool` даёт 0 для собранной Structure-сироты, я не проверял; если даёт не 0, проба сообщит 95, а не ложный успех.

## Что понадобится в реализации

- Слот carry на actual: `{chosen, inner_carry, variant}` — шаг `2U *` стоит в `eval_selected`, `described_value`, `pair_written` (`entry := carry + 2U * i`) и `carry_free`.
- Выбирать variant там же, где `chosen` (`described_value`, до исполнения любого actual), и укоренять: записи `LmxExecutionRoots` держать в самом блоке carry (адрес должен жить до `carry_free`), снимать `lmx_execution_roots_remove` — порядок снятия не стековый.
- `described_result` сейчас берёт живой `method_return(chosen)`; допуск по описанию должен брать результат удержанного variant.
- `carried_value` → `call_selected` → связывание и приём по args этого variant → `invoke_values_variant`.
- Для внешнего вызова: выбрать в `eval_selected` сразу после `select_call`, до `pair_written(run = 1)`.

## Вторая проба тем же файлом

Заменить в `fixture_replace` `later` на `outer` и `other` на второй `outer`-подобный метод того же ABI — это проверит удержание внешней пары через её же ранний actual. Файл для этого я не составлял.
