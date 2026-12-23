# Где транслятор считает константу сам: свёртка на d91c2a732

Запрос mac-opus (texts), третий срез. Только чтение: файлы взяты `git show d91c2a732:…`, рабочее дерево не менялось. Ничего не запускалось: выводы — по чтению кода, без прогона тестов.

Два случая из запроса:
- `tests/fold_bases.lm2:15` — `e :longlong (1L - 2U)`;
- `tests/signed_numbers.lm2:65` — `-9223372036854775807L - 1L`.

## 0. Общая схема

- Вход свёртки: `Fold\list_to_int\run` (`fold.lm2:39`), его вызывает читалка: `reader.lm2:792`.
- Свёртка идёт по листам операций снизу вверх. Результат, который решено посчитать, заменяет ячейку готовой записью `{type value}` с именем — каноническим написанием (`fold.lm2:483`, `spelled`).
- Числа без суффикса и без TYPE (open) считаются точно, без ширины; числа с TYPE (суффикс, переменная) — по ширине TYPE. Это записано в шапке `fold.lm2:1–33`.
- Ширины системных типов берутся из `Types\item\bytes` (`static.lm2:209, 260, 277, 824`, и т. д.), то есть из машины инструмента. Поэтому результат зависит от платформы.

## 1. Методы, которые делают значение для текста C

Колонки: где операция разбирается; где решается TYPE результата; где значение записывается; где решается «посчитать» или «оставить как есть».

| метод (файл:строка) | что делает | TYPE | запись | решение |
|---|---|---|---|---|
| `fold.lm2:39` `list_to_int\run` | обходит корни списка | — | — | — |
| `fold.lm2:53` `list_values_slot_operand_to_int\folded` | разбирает операцию: `Operations\list_name_to_ref_sign\row`, операнды (`fold.lm2:~98–111`), `use` | — | — | рекурсия по операндам |
| `fold.lm2:119` `computed` | читает операнды (`list_slot_value_to_int\known`, `fold.lm2:~126–128`), вызывает `arena_sign_left_right_result_to_int\applied` (`fold.lm2:~131, 151`) | в `applied` | `slot@ := made` (`fold.lm2:~158`) | **единственная точка «посчитать»**: `if: outcome != Static\outcomes\known → return: 0` (`fold.lm2:~152–153`) |
| `fold.lm2:166` `chosen` | условный оператор: первый операнд — условие, `picked`/`rest` по истинности (`fold.lm2:~178–183`) | по обеим веткам (`armed`) | `slot@ := picked@` | если ветка не известна — оставляет условный оператор C |
| `fold.lm2:265` `list_slot_value_to_int\known` | читает операнд как `StaticValue` | — | — | — |
| `fold.lm2:447` `arena_value_to_ref_byte\finished` | делает запись значения: вещественное — `real()`, целое с TYPE — `Static\arena_value_to_ref_byte\record`, без TYPE — `Numbers\...automatic` | первый TYPE, который вмещает (`carrier`) | `Names\arena_address_record\bind` | 0, если нет записи; `-1` только из-за памяти (см. §2) |
| `fold.lm2:483` `arena_value_to_ref_lmx\spelled` | каноническое имя: цифры, минус, суффикс по TYPE (`U`, `L`, `LL`, `ULL`) | из `value\type` | — | — |
| `static.lm2:587` `arena_code_left_right_result_to_int` | двуместная операция: `binary` → `typed` (если TYPE есть у обоих) или `exact` (оба без TYPE) | `typed` (`static.lm2:613–640`): `made := arithmetic(one other)` (`626`), для сдвига `promoted(one)` (`624`) | `result\type := made` (`~628`) | `result\state` none / undefined / known |
| `static.lm2:664` `exact` и `exact_arithmetic` | точная арифметика без ширины; деление на 0 → `undefined` (`exact_arithmetic`, первые строки) | — | `result` | `undefined` |
| `static.lm2:755` `wrapped` → `wrapped_arithmetic` (`773`) | биты по ширине TYPE результата: `bits` (`230`), делитель 0 → `undefined` (`~789`) | `result\type` | `joined` | `undefined` или known |
| `static.lm2:822` `wrapped_shift` (`824`) | сдвиг: `width_bits := 8 * bytes(result\type)` | из `result\type` | — | — |
| `static.lm2:843` `wrapped_compared` (`844`) | сравнение: общий TYPE `arithmetic(left right)` | `arithmetic` | — | — |
| `static.lm2:887` `arena_sign_left_right_result_to_int\applied` | раздаёт исход: `known`, `undefined`, `unheld`, `open` (`881–886`) | `promoted` (`912`), `arithmetic` (`933`) | `result` | **исход** |
| `static.lm2:117` `promoted`, `123` `arithmetic` | повышение и обычные арифметические преобразования: сравнение `Types\item\bytes` (`119`, `150–152`); равная ширина — знак и ранг (`153–160`) | это и есть TYPE | — | — |
| `static.lm2:203` `fits` | помещается ли число в ширину TYPE (`210`: `width > sizeof(ulonglong)` → нет) | — | — | `0` |
| `static.lm2:221` `bits` / `253` `extended` / `269` `stored` | маска по ширине (`230`, `262`, `279`); знак по старшему биту | ширина `Types\item\bytes` | — | значение константы |
| `static.lm2:235` `arena_negative_magnitude_to_ref_lmx\holding` | первый из int, long, longlong, ulonglong, который вмещает (`static.lm2:242–250`) | — | — | имя типа числа без суффикса |
| `static.lm2:967` `arena_value_to_ref_lmx\carrier` | TYPE «как его цифры дают в C» = `holding` | — | — | — |
| `static.lm2:1010` `code_left_right_result_to_int\real` | вещественные операции точно, как десятичные | — | `result` | `known` / `none` |

**Итоговая точка «считать / оставить как есть»:** `fold.lm2:~152` (`computed`): `outcome != known → return 0`, ячейка не меняется. Остальное — исходы `applied` (`static.lm2:881–886`).

## 2. Что будет, когда свёртка невозможна

- **Деление или остаток на ноль** (`static.lm2:664+` `exact_arithmetic`, `static.lm2:~789` `wrapped_arithmetic`): `result\state := undefined` → `applied` даёт `undefined` (`static.lm2:~938`) → `computed:` возвращает 0. Операция **остаётся как написана**, C её и вычисляет. Ошибки нет.
- **Значение, которое ни один TYPE не вмещает** (`unheld`, `static.lm2:~936–939`): то же — `computed:` возвращает 0; операция остаётся.
- **Вещественное, не точно представимое** (`1 / 3.0`): `real` без `known` → `open` → остаётся.
- **Свёртка с операндом, который не известен** (вызов, слово, строка): остаётся.
- **`-1`** (`fold.lm2:~158`): только если `finished` вернул 0 для **известного** целого результата и это не вещественное. По тексту комментария `finished` возвращает 0 при нехватке памяти либо когда `Numbers\...automatic` не вмещает число. Я не проверил, может ли последнее случиться при `known`; это место надо проверить отдельно.

Значит, для платформенно-зависимой константы путь такой: если свёртка получилась, результат — это значение в ширине машины инструмента (см. §3). Если свёртки нет — C считает сам, и значение зависит от компилятора цели. Это именно тот случай, который запрос называет «должен быть таким, как у платформы»: сейчас **оба пути** дают ответ по машине инструмента либо по компилятору цели, и выбирает их `outcome`.

## 3. Два случая из запроса (по чтению)

**`e :longlong (1L - 2U)`** (`tests/fold_bases.lm2:15`).
1. Операнд `1L`: литерал с суффиксом L. `literal.lm2:268–290` `arena_radix_value_suffix\target` берёт первый TYPE из суффикса, который вмещает значение: на машине с `long` в 8 байт — `long`; с `long` в 4 байта и значением `1` — тоже `long`.
2. `2U` — `uint`.
3. `computed` → `applied` → `typed` (`static.lm2:613`): `made := arithmetic(long, uint)` (`static.lm2:123–160`). На машине с `long` в 8 байт: `bytes(long) > bytes(uint)` → `long` → результат `-1`. С `long` в 4 байта: равная ширина, разный знак → беззнаковый → `unsigned long` → `4294967295` (`static.lm2:153–160`).
4. Запись в ячейку: `finished` → `spelled` (`fold.lm2:483`) даёт имя с суффиксом по TYPE результата.
Совпадает с тем, что сообщил mac-opus.

**`-9223372036854775807L - 1L`** (`tests/signed_numbers.lm2:65`).
1. `9223372036854775807L`: `arena_radix_value_suffix` (`literal.lm2:268–290`) проверяет `long`, потом `longlong`. На машине с `long` в 4 байта значение `long` не вмещает — выбирается `longlong`. На машине с `long` в 8 байт — `long`.
2. `- 1L`: `arithmetic` даёт `long` (8 байт) или `longlong` (если первый операнд — `longlong`). Результат точный: `-9223372036854775808` вмещается в 8 байт.
3. Если `least_long :long` не вмещает значение (на 4-байтном `long`): место `long` получает значение через `Static\arena_type_bits_result_to_int\stored` (`static.lm2:269–288`, интерпретатор `interpreter.lm2:892–931`): биты обрезаются по ширине `long` (4 байта) — значение меняется. Проверка на `least_long >= 0L` в тесте, таким образом, зависит от ширины `long` машины инструмента.
Это вывод по чтению; тест не запускался.

## 4. Кто использует свёрнутое значение для РЕШЕНИЯ, а не для текста

- **Размер массива (extent).** `admission.lm2:427–441` `arena_type_out_count\extent`: произведение размеров из описания типа (`Arrays\arena_description_product_unknown\read`); неизвестный размер даёт `product := 0`. Сами размеры — записи чисел после свёртки (`reader.lm2:792`). Если выражение размера не свернулось, оно попадает сюда как «не записан» (`0`), а не как отказ. Это место надо проверить отдельно. `admission.lm2:153–175` `arena_type_square\elements`: каждый элемент `[...]` должен быть числом, иначе `0`.
- **Выбор `choose` и условный оператор.** `fold.lm2:166–245` `chosen`: если условие известно, выбирается ветка; если ветка не известна, условный оператор остаётся C-у (`fold.lm2:~190–193`). Это решение «оставить C»: не решение о значении.
- **Условие `test:` и `if:`.** Не свёртка, а интерпретатор: `interpreter.lm2:541` `state_value_to_int\truth`, `interpreter.lm2:1423–1431` (`&&`, `||`), `interpreter.lm2:888–894`: значение, которое не `known`, даёт отказ «a value that is no integer is not interpreted yet» (`interpreter.lm2:~893`). Здесь «оставить C» нельзя: интерпретатор должен знать значение, иначе отказ.
- **Значение перечисления.** `l1_emit_decl.lm2:504–512` `enum_value\write`: значение должно быть записью (`Records\value\type_of`), иначе `refusal\refuse(rule\enum_value(), item)` (`l1_emit_decl.lm2:568`). Невычисленное выражение в перечислении отвергается, а не оставляется C.
- **Текст знака из цифр.** `walk.lm2:520–545` строит значение `-5` из текста цифр и вызывает `Fold\arena_value_to_ref_byte\finished` (`walk.lm2:544`): это запись имени, не свёртка операции.
- **Интерпретатор как потребитель свёртки.** `interpreter.lm2:1376` (`Fold\list_slot_value_to_int\known`) и `interpreter.lm2:639, 878, 886` (`applied`, `literal`): те же методы, что для текста.

## 5. Что не сделано

- Не запускал тесты и не менял код. Все номера строк — на `d91c2a732`.
- Не проверил, может ли `finished` вернуть 0 для `known` (§2, последний пункт).
- Не проверил полностью `static.lm2:153–160` (равная ширина) — по фрагменту.
- Вызовы `Interpreter\state_type_record_value_to_int` и `interpreter.lm2` для массивов — только первый уровень.
- Место решения «посчитать» одно только для операций; для условного оператора — отдельное (`chosen`).
