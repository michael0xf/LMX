# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

Группа: `number\fixed`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmath.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx) |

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

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L59)
- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L63)
- [`number\fixed\fix16_from_float`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L64)
- [`number\fixed\fix16_from_int`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L65)
- [`number\fixed\fix16_from_str`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L66) — Преобразовать строку в `fix16_t`, пропуская пробелы в начале и конце.
- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L76)
- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L88)
- [`number\fixed\fix16_to_float`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L89)
- [`number\fixed\fix16_to_int`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L90)
- [`number\fixed\fix16_to_str`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L91) — Преобразовать значение `fix16_t` в строку.

<a id="example-capi_1dd2bf772f44f74d"></a>
### Пример: `number\fixed\fix16_to_float`

Преобразование кода 98304 в точно представимое float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmath\capi_1dd2bf772f44f74d(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | `98304` — Допустимый `fix16_t` с сырым знаковым значением `int32_t` 98304, представляющим 1.5. |

Условия примера:

- Перед подготовкой аргумента разрешите `fix16_t` в закреплённый знаковый 32-битный typedef.

В проверке примера ожидается: `1.5`.

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L57)
- [`number\fixed\fix16_max`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L72)
- [`number\fixed\fix16_min`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L73)

<a id="purpose-arithmetic"></a>
## Арифметика

- [`number\fixed\fix16_abs`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L50)
- [`number\fixed\fix16_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L52)
- [`number\fixed\fix16_div`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L60) — Разделить первое значение `fix16_t` на второе и вернуть результат.
- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L67)
- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L68)
- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L69)
- [`number\fixed\fix16_mod`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L74) — Разделить первое значение `fix16_t` на второе и вернуть результат.
- [`number\fixed\fix16_mul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L75) — Перемножить два значения `fix16_t` и вернуть результат.
- [`number\fixed\fix16_sadd`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L77)
- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L78) — Разделить первое значение `fix16_t` на второе с насыщением при переполнении и вернуть результат.
- [`number\fixed\fix16_smul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L82) — Перемножить два значения `fix16_t` с насыщением при переполнении и вернуть результат.
- [`number\fixed\fix16_sq`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L83)
- [`number\fixed\fix16_ssub`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L85)
- [`number\fixed\fix16_sub`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L86)
- [`number\fixed\fix_abs`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L92)
- [`number\fixed\fract32_invert`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L94) — Обратить дробь, поменяв местами числитель и знаменатель.
- [`number\fixed\fract32_smul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L95) — Перемножить две дроби с насыщением при переполнении и вернуть результат как знаковое целое число.
- [`number\fixed\fract32_usmul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L96) — Перемножить две дроби с насыщением при переполнении и вернуть результат как беззнаковое целое число.

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- [`number\fixed\uint32_log2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L97) — Вычислить беззнаковый двоичный логарифм заданного беззнакового целого числа.

<a id="purpose-rounding"></a>
## Округление и точность

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L56)
- [`number\fixed\fix16_floor`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L62)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- [`number\fixed\fix16_acos`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L51)
- [`number\fixed\fix16_asin`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L53)
- [`number\fixed\fix16_atan`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L54)
- [`number\fixed\fix16_atan2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L55)
- [`number\fixed\fix16_cos`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L58)
- [`number\fixed\fix16_sin`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L79)
- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L80)
- [`number\fixed\fix16_tan`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L87)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`number\fixed\fix16_exp`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L61)
- [`number\fixed\fix16_log`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L70)
- [`number\fixed\fix16_log2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L71)
- [`number\fixed\fix16_slog2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L81)
- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L84)

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`number\fixed\fract32_create`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L93) — Создать дробь из беззнаковых целых чисел.

[Все группы операторов](../operators.ru.md)
