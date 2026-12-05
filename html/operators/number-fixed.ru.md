# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

Группа: `number\fixed`.

В формате Q16.16 одна единица кодируется целым `65536`: значение получается делением кода на `65536`. Для ввода и вывода используйте операции преобразования, а для вычислений — арифметику `fix16`, которая сохраняет этот масштаб.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmath.lm3) | Знаковая арифметика с фиксированной точкой 16.16. |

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

- `number\fixed\fix16_deg_to_rad`
- `number\fixed\fix16_from_dbl`
- `number\fixed\fix16_from_float`
- `number\fixed\fix16_from_int`
- `number\fixed\fix16_from_str` — Преобразовать строку в `fix16_t`, пропуская пробелы в начале и конце.
- `number\fixed\fix16_rad_to_deg`
- `number\fixed\fix16_to_dbl`
- `number\fixed\fix16_to_float`
- `number\fixed\fix16_to_int`
- `number\fixed\fix16_to_str` — Преобразовать значение `fix16_t` в строку.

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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L62)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- `number\fixed\fix16_clamp`
- `number\fixed\fix16_max`
- `number\fixed\fix16_min`

<a id="purpose-arithmetic"></a>
## Арифметика

Обычные и насыщающие варианты различаются обработкой переполнения. При выборе операции учитывайте, нужен ли код переполнения или ограничение результата допустимой границей.

- `number\fixed\fix16_abs`
- `number\fixed\fix16_add`
- `number\fixed\fix16_div` — Разделить первое значение `fix16_t` на второе и вернуть результат.
- `number\fixed\fix16_lerp16`
- `number\fixed\fix16_lerp32`
- `number\fixed\fix16_lerp8`
- `number\fixed\fix16_mod` — Разделить первое значение `fix16_t` на второе и вернуть результат.
- `number\fixed\fix16_mul` — Перемножить два значения `fix16_t` и вернуть результат.
- `number\fixed\fix16_sadd`
- `number\fixed\fix16_sdiv` — Разделить первое значение `fix16_t` на второе с насыщением при переполнении и вернуть результат.
- `number\fixed\fix16_smul` — Перемножить два значения `fix16_t` с насыщением при переполнении и вернуть результат.
- `number\fixed\fix16_sq`
- `number\fixed\fix16_ssub`
- `number\fixed\fix16_sub`
- `number\fixed\fix_abs`
- `number\fixed\fract32_invert` — Обратить дробь, поменяв местами числитель и знаменатель.
- `number\fixed\fract32_smul` — Перемножить две дроби с насыщением при переполнении и вернуть результат как знаковое целое число.
- `number\fixed\fract32_usmul` — Перемножить две дроби с насыщением при переполнении и вернуть результат как беззнаковое целое число.

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- `number\fixed\uint32_log2` — Вычислить беззнаковый двоичный логарифм заданного беззнакового целого числа.

<a id="purpose-rounding"></a>
## Округление и точность

- `number\fixed\fix16_ceil`
- `number\fixed\fix16_floor`

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- `number\fixed\fix16_acos`
- `number\fixed\fix16_asin`
- `number\fixed\fix16_atan`
- `number\fixed\fix16_atan2`
- `number\fixed\fix16_cos`
- `number\fixed\fix16_sin`
- `number\fixed\fix16_sin_parabola`
- `number\fixed\fix16_tan`

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- `number\fixed\fix16_exp`
- `number\fixed\fix16_log`
- `number\fixed\fix16_log2`
- `number\fixed\fix16_slog2`
- `number\fixed\fix16_sqrt`

<a id="purpose-context"></a>
## Контексты, память и диагностика

- `number\fixed\fract32_create` — Создать дробь из беззнаковых целых чисел.

[Все группы операторов](../operators.ru.md)
