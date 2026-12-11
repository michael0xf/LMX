# numeric_extra:libfixmath — справка по методам

Закреплённая версия исходников: `snapshot aa19cbf9142c`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `fix16_to_float`

Формат Q16.16 отводит 16 двоичных разрядов под дробную часть. Переведём целую запись 98304 в вещественное значение.

```lm2
DecodeFixed:
    return: float
    run:
        number\fixed\libfixmath\fix16_t: encoded 98304
        return: number\fixed\libfixmath\fix16_to_float(encoded)
```

Деление на 65536 даёт 1,5. Именно это значение вернёт преобразование.

[`fix16_to_float`](#method-capi_1dd2bf772f44f74d)

## Практические примеры

- [Длина вектора в фиксированной точке](#scenario-more_science_fixed_point_distance)

## Примеры вызовов

[`fix16_ceil`](#worked-capi_5c0074ee8322ff16) · [`fix16_cos`](#worked-capi_f2280b5d9af141f7) · [`fix16_exp`](#worked-capi_e5be00fd202178d4) · [`fix16_from_int`](#worked-capi_cd4c00569622717f)

[`fix16_max`](#worked-capi_f1fe33966d5d494f) · [`fix16_sq`](#worked-capi_0516cccff336be1e) · [`fract32_create`](#worked-capi_618bdcb3cef9e74d) · [`uint32_log2`](#worked-capi_f94f26a077d4e61b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_f581149da0d44ac4"></a>
## `fix16_abs`

Макрос для определения константных значений fix16_t. Вышеуказанные function нельзя использовать, например. инициализаторы глобальных переменных, и их имена также довольно длинные. Этот макрос полезен для констант, связанных с кодом, например. F16(1.234).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления модуля. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_abs ( fix16_t x )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_abs`](../number.lm2#L12426):**

```lm2
number\fixed\libfixmath\fix16_abs(input_x)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что argument вычисляется несколько раз, и в противном случае его следует использовать только для постоянных значений. Для преобразований во время выполнения используйте приведенные выше function.

</details>

**Реализация в заголовке:** [fix16.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106)

Источник: [fix16.h:95](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L95) · [fix16.h:106](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)


<a id="method-capi_6054a6a29935a63c"></a>
## `fix16_acos`

Возвращает арккосинус заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Операнд 16.16 обратной тригонометрической функции, результат которой — угол в радианах. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_acos ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_acos`](../number.lm2#L12354):**

```lm2
number\fixed\libfixmath\fix16_acos(input_inValue)
```

**Реализация C:** [fix16_trig.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-156)

Источник: [fix16.h:188](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L188) · [fix16.h:190](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

**По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_acos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)


<a id="method-capi_be05e5e850bf4240"></a>
## `fix16_add`

Вычитание и сложение с обнаружением переполнения. Версии без обнаружения переполнения встроены в заголовок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: слагаемое. † |
| `b` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: слагаемое. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_add ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_add`](../number.lm2#L12255):**

```lm2
number\fixed\libfixmath\fix16_add(input_a input_b)
```

**Реализация C:** [fix16.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-9)

**Реализация в заголовке:** [fix16.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-122)

Источник: [fix16.c:5](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L5) · [fix16.h:127](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_add](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)


<a id="method-capi_30833f9368e6b123"></a>
## `fix16_asin`

Возвращает арксинус заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Операнд 16.16 обратной тригонометрической функции, результат которой — угол в радианах. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_asin ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_asin`](../number.lm2#L12360):**

```lm2
number\fixed\libfixmath\fix16_asin(input_inValue)
```

**Реализация C:** [fix16_trig.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-134)

Источник: [fix16.h:184](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L184) · [fix16.h:186](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

**По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_asin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)


<a id="method-capi_2eb2d97760baedd6"></a>
## `fix16_atan`

Возвращает арктангенс заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Операнд 16.16 обратной тригонометрической функции, результат которой — угол в радианах. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_atan ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_atan`](../number.lm2#L12366):**

```lm2
number\fixed\libfixmath\fix16_atan(input_inValue)
```

**Реализация C:** [fix16_trig.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-230)

Источник: [fix16.h:192](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L192) · [fix16.h:194](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

**По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_atan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)


<a id="method-capi_faa89674796e4407"></a>
## `fix16_atan2`

Возвращает арктангенс inY/inX..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inY` | `fix16_t` | Горизонтальная (inX) или вертикальная (inY) компонента для определения угла с учётом квадранта. † |
| `inX` | `fix16_t` | Горизонтальная (inX) или вертикальная (inY) компонента для определения угла с учётом квадранта. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_atan2 ( fix16_t inY , fix16_t inX ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_atan2`](../number.lm2#L12396):**

```lm2
number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
```

**Реализация C:** [fix16_trig.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-161)

Источник: [fix16.h:196](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L196) · [fix16.h:198](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

**По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_atan2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)


<a id="method-capi_5c0074ee8322ff16"></a>
## `fix16_ceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления округления вверх до целого. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_ceil ( fix16_t x )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_ceil`](../number.lm2#L12431):**

```lm2
number\fixed\libfixmath\fix16_ceil(input_x)
```

<a id="worked-capi_5c0074ee8322ff16"></a>
**Пример на LMX · `fix16_ceil`**

Соберём входные данные для `fix16_ceil` в одном описании метода.

```lm2
ReadFix16Ceil:
    number\fixed\libfixmath\fix16_t: x
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_ceil(x)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [fix16.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110)

Источник: [fix16.h:110](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_ceil](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)


<a id="method-capi_bfe4e31e1a1a5f32"></a>
## `fix16_clamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16, ограничиваемое замкнутым интервалом от lo до hi. † |
| `lo` | `fix16_t` | Нижняя (lo) или верхняя (hi) граница интервала ограничения. † |
| `hi` | `fix16_t` | Нижняя (lo) или верхняя (hi) граница интервала ограничения. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_clamp ( fix16_t x , fix16_t lo , fix16_t hi )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_clamp`](../number.lm2#L12467):**

```lm2
number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
```

**Реализация в заголовке:** [fix16.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116)

Источник: [fix16.h:116](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_clamp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)


<a id="method-capi_f2280b5d9af141f7"></a>
## `fix16_cos`

Возвращает косинус заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inAngle` | `fix16_t` | Угол в радианах, представленный знаковым числом 16.16 с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_cos ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_cos`](../number.lm2#L12293):**

```lm2
number\fixed\libfixmath\fix16_cos(input_inAngle)
```

<a id="worked-capi_f2280b5d9af141f7"></a>
**Пример на LMX · `fix16_cos`**

Соберём входные данные для `fix16_cos` в одном описании метода.

```lm2
ReadFix16Cos:
    number\fixed\libfixmath\fix16_t: inAngle
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_cos(inAngle)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [fix16_trig.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-118)

Источник: [fix16.h:176](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L176) · [fix16.h:178](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

**По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_cos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)


<a id="method-capi_4ced96fa229099f7"></a>
## `fix16_deg_to_rad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `degrees` | `fix16_t` | Угол в градусах в формате 16.16 для преобразования в радианы. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_deg_to_rad ( fix16_t degrees )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_deg_to_rad`](../number.lm2#L12283):**

```lm2
number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
```

**Реализация в заголовке:** [fix16.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205)

Источник: [fix16.h:205](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_deg_to_rad](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)


<a id="method-capi_472d068a83364174"></a>
## `fix16_div`

Делит первое заданное значение fix16_t на второе и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд деления inArg0 на inArg1. † |
| `inArg1` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд деления inArg0 на inArg1. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_div ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_div`](../number.lm2#L12323):**

```lm2
number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Альтернативная реализация 32-bit fix16_div. Самый быстрый, например. Атмел AVR.
При этом деление выполняется вручную и поэтому подходит для процессоров, у которых нет аппаратного разделения.

</details>

**Реализация C — варианты исходников:** [fix16.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-293) · [fix16.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-379)

Источник: [fix16.c:374](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L374) · [fix16.h:140](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L140) · [fix16.h:142](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_div](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)


<a id="method-capi_e5be00fd202178d4"></a>
## `fix16_exp`

Возвращает показатель степени (e^) заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления экспоненты e^x. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_exp ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_exp`](../number.lm2#L12372):**

```lm2
number\fixed\libfixmath\fix16_exp(input_inValue)
```

<a id="worked-capi_e5be00fd202178d4"></a>
**Пример на LMX · `fix16_exp`**

Соберём входные данные для `fix16_exp` в одном описании метода.

```lm2
ReadFix16Exp:
    number\fixed\libfixmath\fix16_t: inValue
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_exp(inValue)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [fix16_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-17)

Источник: [fix16.h:219](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L219) · [fix16.h:221](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_exp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)


<a id="method-capi_c3a4ffc35ab3cc8a"></a>
## `fix16_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления округления вниз до целого. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_floor ( fix16_t x )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_floor`](../number.lm2#L12436):**

```lm2
number\fixed\libfixmath\fix16_floor(input_x)
```

**Реализация в заголовке:** [fix16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108)

Источник: [fix16.h:108](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_floor](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)


<a id="method-capi_0b74335b08296221"></a>
## `fix16_from_dbl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Нативное числовое значение для кодирования в знаковом формате 16.16. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_from_dbl ( double a )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_from_dbl`](../number.lm2#L12204):**

```lm2
number\fixed\libfixmath\fix16_from_dbl(input_a)
```

**Реализация в заголовке:** [fix16.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85)

Источник: [fix16.h:85](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)


<a id="method-capi_cb945eb05321070c"></a>
## `fix16_from_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `float` | Нативное числовое значение для кодирования в знаковом формате 16.16. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_from_float ( float a )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_from_float`](../number.lm2#L12501):**

```lm2
number\fixed\libfixmath\fix16_from_float(input_a)
```

**Реализация в заголовке:** [fix16.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76)

Источник: [fix16.h:76](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)


<a id="method-capi_cd4c00569622717f"></a>
## `fix16_from_int`

function преобразования между fix16_t и float/integer. Они встроены, чтобы позволить compiler оптимизировать постоянные числа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `int` | Нативное числовое значение для кодирования в знаковом формате 16.16. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_from_int ( int a )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_from_int`](../number.lm2#L12534):**

```lm2
number\fixed\libfixmath\fix16_from_int(input_a)
```

<a id="worked-capi_cd4c00569622717f"></a>
**Пример на LMX · `fix16_from_int`**

Соберём входные данные для `fix16_from_int` в одном описании метода.

```lm2
ReadFix16FromInt:
    int: a
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_from_int(a)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [fix16.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57)

Источник: [fix16.h:54](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L54) · [fix16.h:57](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)


<a id="method-capi_98f8c7b426021d21"></a>
## `fix16_from_str`

Преобразовать string в значение fix16_t. Игнорирует пробелы в начале и конце. Возвращает fix16_overflow, если значение слишком велико или имеются мусорные символы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | Десятичный текст для разбора в знаковое число 16.16. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_from_str ( const char * buf )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_from_str`](../number.lm2#L12194):**

```lm2
number\fixed\libfixmath\fix16_from_str(input_buf)
```

**Реализация C:** [fix16_str.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-76)

Источник: [fix16.h:240](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L240) · [fix16.h:244](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)


<a id="method-capi_55ece7578072760e"></a>
## `fix16_lerp16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inArg1` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inFract` | `uint16_t` | Беззнаковый дробный вес в сторону inArg1 с разрядностью, заданной вариантом интерполяции. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_lerp16 ( fix16_t inArg0 , fix16_t inArg1 , uint16_t inFract ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_lerp16`](../number.lm2#L12548):**

```lm2
number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
```

**Реализация C:** [fix16.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-510)

Источник: [fix16.h:163](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp16](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)


<a id="method-capi_5dcf640c7bc03370"></a>
## `fix16_lerp32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inArg1` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inFract` | `uint32_t` | Беззнаковый дробный вес в сторону inArg1 с разрядностью, заданной вариантом интерполяции. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_lerp32 ( fix16_t inArg0 , fix16_t inArg1 , uint32_t inFract ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_lerp32`](../number.lm2#L12562):**

```lm2
number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
```

**Реализация C:** [fix16.c:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-518)

Источник: [fix16.h:164](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp32](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)


<a id="method-capi_6a73e0cff94b57dd"></a>
## `fix16_lerp8`

Возвращает линейную интерполяцию: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inArg1` | `fix16_t` | Первый (inArg0) или второй (inArg1) конец линейной интерполяции. † |
| `inFract` | `uint8_t` | Беззнаковый дробный вес в сторону inArg1 с разрядностью, заданной вариантом интерполяции. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_lerp8 ( fix16_t inArg0 , fix16_t inArg1 , uint8_t inFract ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_lerp8`](../number.lm2#L12577):**

```lm2
number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
```

**Реализация C:** [fix16.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-502)

Источник: [fix16.h:160](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L160) · [fix16.h:162](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp8](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)


<a id="method-capi_bd92956fb2a056d2"></a>
## `fix16_log`

Возвращает натуральный логарифм заданного значения fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления натурального логарифма. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_log ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_log`](../number.lm2#L12378):**

```lm2
number\fixed\libfixmath\fix16_log(input_inValue)
```

**Реализация C:** [fix16_exp.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-73)

Источник: [fix16.h:223](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L223) · [fix16.h:225](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_log](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)


<a id="method-capi_ea6f20bd7953971d"></a>
## `fix16_log2`

Возвращает базовый логарифм 2 заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления двоичного логарифма. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_log2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_log2`](../number.lm2#L12442):**

```lm2
number\fixed\libfixmath\fix16_log2(input_x)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычисляет базу журнала входных данных 2.
Обратите внимание, что отрицательные входные данные недействительны! (вернёт fix16_overflow, поскольку исключений нет)

т. е. 2 к выходной мощности = входной.
Это эквивалентно function log или ln, за исключением того, что вместо базы 10 или базы e используется база 2.
Это полезно, поскольку подобные двоичные вещи легко вычисляются двоичными устройствами, такими как современные микропроцессоры.

Это можно использовать как вспомогательную function для вычисления степеней с нецелыми степенями и/или основаниями.

</details>

**Реализация C:** [fix16_exp.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-177)

Источник: [fix16_exp.c:167](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L167) · [fix16.h:227](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L227) · [fix16.h:229](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)

**По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)


<a id="method-capi_f1fe33966d5d494f"></a>
## `fix16_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления выбора максимума. † |
| `y` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления выбора максимума. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_max ( fix16_t x , fix16_t y )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_max`](../number.lm2#L12478):**

```lm2
number\fixed\libfixmath\fix16_max(input_x input_y)
```

<a id="worked-capi_f1fe33966d5d494f"></a>
**Пример на LMX · `fix16_max`**

Соберём входные данные для `fix16_max` в одном описании метода.

```lm2
ReadFix16Max:
    number\fixed\libfixmath\fix16_t: x
    number\fixed\libfixmath\fix16_t: y
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_max(x y)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [fix16.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114)

Источник: [fix16.h:114](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_max](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)


<a id="method-capi_b5ca9808dbb2600b"></a>
## `fix16_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления выбора минимума. † |
| `y` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления выбора минимума. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_min ( fix16_t x , fix16_t y )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_min`](../number.lm2#L12484):**

```lm2
number\fixed\libfixmath\fix16_min(input_x input_y)
```

**Реализация в заголовке:** [fix16.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112)

Источник: [fix16.h:112](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_min](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)


<a id="method-capi_498a72045e026dfe"></a>
## `fix16_mod`

Делит первое заданное значение fix16_t на второе и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Делимое операции остатка с фиксированной точкой. † |
| `y` | `fix16_t` | Делитель операции остатка с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_mod ( fix16_t x , fix16_t y ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_mod`](../number.lm2#L12491):**

```lm2
number\fixed\libfixmath\fix16_mod(input_x input_y)
```

**Реализация C:** [fix16.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-475)

Источник: [fix16.h:154](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L154) · [fix16.h:156](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_mod](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)


<a id="method-capi_dd1cc40a9a41698c"></a>
## `fix16_mul`

Умножает два заданных значения fix16_t и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: сомножитель. † |
| `inArg1` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: сомножитель. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_mul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_mul`](../number.lm2#L12330):**

```lm2
number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
```

**Реализация C — варианты исходников:** [fix16.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-71) · [fix16.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-116) · [fix16.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-177)

Источник: [fix16.h:136](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L136) · [fix16.h:138](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_mul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)


<a id="method-capi_0b3b143c38652344"></a>
## `fix16_rad_to_deg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `fix16_t` | Угол в радианах в формате 16.16 для преобразования в градусы. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_rad_to_deg ( fix16_t radians )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_rad_to_deg`](../number.lm2#L12414):**

```lm2
number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
```

**Реализация в заголовке:** [fix16.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201)

Источник: [fix16.h:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_rad_to_deg](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)


<a id="method-capi_42c3fc7a50803630"></a>
## `fix16_sadd`

Насыщающая арифметика

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: слагаемое. † |
| `b` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: слагаемое. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sadd ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sadd`](../number.lm2#L12262):**

```lm2
number\fixed\libfixmath\fix16_sadd(input_a input_b)
```

**Реализация C:** [fix16.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-40)

Источник: [fix16.c:39](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L39) · [fix16.h:130](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L130) · [fix16.h:131](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sadd](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)


<a id="method-capi_3767905c9b5ab296"></a>
## `fix16_sdiv`

Выполняет насыщенное деление (с защитой от переполнения) первого fix16_t на второе и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд деления inArg0 на inArg1. † |
| `inArg1` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд деления inArg0 на inArg1. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sdiv ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sdiv`](../number.lm2#L12337):**

```lm2
number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обертка вокруг fix16_div для добавления насыщающей арифметики.

</details>

**Реализация C:** [fix16.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-459)

Источник: [fix16.c:458](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L458) · [fix16.h:149](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L149) · [fix16.h:151](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sdiv](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)


<a id="method-capi_fec4d45ce59e88c5"></a>
## `fix16_sin`

Возвращает синус заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inAngle` | `fix16_t` | Угол в радианах, представленный знаковым числом 16.16 с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sin ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sin`](../number.lm2#L12299):**

```lm2
number\fixed\libfixmath\fix16_sin(input_inAngle)
```

**Реализация C:** [fix16_trig.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-56)

Источник: [fix16.h:172](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L172) · [fix16.h:174](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)


<a id="method-capi_e120abc61c965d4c"></a>
## `fix16_sin_parabola`

Возвращает синус заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inAngle` | `fix16_t` | Угол в радианах, представленный знаковым числом 16.16 с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sin_parabola ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sin_parabola`](../number.lm2#L12305):**

```lm2
number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
```

**Реализация C:** [fix16_trig.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-23)

Источник: [fix16.h:168](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L168) · [fix16.h:170](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sin_parabola](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)


<a id="method-capi_5ead741d9d33ef88"></a>
## `fix16_slog2`

Возвращает насыщенный логарифм 2 по основанию заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления двоичного логарифма с насыщением. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_slog2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_slog2`](../number.lm2#L12448):**

```lm2
number\fixed\libfixmath\fix16_slog2(input_x)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это оболочка для fix16_log2, реализующая арифметику насыщения.

</details>

**Реализация C:** [fix16_exp.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-204)

Источник: [fix16_exp.c:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L201) · [fix16.h:231](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L231) · [fix16.h:233](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_slog2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)


<a id="method-capi_18cdc5209b5d00e9"></a>
## `fix16_smul`

Выполняет насыщенное умножение (с защитой от переполнения) двух данных fix16_t и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inArg0` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: сомножитель. † |
| `inArg1` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: сомножитель. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_smul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_smul`](../number.lm2#L12344):**

```lm2
number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обертка вокруг fix16_mul для добавления насыщающей арифметики.

</details>

**Реализация C:** [fix16.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-258)

Источник: [fix16.c:257](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L257) · [fix16.h:145](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L145) · [fix16.h:147](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)


<a id="method-capi_0516cccff336be1e"></a>
## `fix16_sq`

Возвращает квадрат заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления квадрата. † |

**Тип результата LMX:** `fix16_t`.

```c
static inline fix16_t fix16_sq ( fix16_t x )
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sq`](../number.lm2#L12454):**

```lm2
number\fixed\libfixmath\fix16_sq(input_x)
```

<a id="worked-capi_0516cccff336be1e"></a>
**Пример на LMX · `fix16_sq`**

Соберём входные данные для `fix16_sq` в одном описании метода.

```lm2
ReadFix16Sq:
    number\fixed\libfixmath\fix16_t: x
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_sq(x)
```

При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [fix16.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216)

Источник: [fix16.h:214](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L214) · [fix16.h:216](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sq](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)


<a id="method-capi_160cee2b171c190d"></a>
## `fix16_sqrt`

Возвращает квадратный корень из заданного значения fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inValue` | `fix16_t` | Число 16.16 с фиксированной точкой для вычисления квадратного корня. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sqrt ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sqrt`](../number.lm2#L12384):**

```lm2
number\fixed\libfixmath\fix16_sqrt(input_inValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Алгоритм квадратного корня напрямую взят из http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29. Важным отличием является то, что он разделен на две части, чтобы использовать только 32-битовые операции.

Обратите внимание, что для отрицательных чисел мы возвращаем -sqrt(-inValue).
Не уверен, что кто-то полагается на такое поведение, но пока не собираюсь его нарушать. В целом это не сильно замедляет код.

</details>

**Реализация C:** [fix16_sqrt.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-12)

Источник: [fix16_sqrt.c:3](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_sqrt.c#L3) · [fix16.h:210](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L210) · [fix16.h:212](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sqrt](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)

<a id="scenario-more_science_fixed_point_distance"></a>
**Длина вектора в фиксированной точке**

Вектор с координатами 3 и 4 хранится в формате Q16.16: целая часть и дробная часть занимают по 16 бит. Вычислим квадрат длины и его квадратный корень.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/number.lm2"

FixedPointDistance:
    return: int
    run:
        number\fixed\libfixmath\fix16_t: x number\fixed\fix16_from_int(3)
        number\fixed\libfixmath\fix16_t: y number\fixed\fix16_from_int(4)
        number\fixed\libfixmath\fix16_t: squared number\fixed\fix16_add(number\fixed\fix16_mul(x x) number\fixed\fix16_mul(y y))
        number\fixed\libfixmath\fix16_t: length number\fixed\fix16_sqrt(squared)
        Standard\assert(number\fixed\fix16_to_float(length) = 5.0)
        Standard\puts("Q16.16 vector length = 5")
        return: 0
```

Получаем длину 5 точно для этих входов. Внутри расчёта используются операции фиксированной точки; преобразование в float нужно только для проверки результата.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_c0e4bdc947968493"></a>
## `fix16_ssub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд разности a минус b. † |
| `b` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд разности a минус b. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_ssub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_ssub`](../number.lm2#L12268):**

```lm2
number\fixed\libfixmath\fix16_ssub(input_a input_b)
```

**Реализация C:** [fix16.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-51)

Источник: [fix16.h:132](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_ssub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)


<a id="method-capi_0844185161ffa34f"></a>
## `fix16_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд разности a минус b. † |
| `b` | `fix16_t` | Знаковое число 16.16 с фиксированной точкой: операнд разности a минус b. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_sub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_sub`](../number.lm2#L12274):**

```lm2
number\fixed\libfixmath\fix16_sub(input_a input_b)
```

**Реализация C:** [fix16.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-25)

**Реализация в заголовке:** [fix16.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-123)

Источник: [fix16.h:128](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)


<a id="method-capi_8627d20720866ff6"></a>
## `fix16_tan`

Возвращает тангенс заданного fix16_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inAngle` | `fix16_t` | Угол в радианах, представленный знаковым числом 16.16 с фиксированной точкой. † |

**Тип результата LMX:** `fix16_t`.

```c
extern fix16_t fix16_tan ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Нативный результат:** `fix16_t`.

**Форма вызова [`fix16_tan`](../number.lm2#L12311):**

```lm2
number\fixed\libfixmath\fix16_tan(input_inAngle)
```

**Реализация C:** [fix16_trig.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-125)

Источник: [fix16.h:180](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L180) · [fix16.h:182](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

**По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_tan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)


<a id="method-capi_c269317eb1c9bd72"></a>
## `fix16_to_dbl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 для преобразования в возвращаемый нативный числовой тип. † |

**Тип результата LMX:** `double`.

```c
static inline double fix16_to_dbl ( fix16_t a )
```

**Нативный результат:** `double`.

**Форма вызова [`fix16_to_dbl`](../number.lm2#L12224):**

```lm2
number\fixed\libfixmath\fix16_to_dbl(input_a)
```

**Реализация в заголовке:** [fix16.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59)

Источник: [fix16.h:59](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)


<a id="method-capi_1dd2bf772f44f74d"></a>
## `fix16_to_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 для преобразования в возвращаемый нативный числовой тип. † |

**Тип результата LMX:** `float`.

```c
static inline float fix16_to_float ( fix16_t a )
```

**Нативный результат:** `float`.

**Форма вызова [`fix16_to_float`](../number.lm2#L12233):**

```lm2
number\fixed\libfixmath\fix16_to_float(input_a)
```

**Реализация в заголовке:** [fix16.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58)

Источник: [fix16.h:58](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)


<a id="method-capi_52b512171b319b92"></a>
## `fix16_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `fix16_t` | Знаковое число 16.16 для преобразования в возвращаемый нативный числовой тип. † |

**Тип результата LMX:** `int`.

```c
static inline int fix16_to_int ( fix16_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`fix16_to_int`](../number.lm2#L12242):**

```lm2
number\fixed\libfixmath\fix16_to_int(input_a)
```

**Реализация в заголовке:** [fix16.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61)

Источник: [fix16.h:61](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)


<a id="method-capi_1cde697f21d1a5fd"></a>
## `fix16_to_str`

Преобразуйте значение fix16_t в string. Требуемая длина buffer для самых больших значений — 13 byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `fix16_t` | Число 16.16 с фиксированной точкой для представления десятичным текстом. † |
| `buf` | `@char` | Буфер для десятичной записи, завершённой нулём. † |
| `decimals` | `int` | Требуемое число десятичных знаков после точки в строке. † |

```c
extern void fix16_to_str ( fix16_t value , char * buf , int decimals )
```

**Нативный результат:** `void`.

**Форма вызова [`fix16_to_str`](../number.lm2#L12591):**

```lm2
number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
```

**Реализация C:** [fix16_str.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-44)

Источник: [fix16.h:235](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L235) · [fix16.h:238](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)


<a id="method-capi_1a4383b698cc066d"></a>
## `fix_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `fix16_t` | Число 16.16 с фиксированной точкой, модуль которого возвращается. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t fix_abs ( fix16_t in )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`fix_abs`](../number.lm2#L12405):**

```lm2
number\fixed\libfixmath\fix_abs(input_in)
```

**Реализация в заголовке:** [fix16.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246)

Источник: [fix16.h:246](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)


<a id="method-capi_618bdcb3cef9e74d"></a>
## `fract32_create`

Создает дробь, используя integer без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inNumerator` | `uint32_t` | unsigned integer числитель |
| `inDenominator` | `uint32_t` | unsigned integer знаменатель |

**Тип результата LMX:** `fract32_t`.

```c
extern fract32_t fract32_create ( uint32_t inNumerator , uint32_t inDenominator )
```

**Результат:** дробь, используя заданные числитель и знаменатель

**Форма вызова [`fract32_create`](../number.lm2#L12633):**

```lm2
number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
```

<a id="worked-capi_618bdcb3cef9e74d"></a>
**Пример на LMX · `fract32_create`**

Соберём входные данные для `fract32_create` в одном описании метода.

```lm2
ReadFract32Create:
    uint32_t: inNumerator
    uint32_t: inDenominator
    return: number\fixed\libfixmath\fract32_t
    run:
        return: number\fixed\libfixmath\fract32_create(inNumerator inDenominator)
```

При вызове `run` получим значение типа `fract32_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [fract32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-5)

Источник: [fract32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L17) · [fract32.h:22](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_create](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)


<a id="method-capi_2ba7596543c72b46"></a>
## `fract32_invert`

Инвертирует заданную дробь, меняя местами числитель и знаменатель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inFract` | `fract32_t` | Кодированная дробь, используемая как множитель либо обращаемая перестановкой числителя и знаменателя. † |

**Тип результата LMX:** `fract32_t`.

```c
extern fract32_t fract32_invert ( fract32_t inFract )
```

**Нативный результат:** `fract32_t`.

**Форма вызова [`fract32_invert`](../number.lm2#L12522):**

```lm2
number\fixed\libfixmath\fract32_invert(input_inFract)
```

**Реализация C:** [fract32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-27)

Источник: [fract32.h:24](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L24) · [fract32.h:26](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_invert](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)


<a id="method-capi_c700a5e255bdb3df"></a>
## `fract32_smul`

Выполняет насыщенное (с защитой от переполнения) умножение двух заданных дробей и возвращает результат в виде integer со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inVal` | `int32_t` | Нативное целое, умножаемое на кодированную дробь с насыщением при переполнении. † |
| `inFract` | `fract32_t` | Кодированная дробь, используемая как множитель либо обращаемая перестановкой числителя и знаменателя. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t fract32_smul ( int32_t inVal , fract32_t inFract )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`fract32_smul`](../number.lm2#L12605):**

```lm2
number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
```

**Реализация C:** [fract32.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-36)

Источник: [fract32.h:33](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L33) · [fract32.h:35](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)


<a id="method-capi_3bb07d635308c741"></a>
## `fract32_usmul`

Выполняет unsigned насыщенное умножение (с защитой от переполнения) двух заданных дробей и возвращает результат в виде integer без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inVal` | `uint32_t` | Нативное целое, умножаемое на кодированную дробь с насыщением при переполнении. † |
| `inFract` | `fract32_t` | Кодированная дробь, используемая как множитель либо обращаемая перестановкой числителя и знаменателя. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t fract32_usmul ( uint32_t inVal , fract32_t inFract )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`fract32_usmul`](../number.lm2#L12619):**

```lm2
number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
```

**Реализация C:** [fract32.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-32)

Источник: [fract32.h:29](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L29) · [fract32.h:31](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_usmul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)


<a id="method-capi_f94f26a077d4e61b"></a>
## `uint32_log2`

Выполняет unsigned log-base2 для указанного integer без знака и возвращает результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inVal` | `uint32_t` | Беззнаковое целое для вычисления двоичного логарифма. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t uint32_log2 ( uint32_t inVal )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`uint32_log2`](../number.lm2#L12643):**

```lm2
number\fixed\libfixmath\uint32_log2(input_inVal)
```

<a id="worked-capi_f94f26a077d4e61b"></a>
**Пример на LMX · `uint32_log2`**

Сверим ответ `uint32_log2` с контрольным значением `expected` того же типа.

```lm2
uint32_t: observed number\fixed\libfixmath\uint32_log2(inVal)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [uint32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=ru#line-5)

Источник: [uint32.h:15](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L15) · [uint32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

**По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: uint32_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)
