# base:cephes — справка по методам

Закреплённая версия исходников: `Netlib Cephes double suite (release 2.8-era sources; primary archives verified 2026-11-25)`. Лицензия: LicenseRef-Cephes-Netlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_d0f76abc823ccaa5"></a>
## `lmx_cephes_acos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Значение, арккосинус которого возвращается в радианах. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_acos ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_acos`](../math.lm2#L248):**

```lm2
math\cephes\acos(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [asin.c:306 (acos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=ru#line-306)

Источник: [lmx_cephes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L12) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_35a9f3429093c77c"></a>
## `lmx_cephes_acosh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное значение для вычисления обратного гиперболического косинуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_acosh ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_acosh`](../math.lm2#L253):**

```lm2
math\cephes\acosh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [acosh.c:137 (acosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Facosh.c&lang=ru#line-137)

Источник: [lmx_cephes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L13) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4471672649e43562"></a>
## `lmx_cephes_airy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления функций Эйри и их производных. † |
| `ai` | `@double` | Место для записи Ai(x). † |
| `aip` | `@double` | Место для записи производной Ai'(x). † |
| `bi` | `@double` | Место для записи Bi(x). † |
| `bip` | `@double` | Место для записи производной Bi'(x). † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_airy ( double x , double * ai , double * aip , double * bi , double * bip )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_airy`](../math.lm2#L693):**

```lm2
math\cephes\airy(input_x input_ai input_aip input_bi input_bip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [airy.c:838 (airy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fairy.c&lang=ru#line-838)

Источник: [lmx_cephes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L14) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_23f162730a07fe23"></a>
## `lmx_cephes_asin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Значение, арксинус которого возвращается в радианах. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_asin ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_asin`](../math.lm2#L258):**

```lm2
math\cephes\asin(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [asin.c:255 (asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=ru#line-255)

Источник: [lmx_cephes.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L15) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4145cc15c4127cb7"></a>
## `lmx_cephes_asinh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xx` | `double` | Вещественное значение для вычисления обратного гиперболического синуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_asinh ( double xx )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_asinh`](../math.lm2#L506):**

```lm2
math\cephes\asinh(input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [asinh.c:123 (asinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasinh.c&lang=ru#line-123)

Источник: [lmx_cephes.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L16) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a40fe436376db8ab"></a>
## `lmx_cephes_atan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Значение, арктангенс которого возвращается в радианах. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_atan ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_atan`](../math.lm2#L263):**

```lm2
math\cephes\atan(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [atan.c:191 (atan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=ru#line-191)

Источник: [lmx_cephes.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L17) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_24adec162d878b0d"></a>
## `lmx_cephes_atan2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `double` | Вертикальная компонента для определения угла с учётом квадранта вместе с x. † |
| `x` | `double` | Горизонтальная компонента для определения угла с учётом квадранта вместе с y. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_atan2 ( double y , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_atan2`](../math.lm2#L552):**

```lm2
math\cephes\atan2(input_y input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [atan.c:250 (atan2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=ru#line-250)

Источник: [lmx_cephes.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L18) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_978f960de1e59f21"></a>
## `lmx_cephes_atanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное значение для вычисления обратного гиперболического тангенса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_atanh ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_atanh`](../math.lm2#L268):**

```lm2
math\cephes\atanh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [atanh.c:125 (atanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatanh.c&lang=ru#line-125)

Источник: [lmx_cephes.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L19) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_944098d887a1b712"></a>
## `lmx_cephes_bdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа успехов для вероятности биномиального распределения. † |
| `n` | `int` | Число испытаний Бернулли в биномиальном распределении. † |
| `p` | `double` | Вероятность успеха отдельного испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_bdtr ( int k , int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_bdtr`](../math.lm2#L853):**

```lm2
math\cephes\bdtr(input_k input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bdtr.c:198 (bdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-198)

Источник: [lmx_cephes.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L20) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_cade60fb8ada0294"></a>
## `lmx_cephes_bdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа успехов для вероятности биномиального распределения. † |
| `n` | `int` | Число испытаний Бернулли в биномиальном распределении. † |
| `p` | `double` | Вероятность успеха отдельного испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_bdtrc ( int k , int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_bdtrc`](../math.lm2#L860):**

```lm2
math\cephes\bdtrc(input_k input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bdtr.c:160 (bdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-160)

Источник: [lmx_cephes.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L21) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b89a6ce7ab3a785c"></a>
## `lmx_cephes_bdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа успехов для вероятности биномиального распределения. † |
| `n` | `int` | Число испытаний Бернулли в биномиальном распределении. † |
| `y` | `double` | Заданная накопленная вероятность для поиска вероятности успеха испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_bdtri ( int k , int n , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_bdtri`](../math.lm2#L894):**

```lm2
math\cephes\bdtri(input_k input_n input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bdtr.c:230 (bdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-230)

Источник: [lmx_cephes.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L22) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3d4cb6851988156f"></a>
## `lmx_cephes_beta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Один из двух аргументов формы бета-функции Эйлера. † |
| `b` | `double` | Один из двух аргументов формы бета-функции Эйлера. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_beta ( double a , double b )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_beta`](../math.lm2#L83):**

```lm2
math\cephes\beta(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [beta.c:80 (beta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=ru#line-80)

Источник: [lmx_cephes.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L23) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_97ca91320d4524d0"></a>
## `lmx_cephes_btdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `b` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `x` | `double` | Верхний предел регуляризованного неполного бета-интеграла. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_btdtr ( double a , double b , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_btdtr`](../math.lm2#L117):**

```lm2
math\cephes\btdtr(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [btdtr.c:59 (btdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbtdtr.c&lang=ru#line-59)

Источник: [lmx_cephes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L24) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c97bb84f7b8a882e"></a>
## `lmx_cephes_cabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексное число, модуль которого вычисляется по вещественной и мнимой частям. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cabs ( lmx_cephes_complex * z )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cabs`](../math.lm2#L990):**

```lm2
math\cephes\cabs(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:276 (cabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-276)

Источник: [lmx_cephes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4b1dc55e36f737b4"></a>
## `lmx_cephes_cacos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_cacos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cacos`](../math.lm2#L1000):**

```lm2
math\cephes\cacos(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:642 (cacos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-642)

Источник: [lmx_cephes.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L26) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_039f19eaace562ba"></a>
## `lmx_cephes_cacosh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_cacosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cacosh`](../math.lm2#L1006):**

```lm2
math\cephes\cacosh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:887 (cacosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-887)

Источник: [lmx_cephes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L27) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1891ff982e551417"></a>
## `lmx_cephes_cadd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Правый комплексный операнд в b + a. † |
| `b` | `@lmx_cephes_complex` | Левый комплексный операнд в b + a. † |
| `c` | `@lmx_cephes_complex` | Комплексное число для записи b + a. † |

```c
extern void lmx_cephes_cadd ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cadd`](../math.lm2#L948):**

```lm2
math\cephes\cadd(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:109 (cadd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-109)

Источник: [lmx_cephes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L28) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cephes/cmath/cmplx.c#L145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a4023a9b571e4acf"></a>
## `lmx_cephes_casin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_casin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_casin`](../math.lm2#L1012):**

```lm2
math\cephes\casin(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:524 (casin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-524)

Источник: [lmx_cephes.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L29) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8db993ade65f90c8"></a>
## `lmx_cephes_casinh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_casinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_casinh`](../math.lm2#L1018):**

```lm2
math\cephes\casinh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:805 (casinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-805)

Источник: [lmx_cephes.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L30) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_780145de0f7f77a2"></a>
## `lmx_cephes_catan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_catan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_catan`](../math.lm2#L1024):**

```lm2
math\cephes\catan(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:697 (catan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-697)

Источник: [lmx_cephes.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L31) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9d6ff6c332ef7299"></a>
## `lmx_cephes_catanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_catanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_catanh`](../math.lm2#L1030):**

```lm2
math\cephes\catanh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:971 (catanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-971)

Источник: [lmx_cephes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L32) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_86d2aa733a3ead84"></a>
## `lmx_cephes_cbrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Подкоренное число для вычисления вещественного кубического корня. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cbrt ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cbrt`](../math.lm2#L273):**

```lm2
math\cephes\cbrt(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cbrt.c:61 (cbrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcbrt.c&lang=ru#line-61)

Источник: [lmx_cephes.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L33) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: cbrt (связанная операция C)](https://devdocs.io/c/numeric/math/cbrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9f23fa66d705619d"></a>
## `lmx_cephes_ccos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_ccos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_ccos`](../math.lm2#L1036):**

```lm2
math\cephes\ccos(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:255 (ccos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-255)

Источник: [lmx_cephes.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L34) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_f4edcf6aa4e1abbb"></a>
## `lmx_cephes_ccosh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_ccosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_ccosh`](../math.lm2#L1042):**

```lm2
math\cephes\ccosh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:847 (ccosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-847)

Источник: [lmx_cephes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L35) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_21d837b2e725e75e"></a>
## `lmx_cephes_ccot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_ccot ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_ccot`](../math.lm2#L1048):**

```lm2
math\cephes\ccot(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:365 (ccot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-365)

Источник: [lmx_cephes.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L36) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_849cbfc54ee1a1ad"></a>
## `lmx_cephes_cdiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Правый комплексный операнд в b / a. † |
| `b` | `@lmx_cephes_complex` | Левый комплексный операнд в b / a. † |
| `c` | `@lmx_cephes_complex` | Комплексное число для записи b / a. † |

```c
extern void lmx_cephes_cdiv ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cdiv`](../math.lm2#L955):**

```lm2
math\cephes\cdiv(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:147 (cdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-147)

Источник: [lmx_cephes.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L37) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cephes/cmath/cmplx.c#L145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_33f193c05b17ea37"></a>
## `lmx_cephes_ceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное число для округления вверх до целого значения с плавающей точкой. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_ceil ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_ceil`](../math.lm2#L278):**

```lm2
math\cephes\ceil(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [floor.c:109 (ceil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-109)

Источник: [lmx_cephes.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L38) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_64ce623adcbb719c"></a>
## `lmx_cephes_cexp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_cexp ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cexp`](../math.lm2#L1054):**

```lm2
math\cephes\cexp(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:142 (cexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-142)

Источник: [lmx_cephes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L39) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_66074631b0733a60"></a>
## `lmx_cephes_chbevl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Преобразованная координата ряда; полиномы Чебышёва вычисляются в x/2. † |
| `array` | `@double` | Коэффициенты Чебышёва в обратном порядке, свободный член расположен последним. † |
| `n` | `int` | Количество коэффициентов Чебышёва, а не степень полинома. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_chbevl ( double x , double * array , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_chbevl`](../math.lm2#L655):**

```lm2
math\cephes\chbevl(input_x input_array input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [chbevl.c:60 (chbevl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fchbevl.c&lang=ru#line-60)

Источник: [lmx_cephes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L40) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4b624741c193ecc4"></a>
## `lmx_cephes_chdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `df` | `double` | Число степеней свободы распределения хи-квадрат. † |
| `x` | `double` | Статистика хи-квадрат для вычисления накопленной или дополнительной вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_chdtr ( double df , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_chdtr`](../math.lm2#L166):**

```lm2
math\cephes\chdtr(input_df input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [chdtr.c:173 (chdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-173)

Источник: [lmx_cephes.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L41) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7bd4717bd33137aa"></a>
## `lmx_cephes_chdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `df` | `double` | Число степеней свободы распределения хи-квадрат. † |
| `x` | `double` | Статистика хи-квадрат для вычисления накопленной или дополнительной вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_chdtrc ( double df , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_chdtrc`](../math.lm2#L172):**

```lm2
math\cephes\chdtrc(input_df input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [chdtr.c:159 (chdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-159)

Источник: [lmx_cephes.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L42) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_604d86165337f9ca"></a>
## `lmx_cephes_chdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `df` | `double` | Число степеней свободы распределения хи-квадрат. † |
| `y` | `double` | Заданная дополнительная вероятность хи-квадрат для обратного вычисления. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_chdtri ( double df , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_chdtri`](../math.lm2#L183):**

```lm2
math\cephes\chdtri(input_df input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [chdtr.c:187 (chdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-187)

Источник: [lmx_cephes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L43) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1bd2a7b9cb6cd14d"></a>
## `lmx_cephes_clog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_clog ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_clog`](../math.lm2#L1060):**

```lm2
math\cephes\clog(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:86 (clog)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-86)

Источник: [lmx_cephes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L44) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b0d7f99d1ecf9620"></a>
## `lmx_cephes_cmov`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@` | Исходная память комплексного числа для копирования процедурой представления Cephes. † |
| `b` | `@` | Память для записи копии комплексного числа. † |

```c
extern void lmx_cephes_cmov ( void * a , void * b )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cmov`](../math.lm2#L917):**

```lm2
math\cephes\cmov(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:177 (cmov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-177)

Источник: [lmx_cephes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L45) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4a7215282768c204"></a>
## `lmx_cephes_cmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Правый комплексный операнд в b * a. † |
| `b` | `@lmx_cephes_complex` | Левый комплексный операнд в b * a. † |
| `c` | `@lmx_cephes_complex` | Комплексное число для записи b * a. † |

```c
extern void lmx_cephes_cmul ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cmul`](../math.lm2#L962):**

```lm2
math\cephes\cmul(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:132 (cmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-132)

Источник: [lmx_cephes.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L46) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cephes/cmath/cmplx.c#L145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_38193f032414c977"></a>
## `lmx_cephes_cneg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Комплексное число, вещественная и мнимая части которого меняют знак на месте. † |

```c
extern void lmx_cephes_cneg ( lmx_cephes_complex * a )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cneg`](../math.lm2#L936):**

```lm2
math\cephes\cneg(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:192 (cneg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-192)

Источник: [lmx_cephes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L47) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_103ea02e017b27e8"></a>
## `lmx_cephes_cos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в радианах для вычисления косинуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cos ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cos`](../math.lm2#L283):**

```lm2
math\cephes\cos(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sin.c:297 (cos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-297)

Источник: [lmx_cephes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L48) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3b1a44b875dcf302"></a>
## `lmx_cephes_cosdg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в градусах для тригонометрической функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cosdg ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cosdg`](../math.lm2#L288):**

```lm2
math\cephes\cosdg(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sindg.c:251 (cosdg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=ru#line-251)

Источник: [lmx_cephes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L49) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_762e6f1f1531a4a1"></a>
## `lmx_cephes_cosh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественный операнд гиперболического косинуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cosh ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cosh`](../math.lm2#L293):**

```lm2
math\cephes\cosh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cosh.c:58 (cosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcosh.c&lang=ru#line-58)

Источник: [lmx_cephes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L50) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_800edf20ab65f556"></a>
## `lmx_cephes_cosm1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в радианах для вычисления cos(x) - 1 с сохранением точности около нуля. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cosm1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cosm1`](../math.lm2#L298):**

```lm2
math\cephes\cosm1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unity.c:128 (cosm1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-128)

Источник: [lmx_cephes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L51) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_20613088699937fa"></a>
## `lmx_cephes_cot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в радианах для вычисления котангенса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cot ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cot`](../math.lm2#L303):**

```lm2
math\cephes\cot(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tan.c:219 (cot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=ru#line-219)

Источник: [lmx_cephes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L52) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ac1e6f999e920703"></a>
## `lmx_cephes_cotdg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в градусах для тригонометрической функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_cotdg ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_cotdg`](../math.lm2#L308):**

```lm2
math\cephes\cotdg(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tandg.c:171 (cotdg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=ru#line-171)

Источник: [lmx_cephes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L53) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2cdb10261f5d1854"></a>
## `lmx_cephes_cpow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Комплексное основание, возводимое в степень z. † |
| `z` | `@lmx_cephes_complex` | Комплексный показатель степени основания a. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи a в степени z. † |

```c
extern void lmx_cephes_cpow ( lmx_cephes_complex * a , lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_cpow`](../math.lm2#L981):**

```lm2
math\cephes\cpow(input_a input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:1018 (cpow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-1018)

Источник: [lmx_cephes.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L54) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_27e9f2e9c2935760"></a>
## `lmx_cephes_csin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_csin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_csin`](../math.lm2#L1066):**

```lm2
math\cephes\csin(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:187 (csin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-187)

Источник: [lmx_cephes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L55) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_87b33880182eb270"></a>
## `lmx_cephes_csinh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_csinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_csinh`](../math.lm2#L1072):**

```lm2
math\cephes\csinh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:765 (csinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-765)

Источник: [lmx_cephes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L56) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fa5883bd46bf232c"></a>
## `lmx_cephes_csqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_csqrt ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_csqrt`](../math.lm2#L1078):**

```lm2
math\cephes\csqrt(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:390 (csqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-390)

Источник: [lmx_cephes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L57) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_476aee6ffab92ca6"></a>
## `lmx_cephes_csub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Правый комплексный операнд в b - a. † |
| `b` | `@lmx_cephes_complex` | Левый комплексный операнд в b - a. † |
| `c` | `@lmx_cephes_complex` | Комплексное число для записи b - a. † |

```c
extern void lmx_cephes_csub ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_csub`](../math.lm2#L969):**

```lm2
math\cephes\csub(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:121 (csub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-121)

Источник: [lmx_cephes.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L58) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cephes/cmath/cmplx.c#L121)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a0e696bf7526bb41"></a>
## `lmx_cephes_ctan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_ctan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_ctan`](../math.lm2#L1084):**

```lm2
math\cephes\ctan(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:304 (ctan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-304)

Источник: [lmx_cephes.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L59) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_d851703cf6a9eb23"></a>
## `lmx_cephes_ctanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Комплексный операнд выбранной аналитической математической функции. † |
| `w` | `@lmx_cephes_complex` | Комплексное число для записи результата аналитической функции. † |

```c
extern void lmx_cephes_ctanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_cephes_ctanh`](../math.lm2#L1090):**

```lm2
math\cephes\ctanh(input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [clog.c:929 (ctanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-929)

Источник: [lmx_cephes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L60) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_abc34594e0e81356"></a>
## `lmx_cephes_drand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@double` | Место для записи псевдослучайного значения из интервала [1,2). † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_drand ( double * a )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_drand`](../math.lm2#L927):**

```lm2
math\cephes\drand(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [drand.c:106 (drand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fdrand.c&lang=ru#line-106)

Источник: [lmx_cephes.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L61) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_24f08cafb8396540"></a>
## `lmx_cephes_erf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Верхний предел интегрирования функции ошибок Гаусса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_erf ( double x )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
math\cephes\erf(0.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_cephes_erf`](../math.lm2#L313):**

```lm2
math\cephes\erf(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ndtr.c:513 (erf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-513)

Источник: [lmx_cephes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L62) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2244a9b566f386bc"></a>
## `lmx_cephes_erfc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Точка вычисления дополнительной функции ошибок Гаусса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_erfc ( double a )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_erfc`](../math.lm2#L30):**

```lm2
math\cephes\erfc(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ndtr.c:435 (erfc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-435)

Источник: [lmx_cephes.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L63) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3a27dd670e4aa6a9"></a>
## `lmx_cephes_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Показатель степени, в которую возводится e. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_exp ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_exp`](../math.lm2#L318):**

```lm2
math\cephes\exp(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp.c:154 (exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp.c&lang=ru#line-154)

Источник: [lmx_cephes.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L64) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_97202826a3bde671"></a>
## `lmx_cephes_exp10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Показатель степени, в которую возводится десять. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_exp10 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_exp10`](../math.lm2#L323):**

```lm2
math\cephes\exp10(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp10.c:173 (exp10)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp10.c&lang=ru#line-173)

Источник: [lmx_cephes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L65) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c88e9af4ff5e26f6"></a>
## `lmx_cephes_exp2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Показатель степени, в которую возводится два. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_exp2 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_exp2`](../math.lm2#L328):**

```lm2
math\cephes\exp2(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp2.c:137 (exp2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp2.c&lang=ru#line-137)

Источник: [lmx_cephes.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L66) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_967acf6696dc27a8"></a>
## `lmx_cephes_expm1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Показатель для вычисления exp(x) - 1 с сохранением точности около нуля. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_expm1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_expm1`](../math.lm2#L333):**

```lm2
math\cephes\expm1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unity.c:89 (expm1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-89)

Источник: [lmx_cephes.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L67) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_0bbde0c5eb7d50c6"></a>
## `lmx_cephes_expx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное число, которое возводится в квадрат при вычислении exp(sign*x*x). † |
| `sign` | `int` | Выбирает exp(-x*x) при отрицательном значении и exp(x*x) иначе. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_expx2 ( double x , int sign )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_expx2`](../math.lm2#L641):**

```lm2
math\cephes\expx2(input_x input_sign)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [expx2.c:61 (expx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fexpx2.c&lang=ru#line-61)

Источник: [lmx_cephes.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L68) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2603c5b1ed9f2fc2"></a>
## `lmx_cephes_fabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное значение, модуль которого возвращается. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_fabs ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_fabs`](../math.lm2#L338):**

```lm2
math\cephes\fabs(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fabs.c:32 (fabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffabs.c&lang=ru#line-32)

Источник: [lmx_cephes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L69) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: fabs (связанная операция C)](https://devdocs.io/c/numeric/math/fabs) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c453e31f54c0feda"></a>
## `lmx_cephes_fdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ia` | `int` | Число степеней свободы числителя F-распределения. † |
| `ib` | `int` | Число степеней свободы знаменателя F-распределения. † |
| `x` | `double` | F-статистика для вычисления накопленной или дополнительной вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_fdtr ( int ia , int ib , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_fdtr`](../math.lm2#L820):**

```lm2
math\cephes\fdtr(input_ia input_ib input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fdtr.c:190 (fdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-190)

Источник: [lmx_cephes.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L70) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_996fbef5919c8956"></a>
## `lmx_cephes_fdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ia` | `int` | Число степеней свободы числителя F-распределения. † |
| `ib` | `int` | Число степеней свободы знаменателя F-распределения. † |
| `x` | `double` | F-статистика для вычисления накопленной или дополнительной вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_fdtrc ( int ia , int ib , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_fdtrc`](../math.lm2#L827):**

```lm2
math\cephes\fdtrc(input_ia input_ib input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fdtr.c:171 (fdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-171)

Источник: [lmx_cephes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L71) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_dcae7805832092b5"></a>
## `lmx_cephes_fdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ia` | `int` | Число степеней свободы числителя F-распределения. † |
| `ib` | `int` | Число степеней свободы знаменателя F-распределения. † |
| `y` | `double` | Заданная дополнительная вероятность F-распределения для обратного вычисления. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_fdtri ( int ia , int ib , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_fdtri`](../math.lm2#L840):**

```lm2
math\cephes\fdtri(input_ia input_ib input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fdtr.c:209 (fdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-209)

Источник: [lmx_cephes.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L72) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4865d2fab3cdfd57"></a>
## `lmx_cephes_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное число для округления вниз до целого значения с плавающей точкой. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_floor ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_floor`](../math.lm2#L343):**

```lm2
math\cephes\floor(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [floor.c:166 (floor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-166)

Источник: [lmx_cephes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L73) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_0fe0ddce9b8a55e6"></a>
## `lmx_cephes_frexp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Число с плавающей точкой для разложения на двоичный показатель и дробь либо масштабирования степенью двух. † |
| `pw2` | `@int` | Место для записи выделенного двоичного показателя. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_frexp ( double x , int * pw2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_frexp`](../math.lm2#L705):**

```lm2
math\cephes\frexp(input_x input_pw2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [floor.c:252 (frexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-252)

Источник: [lmx_cephes.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L74) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_6bf54a6c5d8fab87"></a>
## `lmx_cephes_gamma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная точка вычисления гамма-функции Эйлера. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_gamma ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_gamma`](../math.lm2#L348):**

```lm2
math\cephes\gamma(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gamma.c:324 (gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=ru#line-324)

Источник: [lmx_cephes.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L75) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_41ebe945bc9f9968"></a>
## `lmx_cephes_gdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр интенсивности гамма-распределения — множитель x в igam(b,a*x). † |
| `b` | `double` | Параметр формы гамма-распределения. † |
| `x` | `double` | Неотрицательная граница вычисления накопленной или дополнительной гамма-вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_gdtr ( double a , double b , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_gdtr`](../math.lm2#L124):**

```lm2
math\cephes\gdtr(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gdtr.c:106 (gdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=ru#line-106)

Источник: [lmx_cephes.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_566a23eb87d7595d"></a>
## `lmx_cephes_gdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр интенсивности гамма-распределения — множитель x в igam(b,a*x). † |
| `b` | `double` | Параметр формы гамма-распределения. † |
| `x` | `double` | Неотрицательная граница вычисления накопленной или дополнительной гамма-вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_gdtrc ( double a , double b , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_gdtrc`](../math.lm2#L131):**

```lm2
math\cephes\gdtrc(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gdtr.c:120 (gdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=ru#line-120)

Источник: [lmx_cephes.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L77) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c15fae9fbbe95bd2"></a>
## `lmx_cephes_hyp2f0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `b` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `x` | `double` | Координата вычисления гипергеометрического ряда. † |
| `type` | `int` | Выбор поправки сходимости асимптотического ряда; значения 1 и 2 задают разные формулы. † |
| `err` | `@double` | Выходная оценка численной погрешности вычисления ряда. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_hyp2f0 ( double a , double b , double x , int type , double * err )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_hyp2f0`](../math.lm2#L607):**

```lm2
math\cephes\hyp2f0(input_a input_b input_x input_type input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hyperg.c:288 (hyp2f0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=ru#line-288)

Источник: [lmx_cephes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L78) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_50287f84c7eb321c"></a>
## `lmx_cephes_hyp2f1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `b` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `c` | `double` | Нижний гипергеометрический параметр: задаёт восходящий факториал в знаменателе членов ряда. † |
| `x` | `double` | Координата вычисления гипергеометрического ряда. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_hyp2f1 ( double a , double b , double c , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_hyp2f1`](../math.lm2#L104):**

```lm2
math\cephes\hyp2f1(input_a input_b input_c input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hyp2f1.c:111 (hyp2f1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyp2f1.c&lang=ru#line-111)

Источник: [lmx_cephes.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L79) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2ab82dd99bb7d232"></a>
## `lmx_cephes_hyperg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `b` | `double` | Нижний гипергеометрический параметр: задаёт восходящий факториал в знаменателе членов ряда. † |
| `x` | `double` | Координата вычисления гипергеометрического ряда. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_hyperg ( double a , double b , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_hyperg`](../math.lm2#L138):**

```lm2
math\cephes\hyperg(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hyperg.c:87 (hyperg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=ru#line-87)

Источник: [lmx_cephes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L80) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_20a89ab2d387434d"></a>
## `lmx_cephes_hypot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Одна из двух ортогональных компонент в sqrt(x*x + y*y). † |
| `y` | `double` | Одна из двух ортогональных компонент в sqrt(x*x + y*y). † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_hypot ( double x , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_hypot`](../math.lm2#L517):**

```lm2
math\cephes\hypot(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cmplx.c:453 (hypot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-453)

Источник: [lmx_cephes.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L81) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7b69cf027ab912fc"></a>
## `lmx_cephes_i0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_i0 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_i0`](../math.lm2#L353):**

```lm2
math\cephes\i0(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i0.c:362 (i0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=ru#line-362)

Источник: [lmx_cephes.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L82) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_59ef14d2fa826279"></a>
## `lmx_cephes_i0e`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_i0e ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_i0e`](../math.lm2#L358):**

```lm2
math\cephes\i0e(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i0.c:382 (i0e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=ru#line-382)

Источник: [lmx_cephes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L83) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b394033154b56874"></a>
## `lmx_cephes_i1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_i1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_i1`](../math.lm2#L363):**

```lm2
math\cephes\i1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i1.c:362 (i1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=ru#line-362)

Источник: [lmx_cephes.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L84) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_f40f329e00ddff66"></a>
## `lmx_cephes_i1e`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_i1e ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_i1e`](../math.lm2#L368):**

```lm2
math\cephes\i1e(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i1.c:384 (i1e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=ru#line-384)

Источник: [lmx_cephes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L85) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ed9f71827176b4eb"></a>
## `lmx_cephes_igam`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр формы регуляризованного неполного гамма-интеграла. † |
| `x` | `double` | Граница неполного гамма-интеграла: верхняя для igam и нижняя для igamc. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_igam ( double a , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_igam`](../math.lm2#L149):**

```lm2
math\cephes\igam(input_a input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [igam.c:176 (igam)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=ru#line-176)

Источник: [lmx_cephes.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L86) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ff5664c65ac90418"></a>
## `lmx_cephes_igamc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр формы регуляризованного неполного гамма-интеграла. † |
| `x` | `double` | Граница неполного гамма-интеграла: верхняя для igam и нижняя для igamc. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_igamc ( double a , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_igamc`](../math.lm2#L155):**

```lm2
math\cephes\igamc(input_a input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [igam.c:101 (igamc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=ru#line-101)

Источник: [lmx_cephes.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L87) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_30214e8682b4a6d1"></a>
## `lmx_cephes_igami`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр формы регуляризованного неполного гамма-интеграла. † |
| `y0` | `double` | Заданная дополнительная гамма-вероятность для поиска границы интегрирования. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_igami ( double a , double y0 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_igami`](../math.lm2#L46):**

```lm2
math\cephes\igami(input_a input_y0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [igami.c:66 (igami)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figami.c&lang=ru#line-66)

Источник: [lmx_cephes.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L88) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_be93f7badc87f7dd"></a>
## `lmx_cephes_incbet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aa` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `bb` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `xx` | `double` | Верхний предел регуляризованного неполного бета-интеграла. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_incbet ( double aa , double bb , double xx )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_incbet`](../math.lm2#L59):**

```lm2
math\cephes\incbet(input_aa input_bb input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [incbet.c:90 (incbet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbet.c&lang=ru#line-90)

Источник: [lmx_cephes.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L89) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_58112c544d8114ce"></a>
## `lmx_cephes_incbi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aa` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `bb` | `double` | Параметр формы бета-распределения или неполного бета-интеграла. † |
| `yy0` | `double` | Заданная накопленная вероятность бета-распределения, для которой ищется предел интегрирования. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_incbi ( double aa , double bb , double yy0 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_incbi`](../math.lm2#L72):**

```lm2
math\cephes\incbi(input_aa input_bb input_yy0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [incbi.c:62 (incbi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbi.c&lang=ru#line-62)

Источник: [lmx_cephes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L90) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_df723c3806466f09"></a>
## `lmx_cephes_isfinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Число с плавающей точкой, проверяемое на конечность. † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_isfinite ( double x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_isfinite`](../math.lm2#L487):**

```lm2
math\cephes\isfinite(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [isnan.c:188 (isfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-188)

Источник: [lmx_cephes.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L91) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fb1d2f31c3d08586"></a>
## `lmx_cephes_isnan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Число с плавающей точкой, проверяемое на представление NaN. † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_isnan ( double x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_isnan`](../math.lm2#L492):**

```lm2
math\cephes\isnan(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [isnan.c:119 (isnan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-119)

Источник: [lmx_cephes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L92) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4c2d3f6dc47dd96f"></a>
## `lmx_cephes_iv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `double` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_iv ( double v , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_iv`](../math.lm2#L227):**

```lm2
math\cephes\iv(input_v input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [iv.c:68 (iv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fiv.c&lang=ru#line-68)

Источник: [lmx_cephes.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L93) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_616cc384f435c862"></a>
## `lmx_cephes_j0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_j0 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_j0`](../math.lm2#L373):**

```lm2
math\cephes\j0(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [j0.c:475 (j0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=ru#line-475)

Источник: [lmx_cephes.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L94) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fde57f70be327a65"></a>
## `lmx_cephes_j1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_j1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_j1`](../math.lm2#L378):**

```lm2
math\cephes\j1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [j1.c:461 (j1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=ru#line-461)

Источник: [lmx_cephes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L95) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_017328047092df67"></a>
## `lmx_cephes_jn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_jn ( int n , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_jn`](../math.lm2#L800):**

```lm2
math\cephes\jn(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [jn.c:58 (jn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjn.c&lang=ru#line-58)

Источник: [lmx_cephes.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L96) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fbe34eb57b8fec77"></a>
## `lmx_cephes_jv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `double` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_jv ( double n , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_jv`](../math.lm2#L207):**

```lm2
math\cephes\jv(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [jv.c:92 (jv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjv.c&lang=ru#line-92)

Источник: [lmx_cephes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L97) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8a8f219dc59e0f23"></a>
## `lmx_cephes_k0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_k0 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_k0`](../math.lm2#L383):**

```lm2
math\cephes\k0(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [k0.c:288 (k0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=ru#line-288)

Источник: [lmx_cephes.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L98) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7783b2f99901ada6"></a>
## `lmx_cephes_k0e`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_k0e ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_k0e`](../math.lm2#L388):**

```lm2
math\cephes\k0e(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [k0.c:313 (k0e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=ru#line-313)

Источник: [lmx_cephes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L99) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_082329147ff27dab"></a>
## `lmx_cephes_k1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_k1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_k1`](../math.lm2#L393):**

```lm2
math\cephes\k1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [k1.c:291 (k1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=ru#line-291)

Источник: [lmx_cephes.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L100) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fe3606bfbf803200"></a>
## `lmx_cephes_k1e`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_k1e ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_k1e`](../math.lm2#L398):**

```lm2
math\cephes\k1e(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [k1.c:316 (k1e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=ru#line-316)

Источник: [lmx_cephes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L101) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1f8627eb51453e62"></a>
## `lmx_cephes_kn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nn` | `int` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_kn ( int nn , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_kn`](../math.lm2#L778):**

```lm2
math\cephes\kn(input_nn input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kn.c:94 (kn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fkn.c&lang=ru#line-94)

Источник: [lmx_cephes.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L102) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8d0c572c6f8a0a5f"></a>
## `lmx_cephes_kolmogi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `double` | Хвостовая вероятность для поиска отклонения Смирнова или предельного распределения Колмогорова. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_kolmogi ( double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_kolmogi`](../math.lm2#L216):**

```lm2
math\cephes\kolmogi(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kolmogorov.c:160 (kolmogi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-160)

Источник: [lmx_cephes.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L103) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_352d21b2df962a7b"></a>
## `lmx_cephes_kolmogorov`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `double` | Масштабированное отклонение эмпирического распределения для предельной хвостовой вероятности Колмогорова. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_kolmogorov ( double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_kolmogorov`](../math.lm2#L532):**

```lm2
math\cephes\kolmogorov(input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kolmogorov.c:93 (kolmogorov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-93)

Источник: [lmx_cephes.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L104) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c9fb036b4deff8fa"></a>
## `lmx_cephes_lbeta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Один из двух аргументов формы бета-функции Эйлера. † |
| `b` | `double` | Один из двух аргументов формы бета-функции Эйлера. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_lbeta ( double a , double b )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_lbeta`](../math.lm2#L89):**

```lm2
math\cephes\lbeta(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [beta.c:140 (lbeta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=ru#line-140)

Источник: [lmx_cephes.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L105) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_5a478906bb005183"></a>
## `lmx_cephes_ldexp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Число с плавающей точкой для разложения на двоичный показатель и дробь либо масштабирования степенью двух. † |
| `pw2` | `int` | Целый двоичный показатель, по которому x умножается на соответствующую степень двух. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_ldexp ( double x , int pw2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_ldexp`](../math.lm2#L630):**

```lm2
math\cephes\ldexp(input_x input_pw2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [floor.c:359 (ldexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-359)

Источник: [lmx_cephes.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L106) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_80a79e8e9c782b07"></a>
## `lmx_cephes_lgam`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная точка вычисления логарифма модуля гамма-функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_lgam ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_lgam`](../math.lm2#L403):**

```lm2
math\cephes\lgam(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gamma.c:577 (lgam)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=ru#line-577)

Источник: [lmx_cephes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L107) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b3a357fa97b30a34"></a>
## `lmx_cephes_log`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Положительное число для вычисления натурального логарифма. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_log ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_log`](../math.lm2#L408):**

```lm2
math\cephes\log(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:209 (log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog.c&lang=ru#line-209)

Источник: [lmx_cephes.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L108) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_edf5bff2e4c2e8d0"></a>
## `lmx_cephes_log10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Положительное число для вычисления десятичного логарифма. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_log10 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_log10`](../math.lm2#L413):**

```lm2
math\cephes\log10(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log10.c:157 (log10)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog10.c&lang=ru#line-157)

Источник: [lmx_cephes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L109) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ac06760dd65e0edb"></a>
## `lmx_cephes_log1p`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Приращение к единице перед вычислением натурального логарифма. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_log1p ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_log1p`](../math.lm2#L418):**

```lm2
math\cephes\log1p(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unity.c:56 (log1p)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-56)

Источник: [lmx_cephes.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L110) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8e816e1b7f7cfe00"></a>
## `lmx_cephes_log2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Положительное число для вычисления двоичного логарифма. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_log2 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_log2`](../math.lm2#L423):**

```lm2
math\cephes\log2(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log2.c:218 (log2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog2.c&lang=ru#line-218)

Источник: [lmx_cephes.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2a187df77e099022"></a>
## `lmx_cephes_mtherr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `@char` | Имя математической процедуры, сообщающей об ошибке. † |
| `code` | `int` | Код математической ошибки Cephes, например ошибки области, особенности или переполнения. † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_mtherr ( char * name , int code )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_mtherr`](../math.lm2#L906):**

```lm2
math\cephes\mtherr(input_name input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mtherr.c:77 (mtherr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fmtherr.c&lang=ru#line-77)

Источник: [lmx_cephes.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L112) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ea507ad91d925964"></a>
## `lmx_cephes_nbdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа неудач для вероятности отрицательного биномиального распределения. † |
| `n` | `int` | Требуемое число успехов в отрицательном биномиальном распределении. † |
| `p` | `double` | Вероятность успеха отдельного испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_nbdtr ( int k , int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_nbdtr`](../math.lm2#L867):**

```lm2
math\cephes\nbdtr(input_k input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nbdtr.c:147 (nbdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-147)

Источник: [lmx_cephes.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L113) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7807d590b7e6205e"></a>
## `lmx_cephes_nbdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа неудач для вероятности отрицательного биномиального распределения. † |
| `n` | `int` | Требуемое число успехов в отрицательном биномиальном распределении. † |
| `p` | `double` | Вероятность успеха отдельного испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_nbdtrc ( int k , int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_nbdtrc`](../math.lm2#L874):**

```lm2
math\cephes\nbdtrc(input_k input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nbdtr.c:125 (nbdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-125)

Источник: [lmx_cephes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L114) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b073c73baa3ee385"></a>
## `lmx_cephes_nbdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Граница числа неудач для вероятности отрицательного биномиального распределения. † |
| `n` | `int` | Требуемое число успехов в отрицательном биномиальном распределении. † |
| `p` | `double` | Заданная накопленная вероятность для поиска вероятности успеха испытания Бернулли. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_nbdtri ( int k , int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_nbdtri`](../math.lm2#L881):**

```lm2
math\cephes\nbdtri(input_k input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nbdtr.c:168 (nbdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-168)

Источник: [lmx_cephes.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L115) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b6c2d7ef91645c69"></a>
## `lmx_cephes_ndtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Координата стандартного нормального распределения, накопленная вероятность которой возвращается. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_ndtr ( double a )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_ndtr`](../math.lm2#L35):**

```lm2
math\cephes\ndtr(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ndtr.c:404 (ndtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-404)

Источник: [lmx_cephes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L116) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_f95e398fdfa64a9a"></a>
## `lmx_cephes_ndtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y0` | `double` | Накопленная вероятность стандартного нормального распределения для поиска квантиля. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_ndtri ( double y0 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_ndtri`](../math.lm2#L541):**

```lm2
math\cephes\ndtri(input_y0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ndtri.c:372 (ndtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtri.c&lang=ru#line-372)

Источник: [lmx_cephes.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L117) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3887f01ee3306290"></a>
## `lmx_cephes_onef2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `b` | `double` | Нижний гипергеометрический параметр: задаёт восходящий факториал в знаменателе членов ряда. † |
| `c` | `double` | Нижний гипергеометрический параметр: задаёт восходящий факториал в знаменателе членов ряда. † |
| `x` | `double` | Координата вычисления гипергеометрического ряда. † |
| `err` | `@double` | Выходная оценка численной погрешности вычисления ряда. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_onef2 ( double a , double b , double c , double x , double * err )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_onef2`](../math.lm2#L580):**

```lm2
math\cephes\onef2(input_a input_b input_c input_x input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [struve.c:60 (onef2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-60)

Источник: [lmx_cephes.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L118) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a055bd6490b30c33"></a>
## `lmx_cephes_p1evl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Точка вычисления полинома. † |
| `coef` | `@double` | Коэффициенты полинома в порядке убывания степеней; p1evl не хранит старший единичный коэффициент. † |
| `N` | `int` | Степень полинома; p1evl предполагает, что старший коэффициент равен единице. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_p1evl ( double x , double * coef , int N )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_p1evl`](../math.lm2#L668):**

```lm2
math\cephes\p1evl(input_x input_coef input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [polevl.c:79 (p1evl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=ru#line-79)

Источник: [lmx_cephes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L119) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_16fdb4ea79d2f459"></a>
## `lmx_cephes_pdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Целая граница числа событий для вероятности Пуассона. † |
| `m` | `double` | Среднее число событий распределения Пуассона. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_pdtr ( int k , double m )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_pdtr`](../math.lm2#L717):**

```lm2
math\cephes\pdtr(input_k input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdtr.c:154 (pdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-154)

Источник: [lmx_cephes.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L120) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_091c70c14424b659"></a>
## `lmx_cephes_pdtrc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Целая граница числа событий для вероятности Пуассона. † |
| `m` | `double` | Среднее число событий распределения Пуассона. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_pdtrc ( int k , double m )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_pdtrc`](../math.lm2#L723):**

```lm2
math\cephes\pdtrc(input_k input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdtr.c:137 (pdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-137)

Источник: [lmx_cephes.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L121) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a5ad1332305dd793"></a>
## `lmx_cephes_pdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Целая граница числа событий для вероятности Пуассона. † |
| `y` | `double` | Заданная накопленная вероятность Пуассона для определения среднего числа событий. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_pdtri ( int k , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_pdtri`](../math.lm2#L756):**

```lm2
math\cephes\pdtri(input_k input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdtr.c:170 (pdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-170)

Источник: [lmx_cephes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L122) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_36c7d9582c3b9667"></a>
## `lmx_cephes_polevl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Точка вычисления полинома. † |
| `coef` | `@double` | Коэффициенты полинома в порядке убывания степеней; p1evl не хранит старший единичный коэффициент. † |
| `N` | `int` | Степень полинома; p1evl предполагает, что старший коэффициент равен единице. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_polevl ( double x , double * coef , int N )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_polevl`](../math.lm2#L675):**

```lm2
math\cephes\polevl(input_x input_coef input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [polevl.c:53 (polevl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=ru#line-53)

Источник: [lmx_cephes.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L123) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e6847b79377ea5d9"></a>
## `lmx_cephes_pow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Основание возведения в степень. † |
| `y` | `double` | Вещественный показатель степени для x. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_pow ( double x , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_pow`](../math.lm2#L523):**

```lm2
math\cephes\pow(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow.c:366 (pow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpow.c&lang=ru#line-366)

Источник: [lmx_cephes.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L124) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3e15da4c096424a9"></a>
## `lmx_cephes_powi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Основание возведения в степень. † |
| `nn` | `int` | Целый показатель степени для x. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_powi ( double x , int nn )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_powi`](../math.lm2#L619):**

```lm2
math\cephes\powi(input_x input_nn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [powi.c:57 (powi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpowi.c&lang=ru#line-57)

Источник: [lmx_cephes.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L125) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9c1524978f2145f9"></a>
## `lmx_cephes_psi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная точка вычисления дигамма-функции — логарифмической производной гамма-функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_psi ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_psi`](../math.lm2#L428):**

```lm2
math\cephes\psi(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [psi.c:122 (psi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fpsi.c&lang=ru#line-122)

Источник: [lmx_cephes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L126) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b34f901217b6203d"></a>
## `lmx_cephes_radian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Слагаемое угла в градусах для преобразования в радианы. † |
| `m` | `double` | Слагаемое угла в угловых минутах для преобразования в радианы. † |
| `s` | `double` | Слагаемое угла в угловых секундах для преобразования в радианы. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_radian ( double d , double m , double s )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_radian`](../math.lm2#L196):**

```lm2
math\cephes\radian(input_d input_m input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sin.c:382 (radian)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-382)

Источник: [lmx_cephes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L127) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3290dcc3350c1ec6"></a>
## `lmx_cephes_round`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественное число для округления до ближайшего целого значения с плавающей точкой. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_round ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_round`](../math.lm2#L433):**

```lm2
math\cephes\round(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [round.c:42 (round)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fround.c&lang=ru#line-42)

Источник: [lmx_cephes.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L128) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_48b8519ef3f82eda"></a>
## `lmx_cephes_signbit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Число с плавающей точкой, у которого проверяется знаковый бит. † |

**Тип результата LMX:** `int`.

```c
extern int lmx_cephes_signbit ( double x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_cephes_signbit`](../math.lm2#L497):**

```lm2
math\cephes\signbit(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [isnan.c:78 (signbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-78)

Источник: [lmx_cephes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L129) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_094c01a96c8b3ba0"></a>
## `lmx_cephes_sin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в радианах для вычисления синуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_sin ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_sin`](../math.lm2#L438):**

```lm2
math\cephes\sin(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sin.c:217 (sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-217)

Источник: [lmx_cephes.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L130) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e5fb67267e74e3fb"></a>
## `lmx_cephes_sindg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в градусах для тригонометрической функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_sindg ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_sindg`](../math.lm2#L443):**

```lm2
math\cephes\sindg(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sindg.c:186 (sindg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=ru#line-186)

Источник: [lmx_cephes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L131) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e158425d03ad201f"></a>
## `lmx_cephes_sinh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественный операнд гиперболического синуса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_sinh ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_sinh`](../math.lm2#L448):**

```lm2
math\cephes\sinh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sinh.c:111 (sinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsinh.c&lang=ru#line-111)

Источник: [lmx_cephes.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L132) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a81ee6f87fe5c0a3"></a>
## `lmx_cephes_smirnov`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Размер выборки для одностороннего распределения Смирнова. † |
| `e` | `double` | Одностороннее отклонение эмпирического распределения для вычисления хвоста Смирнова. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_smirnov ( int n , double e )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_smirnov`](../math.lm2#L767):**

```lm2
math\cephes\smirnov(input_n input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kolmogorov.c:41 (smirnov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-41)

Источник: [lmx_cephes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L133) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_63f7fc0bed4fb38b"></a>
## `lmx_cephes_smirnovi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Размер выборки для одностороннего распределения Смирнова. † |
| `p` | `double` | Хвостовая вероятность для поиска отклонения Смирнова или предельного распределения Колмогорова. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_smirnovi ( int n , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_smirnovi`](../math.lm2#L789):**

```lm2
math\cephes\smirnovi(input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kolmogorov.c:118 (smirnovi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-118)

Источник: [lmx_cephes.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L134) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ea061486af6a4996"></a>
## `lmx_cephes_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Подкоренное число для вычисления квадратного корня. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_sqrt ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_sqrt`](../math.lm2#L453):**

```lm2
math\cephes\sqrt(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sqrt.c:57 (sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsqrt.c&lang=ru#line-57)

Источник: [lmx_cephes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L135) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_bf6f05ddc57f5e64"></a>
## `lmx_cephes_stdtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Число степеней свободы t-распределения Стьюдента. † |
| `t` | `double` | t-статистика Стьюдента для вычисления накопленной вероятности. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_stdtr ( int k , double t )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_stdtr`](../math.lm2#L745):**

```lm2
math\cephes\stdtr(input_k input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stdtr.c:100 (stdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=ru#line-100)

Источник: [lmx_cephes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L136) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e26c6f443f5d18d0"></a>
## `lmx_cephes_stdtri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Число степеней свободы t-распределения Стьюдента. † |
| `p` | `double` | Накопленная вероятность t-распределения для поиска квантиля. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_stdtri ( int k , double p )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_stdtri`](../math.lm2#L734):**

```lm2
math\cephes\stdtri(input_k input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stdtr.c:187 (stdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=ru#line-187)

Источник: [lmx_cephes.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L137) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e6aa6da07e327a33"></a>
## `lmx_cephes_struve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `double` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_struve ( double v , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_struve`](../math.lm2#L233):**

```lm2
math\cephes\struve(input_v input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [struve.c:217 (struve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-217)

Источник: [lmx_cephes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L138) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3ae68267f3453f3f"></a>
## `lmx_cephes_tan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в радианах для вычисления тангенса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_tan ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_tan`](../math.lm2#L458):**

```lm2
math\cephes\tan(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tan.c:199 (tan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=ru#line-199)

Источник: [lmx_cephes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L139) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7997c922227d0171"></a>
## `lmx_cephes_tandg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Угол в градусах для тригонометрической функции. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_tandg ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_tandg`](../math.lm2#L463):**

```lm2
math\cephes\tandg(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tandg.c:163 (tandg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=ru#line-163)

Источник: [lmx_cephes.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L140) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3f7b99dcac384602"></a>
## `lmx_cephes_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественный операнд гиперболического тангенса. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_tanh ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_tanh`](../math.lm2#L468):**

```lm2
math\cephes\tanh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tanh.c:107 (tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftanh.c&lang=ru#line-107)

Источник: [lmx_cephes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L141) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b682b2a0c3c3a97c"></a>
## `lmx_cephes_threef0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `b` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `c` | `double` | Верхний гипергеометрический параметр: задаёт восходящий факториал в числителе членов ряда. † |
| `x` | `double` | Координата вычисления гипергеометрического ряда. † |
| `err` | `@double` | Выходная оценка численной погрешности вычисления ряда. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_threef0 ( double a , double b , double c , double x , double * err )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_threef0`](../math.lm2#L589):**

```lm2
math\cephes\threef0(input_a input_b input_c input_x input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [struve.c:129 (threef0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-129)

Источник: [lmx_cephes.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L142) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_85e7ada6e657044e"></a>
## `lmx_cephes_y0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_y0 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_y0`](../math.lm2#L473):**

```lm2
math\cephes\y0(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [j0.c:518 (y0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=ru#line-518)

Источник: [lmx_cephes.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L143) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_978dd0d6fe5fa5f7"></a>
## `lmx_cephes_y1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_y1 ( double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_y1`](../math.lm2#L478):**

```lm2
math\cephes\y1(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [j1.c:490 (y1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=ru#line-490)

Источник: [lmx_cephes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L144) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a8eb03180ce9191b"></a>
## `lmx_cephes_yn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_yn ( int n , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_yn`](../math.lm2#L806):**

```lm2
math\cephes\yn(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [yn.c:65 (yn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fyn.c&lang=ru#line-65)

Источник: [lmx_cephes.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L145) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8c7bbe4f67ddc74f"></a>
## `lmx_cephes_yv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `double` | Порядок функции Бесселя или Струве. † |
| `x` | `double` | Вещественная координата вычисления выбранной функции Бесселя или Струве. † |

**Тип результата LMX:** `double`.

```c
extern double lmx_cephes_yv ( double v , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_cephes_yv`](../math.lm2#L239):**

```lm2
math\cephes\yv(input_v input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [struve.c:280 (yv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-280)

Источник: [lmx_cephes.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L146) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)
