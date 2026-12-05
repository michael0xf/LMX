# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\fixed`.

В формате Q16.16 одна единица кодируется целым `65536`: значение получается делением кода на `65536`. Для ввода и вывода используйте операции преобразования, а для вычислений — арифметику `fix16`, которая сохраняет этот масштаб.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L14858) | Знаковая арифметика с фиксированной точкой 16.16. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `value` | Преобразуемое значение; Q16.16 хранит число, умноженное на 65536. |
| `degrees`, `radians` | Угол в указанных единицах, представленный как Q16.16. |
| `buf`, `decimals` | Текстовый буфер и число знаков после точки при форматировании. |

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L14932)
- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L14864)
- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L14875)
- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L15128)
- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L15203) — Преобразовать строку в `fix16_t`, пропуская пробелы в начале и конце.
- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L15049)
- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L14886)
- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L14891)
- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L14896)
- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L15180) — Преобразовать значение `fix16_t` в строку.

<a id="example-capi_1dd2bf772f44f74d"></a>
### Пример: `number\fixed\fix16_to_float`

Преобразование кода 98304 в точно представимое float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\fixed\libfixmath\prepared\fix16_to_float(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | `98304` — Допустимый `fix16_t` с сырым знаковым значением `int32_t` 98304, представляющим 1.5. |

Условия примера:

- Перед подготовкой аргумента разрешите `fix16_t` в закреплённый знаковый 32-битный typedef.

В проверке примера ожидается: `1.5`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L63)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

**Аргументы:** `x`, `y`, `lo`, `hi` — Значения Q16.16 для сравнения; `lo`/`hi` задают границы clamp.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L15096)
- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L15107)
- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L15112)

<a id="purpose-arithmetic"></a>
## Арифметика

Обычные и насыщающие варианты различаются обработкой переполнения. При выборе операции учитывайте, нужен ли код переполнения или ограничение результата допустимой границей.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | Операнды `fix16_*` имеют формат Q16.16; результат сохраняет этот формат. |
| `inFract` | Вес `fix16_lerp8/16/32` хранится в 8/16/32 дробных битах. В `fract32_*` это беззнаковая 32-битная доля. |
| `inVal` | В `fract32_smul/usmul` — обычное целое, умножаемое на долю; результат также целый. |
| `in` | В `fix_abs` — исходное знаковое представление; возвращается его беззнаковый модуль. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L15059)
- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L14907)
- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L14978) — Разделить первое значение `fix16_t` на второе и вернуть результат.
- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L15141)
- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L15154)
- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L15167)
- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L15117) — Разделить первое значение `fix16_t` на второе и вернуть результат.
- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L14983) — Перемножить два значения `fix16_t` и вернуть результат.
- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L14912)
- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L14988) — Разделить первое значение `fix16_t` на второе с насыщением при переполнении и вернуть результат.
- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L14993) — Перемножить два значения `fix16_t` с насыщением при переполнении и вернуть результат.
- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L15084)
- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L14917)
- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L14922)
- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L14942)
- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L15214) — Обратить дробь, поменяв местами числитель и знаменатель.
- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L15192) — Перемножить две дроби с насыщением при переполнении и вернуть результат как знаковое целое число.
- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L15246) — Перемножить две дроби с насыщением при переполнении и вернуть результат как беззнаковое целое число.

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `inVal` — Беззнаковое целое для `uint32_log2`; результат — целая часть двоичного логарифма.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L15235) — Вычислить беззнаковый двоичный логарифм заданного беззнакового целого числа.

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `x` — Значение Q16.16; floor/ceil возвращают целое значение, по-прежнему закодированное как Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L15064)
- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L15069)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `inAngle` | Угол в радианах, представленный как Q16.16. |
| `inValue`, `inX`, `inY` | Аргумент обратной тригонометрической функции либо координаты atan2; результат — радианы в Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L15003)
- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L15008)
- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L15013)
- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L15039)
- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L14952)
- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L14957)
- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L14962)
- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L14967)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

**Аргументы:** `inValue`, `x` — Аргумент exp/log/sqrt в Q16.16; результат имеет тот же формат.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L15018)
- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L15023)
- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L15074)
- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L15079)
- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L15028)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `inNumerator`, `inDenominator` — Беззнаковые числитель и знаменатель; `fract32_create` кодирует их отношение как 32-битную дробную долю.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L15225) — Создать дробь из беззнаковых целых чисел.

[Все группы операторов](../operators.ru.md)
