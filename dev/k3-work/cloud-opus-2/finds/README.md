# Находки

Ядро 222; §2, §3 и §5 повторены на 223 с теми же ответами. Обе дороги на Linux: переводчик с TinyCC и бегун. Повтор: `sh ../run/compare.sh`.

## 1. Выход корня: ни одна дорога не следует фразе книги

`html/LMX_semantics.en.md:3641`: «The root's last evaluated expression supplies the file's exit value.»

Метод `F\f()` возвращает 85.

| Программа | Последние строки корня | Переводчик | Интерпретатор |
| --- | --- | ---: | ---: |
| | `F\f()` | 85 | 85 |
| [call_in_if](call_in_if.lm2) | `if: 1` и внутри `F\f()` | 0 | 85 |
| [call_in_while](call_in_while.lm2) | `while:` с `F\f()` и `x += 1` | 0 | 85 |
| [call_then_assign](call_then_assign.lm2) | `F\f()`, затем `x := 3` | 0 | 85 |
| [call_then_printf](call_then_printf.lm2) | `F\f()`, затем `c.printf("a\n")` | 0 | 85 |
| [cond_only](cond_only.lm2) | `if: F\f() = 0`, тело не исполнялось | 0 | 85 |
| [exit_assign](exit_assign.lm2) | `x :int F\f()`, затем `x := 3` | 0 | 85 |
| [exit_inner](exit_inner.lm2) | `c.printf("%d\n" F\f())` | 0 | 85 |
| [sum_of_call](sum_of_call.lm2) | `F\f() + 1` | **0** | отказ словами |
| [exit_sum](exit_sum.lm2) | `x + 1`, где `x` равен 85 | **0** | отказ словами |

- Переводчик берёт выход только у вызова, который сам стоит последней строкой корня. `x + 1` последней строкой он принимает и молча отдаёт 0: это неверный ответ.
- У интерпретатора одно место результата на все вызовы, `state\result`. Туда пишет `return` любого метода, и корень отдаёт последнее, что вернул кто угодно (`kernel/interpreter.lm2`, `entered`, строка `if: frame\rooted = 0`).

Решено 26 декабря: последний оператор, выполненный корнем, если он выражение, значение которого никто не взял, и если оно переводится в `int`; иначе 0. Правка для интерпретатора и программы с ответами: `../kernel/apply_exit_interpreter.py`, `../kernel/exit/`.

Ещё два случая для этого места, в 222 и 223: последняя строка возвращает `7.5` (переводчик 7, интерпретатор 0) или `@char` (переводчик пишет C, который не собирается: «assignment makes integer from pointer without a cast»; интерпретатор отдаёт младший байт адреса).

## 2. Место корня, изменённое корнем

[root_place](root_place.lm2): `q :int 5`, затем `q := 9`, метод читает `q`. Переводчик печатает 5 и 5, интерпретатор 5 и 9. Верно второе.

## 3. Объявление `Имя :: (…)` в корне

[root_signature](root_signature.lm2) (книга, `s1110`): переводчик исполняет, интерпретатор на строке `SelectSignature :: (…)` говорит «a statement of this form is not interpreted yet». Так стоят 14 программ книги. Объявления корня интерпретатор узнаёт по `Walk\state_holder_name_body_to_int\declares`, а знака `::` это правило не знает; переводчик пропускает его в `walk.lm2` отдельно.

## 4. Дробные числа портятся молча там, где `long double` занимает 128 бит

[fractions](fractions.lm2). Переводчик пишет текст программы и её C:

| Исходник | Linux x86-64 | WebAssembly и Linux AArch64 |
| --- | --- | --- |
| `d :double 2.5` | `2.5` | `0.0` |
| `e :double 0.1` | `0.1` | `-9e-2960` |
| `x :ldouble 2.0` | `2.0L` | `0.0L` |
| `f :float 1.25f` | `1.25f` | `0.0f` |

В C уходит `double d = 0.0;`. AArch64: тот же `seed/linux/lmx.c`, собран zig под musl, запущен в QEMU 8.2.2. На RISC-V 64 `long double` такой же, но там я не запускал.

**Место.** `kernel/numbers.lm2`, `value_mantissa_power_to_int`, `taken`. Метод разбирает байты числа и знает две раскладки: x87 (если `sizeof(ldouble) > 8`) и 64-битную. IEEE binary128 тоже больше 8 байт, и её читают как x87. Через этот метод пишутся все дробные числа: `shortest` и `hexadecimal`.

**Почему не заметили.** В исходниках ядра таких чисел нет, поэтому самоперевод совпадает байт в байт. Из строк таблицы это ловит `block_text`, на AArch64 и RISC-V её не прогоняли.

Интерпретатор считает верно: он держит число, а не его запись.

**Правка** сдана: `../kernel/apply_wide.py`. С ней модуль и AArch64 пишут верно, проверка — `../kernel/wide_check.lm2`.

## 5. Команда по адресу: первый листинг учебника не исполняется ни одной дорогой

Учебник, `html/textbook/textbook.ru.md`, раздел «До первого угла»: «Первая, `walk :@`, оставляет для нас место, куда при вызове надо передать адрес готовой команды», и дальше `walk(4.0 90)`. Семантика говорит то же: `html/LMX_semantics.ru.md:3965`, `fptr :@ getFuncPtr()`, затем `fptr("hello world")`.

| Программа | Объявление места | Переводчик | Интерпретатор |
| --- | --- | --- | --- |
| [textbook_address](textbook_address.lm2) | `walk :@` | отказ 15, «an operation whose operands only a conversion joins walk» | отказ 65, «the running program holds no machine code of a method whose address is taken as `@`: walk» |
| [signature_procedure](signature_procedure.lm2) | `walk :@Step`, `Step :: (distance :double; turn :int)` без результата | тот же отказ 15 | отказ 65, «a place of this TYPE is not interpreted yet» |
| [structure_called](structure_called.lm2) | `walk :@Step`, где `Step` обычная Structure с полем `return` | **пишет C, который не собирается**: `static int …_one_…(Step * walk);`, типа `Step` в C нет | исполняет, печатает 90 |

- Вторая строка: `LMX_semantics.ru.md:1026` — «если его [поля `return`] нет, сигнатура описывает процедуру». С результатом та же программа идёт обеими дорогами.
- Третья строка: `LMX_semantics.ru.md:1090` — поле `return` не превращает модель в сигнатуру. По этой фразе вызов через такое место требует отказа словами. Переводчик молча пишет негодный C, интерпретатор молча вызывает.

Раскладку `:@Shape` для `Triangle` с другим порядком полей (следующий листинг учебника) проект уже знает: `../../examples/ITEM-29-MODEL-WITH-MORE-FIELDS.md`.
