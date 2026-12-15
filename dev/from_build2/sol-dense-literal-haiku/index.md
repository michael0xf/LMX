# Плотные корневые массивы с инициализаторами и контроль без значений — SOL-HAIKU-DENSE-LITERAL-INPUTS-20261204-10

Сборка, W3, общие файлы и Git не трогались. Native и forced не запускались: они требуют сборки. **Интерпретатор не удалось прогнать**: `lmx-dev sandbox-build` вернул `execution: unavailable`, причина «Pipeline busy» — занят `sandbox-build.lock.d` другой сессии (`build2/codex_fix250generationchain01/…`). Повторный запрос после `service_status` (`pipelineBusy: false`) дал тот же результат. Чужой lock не трогал. Поэтому наблюдений нет; ниже — входы, ожидания и ссылки.

## 1. Входы (`inputs/`), все в принятой форме `Trial\read`

| Файл | Что проверяет | Ожидание (интерпретатор) |
| --- | --- | --- |
| `dense_unsigned_one.lm3` | известный случай `[]unsigned: items [3U]` | `first = 3` |
| `dense_unsigned_two.lm3` | два `unsigned`, второй 4000000000 (больше `int`) | `first = 3`, `second = 4000000000` |
| `dense_size_t.lm3` | `[]size_t: sizes [3000000000U 5U]` | `first = 3000000000`, `second = 5` |
| `dense_double.lm3` | `[]double: values [1.5 2.25]` | `first = 1.5`, `second = 2.25` |
| `control_int_same_shape.lm3` | та же форма с `[]int` (контроль формы чтения) | `first = 3` |
| `control_unsigned_into_int_place.lm3` | `unsigned` элемент в поле `int` | отказ по допуску или приведение; **не** тихий 0 (открыто) |
| `control_no_values.lm3` | `[](3)int: holes` без значений, чтение элемента | отказ; `seen` остаётся 9; **не** 0 |

Форма: корневой массив, корневой `Observed:`, блок `Trial:` с блоком `read:` и чтением `Observed\first := items[i]`; точка входа `Trial\read`. Так же, как в принятом `actual-writes-verified-v2/fixtures/index.lm3`.

## 2. Нормативные опоры

- `docs/spec/TYPE_DECLARATION_FORMS.md`, «Numeric literals in a typed initializer»: левое требование задаёт тип элемента; представимые литералы инициализируют элементы объявленного типа напрямую; готовое значение сохраняет тип и идёт по обычным правилам допуска. Пример: `[2][2]double: a [2 0; 0 4]`.
- `docs/spec/ARRAY_STORAGE.en.md` ~647: то же для записанных числовых литералов.
- `docs/spec/LMX_grammar.en.md` ~1534–1538: объявление массива без инициализатора (`[](3)int`) создаёт дескриптор экземпляра и **не инициализирует примитивные элементы**.
- `docs/spec/LMX_semantics.en.md` 599: готовый числовой ноль и нулевая ссылка — инициализированные значения, не признак отсутствия.
- `docs/spec/LMX_semantics.en.md` 573: конвертер не делает тихого переполнения; отказ идёт обычным путём.
- `docs/spec/LMX_semantics.en.md` 424: `double` — примитив, C99 `double` на целевой платформе.

## 3. Корпус

- Принятых корневых `[]unsigned`, `[]size_t`, `[]double` с литералами в `selfbuild/tests` и `tests/l2/current` нет. Есть `[]int`: `selfbuild/tests/graph/array_axis_sizes.lm3` (строки 1, 6: `[]int: sizes [2 2 3 3]`, `[]int: withZero [3 0 2]`, с ожиданием `.expected`) и `tests/spec_revision_examples/src/ARRAY_STORAGE_en…lm3` (`[]int: destination [1 2 3]`).
- Принятая форма объявления без значений: `selfbuild/tests/graph/array_axis_sizes.lm3`, строка 2, `[](sizes)int: customTypeArray`, ожидание `$array-place: customTypeArray ($type 2 (1 sizes))`. Чтения элементов такого массива в корпусе нет.
- Типизированные скаляры тех же типов: `sc_typed_place_unsigned.lm3` (`4000000000U`), `sc_typed_place_wide_copy.lm3` (`size_t 3000000000U`), `sc_typed_place_char.lm3`, `literal_typed_spellings.lm3` (`unsigned: a 3U`, `size_t: m 0U`, `double: f 0.1`).
- Неинициализированное место: `sc_input_path_written_uninit.lm3` помечен как «red until a place without a value carries no payload» (`#uninit-zero-payload`).
- Чтение элемента в принятом Trial-шаблоне: `actual-writes-verified-v2/fixtures/index.lm3` (`Observed\stored := items[1]`, запуск `Trial\index`).

## 4. Что известно про native и forced

Не проверялось. Со слов Codex: `[]unsigned: items [3U]` даёт `[3]` в интерпретаторе и `[0]` в native и forced. Это расходится с нормой (первый пункт раздела 2), поэтому native/forced должны дать 3. Прогон требует сборки, которой я не делал.

## 5. Что не сделано и почему

- Интерпретатор не прогнан: слот занят. Когда он освободится, команда та же, что в `runs/`-рецепте: `graph_trans-prod.exe 0 entry 0 -- run <файл> 1 Trial\read` через `lmx-dev sandbox-build`.
- Одна наблюдённая попытка на форме с `sub: main` и `@: shared` вернула код 3 и не записала поле — и для `[]int` тоже. Это не регрессия по `unsigned`, а несоответствие формы чтения; поэтому входы переписаны в форму `Trial\read`. Этот результат в ожидания не входит.
- Открытый вопрос: что даёт `unsigned` элемент в `int` поле (`control_unsigned_into_int_place`) — норма говорит «обычный допуск», точного исхода не фиксирует.
