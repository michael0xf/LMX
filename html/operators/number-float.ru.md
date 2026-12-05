# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L17616) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L17797) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-f80"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21315)
- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21318)
- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21319)
- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21320)
- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21321)
- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21322)
- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21323)
- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21324)
- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21325)
- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21326)
- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21327)
- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21328)
- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21329)
- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21341)
- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21344)
- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21345)
- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21346)
- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21347)
- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21348)
- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21349)
- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21350)
- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21351)
- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21352)
- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21353)
- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21354)
- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21355)


<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21368)
- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21371)
- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21372)
- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21373)
- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21374)
- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21375)
- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21376)
- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21377)
- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21378)
- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21379)
- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21380)
- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21381)
- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21382)
- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21395)
- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21398)
- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21399)
- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21400)
- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21401)
- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21402)
- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21403)
- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21404)
- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21405)
- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21406)
- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21407)
- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21408)
- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21409)


<a id="family-f16"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |
| `h`, `f`, `encoded`, `value` | У fp16 вход — 16-битный код либо значение float32. Семейства `ieee` и `alt` используют свои 16-битные форматы. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21422)
- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21425)
- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21426)
- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21427)
- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21428)
- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21429)
- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21430)
- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21431)
- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21432)
- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21433)
- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21434)
- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21435)
- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21436)
- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21437)
- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21438)
- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L21497)
- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L21498)
- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L21499)
- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L21500)
- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L21501)
- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L21502)
- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L21517)
- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L21518)
- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L21519)
- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L21520)

<a id="example-capi_e39a35e284e54833"></a>
#### Пример: `number\float\lmx_fp16_ieee_to_float`

Декодирование битов IEEE binary16 0x3e00 в точно представимое float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\float\fp16\prepared\lmx_fp16_ieee_to_float(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_encoded` | `15872` — Код IEEE binary16 `0x3e00`, хранимый в `uint16_t`. |

В проверке примера ожидается: `1.5`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L62)


<a id="family-f32"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21451)
- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21454)
- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21455)
- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21456)
- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21457)
- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21458)
- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21459)
- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21460)
- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21461)
- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21462)
- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21463)
- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21464)
- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21465)
- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21466)
- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21467)


<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L21480)
- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21483)
- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21484)
- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21485)
- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21486)
- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21487)
- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21488)
- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L21489)
- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21490)
- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L21491)
- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21492)
- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L21493)
- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21494)
- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L21495)
- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L21496)


<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21503)
- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21504)
- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21505)
- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21506)
- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21507)
- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21508)
- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21509)
- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21510)
- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21511)
- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21512)
- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21513)
- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21514)
- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21515)
- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21516)
- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21522)
- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21523)
- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21524)
- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21525)
- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21526)
- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21527)
- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21528)
- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L21529)
- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L21530)
- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L21531)
- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L21532)
- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L21533)
- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L21534)
- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L21535)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L21306)
- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21307)
- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21308)
- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L21309)
- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21310)
- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L21311)
- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21312)
- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L21332)
- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21333)
- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21334)
- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L21335)
- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21336)
- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L21337)
- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21338)


<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L21358)
- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21359)
- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21360)
- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L21361)
- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21362)
- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L21363)
- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21364)
- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L21385)
- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21386)
- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21387)
- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L21388)
- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21389)
- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L21390)
- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21391)


<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L21412)
- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21413)
- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21414)
- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L21415)
- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21416)
- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L21417)
- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21418)


<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L21441)
- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21442)
- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21443)
- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L21444)
- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21445)
- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L21446)
- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21447)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Пример: `number\float\f32_eq`

Сравнение binary32 +0 и -0: по IEEE эти нули равны.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\float\softfloat\prepared\f32_eq(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_arg1` | Допустимый `float32_t` с полем `v = 0x00000000`. |
| `arg_arg2` | Допустимый `float32_t` с полем `v = 0x80000000`. |

Условия примера:

- Требуется точное размещение полей составного `float32_t`; аргументы платформенного `float` его не заменяют. Логический результат использует закреплённый ABI `_Bool`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L65)


<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L21470)
- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L21471)
- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L21472)
- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L21473)
- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L21474)
- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L21475)
- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L21476)


<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L21304)
- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L21305)
- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L21313)
- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L21314)
- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L21317)
- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L21330)
- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L21331)
- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L21339)
- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L21340)
- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L21343)


<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L21356)
- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L21357)
- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L21365)
- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L21366)
- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L21367)
- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L21370)
- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L21383)
- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L21384)
- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L21392)
- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L21393)
- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L21394)
- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L21397)


<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L21410)
- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L21411)
- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L21419)
- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L21420)
- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L21421)
- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L21424)


<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L21439)
- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L21440)
- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L21448)
- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L21449)
- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L21450)
- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L21453)


<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L21468)
- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L21469)
- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L21477)
- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L21478)
- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L21479)
- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L21482)


<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21316)
- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21342)
- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21369)
- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21396)
- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21423)
- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21452)
- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L21481)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L21521)

[Все группы операторов](../operators.ru.md)
