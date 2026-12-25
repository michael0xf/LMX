# numeric_extra:pffft — справка по методам

Закреплённая версия исходников: `snapshot bffd965c3b07`. Лицензия: Лицензия NCAR/UCAR в стиле BSD (3 условия).

<a id="example"></a>
## Пример на LMX · `pffft_next_power_of_two`

Нужно дополнить 17 отсчётов нулями до ближайшей сверху степени двойки.

```lm2
PaddingToPowerOfTwo:
    return: int
    run:
        int:
            samples := 17
            length := math.transform\pffft\pffft_next_power_of_two(samples)
        return: length - samples
```

Ближайшая длина равна 32. Значит, нужно добавить 15 нулей.

[`pffft_next_power_of_two`](#method-capi_59749e9a3e6b7a49)

## Практические примеры

- [Постоянный сигнал и обратное БПФ](#scenario-more_science_real_fft_roundtrip)

## Примеры вызовов

[`pffft_is_power_of_two`](#worked-capi_188a6ab40bb54de2) · [`pffft_min_fft_size`](#worked-capi_9e60a93b1dd3493c) · [`pffftd_next_power_of_two`](#worked-capi_7485ae620a95019d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_8e7e537cd920f1cf"></a>
## `pffastconv_apply`

Выполните быструю свертку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@PFFASTCONV_Setup` | Настройка свёртки с преобразованным фильтром, планом FFT и внутренними рабочими буферами. † |
| `input` | `const: @float` | Входные отсчёты для фильтрации; необработанный остаток сохраняется для следующего вызова. † |
| `inputLen` | `int` | Длина или размер данных, на которые ссылается `input`. † |
| `output` | `@float` | Буфер отсчётов, полученных свёрткой. † |
| `applyFlush` | `int` | Обработать оставшийся хвост входа, даже если он не заполняет обычный рабочий блок. † |

**Тип результата LMX:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_apply ( PFFASTCONV_Setup * s , const float * input , int inputLen , float * output , int applyFlush )
```

**Нативный результат:** `int`.

**Форма вызова [`pffastconv_apply`](../math.lm2#L39480):**

```lm2
math.transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
```

<details>
<summary>Подробности из документации библиотеки</summary>

'input' и 'output' не нуждаются в выравнивании - если какой-либо из PFFASTCONV_DIRECT_INP или PFFASTCONV_DIRECT_OUT не установлен в 'flags'.

inputLen > , разрешен выход 'blockLen' (из pffastconv_new_setup()).
в этом случае для обработки ввода [] внутри вызывается несколько БПФ.

Вектор 'output' должен иметь размер >= (inputLen - filterLen + 1)

установите bool опцию 'applyFlush' для обработки полного ввода[].
с помощью этой опции также обрабатываются «хвостовые выборки» входных данных.
Это может быть неэффективно, поскольку FFT вызывается для создания меньшего количества выходных выборок, чем это возможно.
Эта опция полезна для обработки последних выборок входных данных (файла) или для уменьшения задержки.

return value — это количество произведенных выборок в выходных данных [].
такое же количество выборок обрабатывается из input[]. чтобы продолжить обработку, вызывающая сторона должна сохранить/переместить оставшиеся выборки ввода[].

</details>

**Реализация C:** [pffastconv.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-142)

Источник: [pffastconv.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-149) · [LMX adapter: math.lm2:39465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39465) · [pffastconv.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-174) · [LMX adapter: math.lm2:39465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39465)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_afff1c9f7173eae8"></a>
## `pffastconv_destroy_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PFFASTCONV_Setup` | Настройка свёртки с преобразованным фильтром, планом FFT и внутренними рабочими буферами. † |

```c
PFFASTCONV_EXPORT void pffastconv_destroy_setup ( PFFASTCONV_Setup * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffastconv_destroy_setup`](../math.lm2#L39881):**

```lm2
math.transform\pffft\pffastconv_destroy_setup(input_arg1)
```

**Реализация C:** [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

Источник: [pffastconv.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-147) · [LMX adapter: math.lm2:39876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39876) · [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_23848ec2258efce2"></a>
## `pffastconv_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Блок, полученный соответствующим выровненным распределителем. † |

```c
PFFASTCONV_EXPORT void pffastconv_free ( void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffastconv_free`](../math.lm2#L39861):**

```lm2
math.transform\pffft\pffastconv_free(input_arg1)
```

**Реализация C:** [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

Источник: [pffastconv.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-177) · [LMX adapter: math.lm2:39857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39857) · [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_096bbfdadcade5ba"></a>
## `pffastconv_malloc`

обнаружить вкус compiler

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFASTCONV_EXPORT void * pffastconv_malloc ( size_t nb_bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`pffastconv_malloc`](../math.lm2#L39910):**

```lm2
math.transform\pffft\pffastconv_malloc(input_nb_bytes)
```

**Реализация C:** [pffastconv.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-27)

Источник: [pffastconv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-18) · [pffastconv.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-176) · [LMX adapter: math.lm2:39904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39904)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_0a335932014b1ae5"></a>
## `pffastconv_new_setup`

подготовьтесь к выполнению быстрой свертки 'filterLen' с входными данными 'blockLen'. Выходные данные 'blockLen' могут быть больше, чтобы обеспечить быструю свертку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filterCoeffs` | `const: @float` | Временные коэффициенты фильтра свёртки либо корреляции при соответствующем флаге. † |
| `filterLen` | `int` | Число коэффициентов фильтра. † |
| `blockLen` | `@int` | Запрошенная длина рабочего блока на входе; принимает скорректированную длину для FFT-свёртки. † |
| `flags` | `int` | Маска PFFASTCONV_* для порядка данных, прямых буферов, симметрии фильтра и режима корреляции. † |

**Тип результата LMX:** `@PFFASTCONV_Setup`.

```c
PFFASTCONV_EXPORT PFFASTCONV_Setup * pffastconv_new_setup ( const float * filterCoeffs , int filterLen , int * blockLen , int flags )
```

**Нативный результат:** `PFFASTCONV_Setup *`.

**Форма вызова [`pffastconv_new_setup`](../math.lm2#L39388):**

```lm2
math.transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

'flags' — это bitmask над перечислением 'pffastconv_flags_t'.

structure PFFASTCONV_Setup не может использоваться несколькими фильтрами или параллельными thread.

</details>

**Реализация C:** [pffastconv.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-57)

Источник: [pffastconv.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-136) · [LMX adapter: math.lm2:39372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39372) · [pffastconv.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-145) · [LMX adapter: math.lm2:39372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39372)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_9c5dbab43042a659"></a>
## `pffastconv_simd_size`

верните 4 или 1, была ли включена поддержка инструкций SSE/Altivec при сборке pffft.c

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_simd_size ( )
```

**Нативный результат:** `int`.

**Форма вызова `pffastconv_simd_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [pffastconv.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-37)

Источник: [pffastconv.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-179) · [Описание LMX: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49) · [pffastconv.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-180) · [Описание LMX: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_625135b660c577ff"></a>
## `pffft_aligned_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Блок, полученный соответствующим выровненным распределителем. † |

```c
PFFFT_EXPORT void pffft_aligned_free ( void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_aligned_free`](../math.lm2#L39866):**

```lm2
math.transform\pffft\pffft_aligned_free(input_arg1)
```

**Реализация C:** [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

Источник: [pffft.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-320) · [LMX adapter: math.lm2:39857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39857) · [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_3c43fd9c8cec40c2"></a>
## `pffft_aligned_malloc`

buffer float должны иметь правильное alignment (граница byte 16 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFFT_EXPORT void * pffft_aligned_malloc ( size_t nb_bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`pffft_aligned_malloc`](../math.lm2#L39917):**

```lm2
math.transform\pffft\pffft_aligned_malloc(input_nb_bytes)
```

**Реализация C:** [pffft_common.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-47)

Источник: [pffft.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-314) · [LMX adapter: math.lm2:39904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39904) · [pffft.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-319) · [LMX adapter: math.lm2:39904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39904)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_bb07286e208ce8a1"></a>
## `pffft_destroy_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PFFFT_Setup` | План FFT, полученный соответствующей функцией new_setup. † |

```c
PFFFT_EXPORT void pffft_destroy_setup ( PFFFT_Setup * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_destroy_setup`](../math.lm2#L39899):**

```lm2
math.transform\pffft\pffft_destroy_setup(input_arg1)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [LMX adapter: math.lm2:39895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39895)

Источник: [pffft.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-135) · [LMX adapter: math.lm2:39895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39895)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_188a6ab40bb54de2"></a>
## `pffft_is_power_of_two`

простой помощник для определения степени 2 - возвращает bool

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_is_power_of_two ( int N )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_is_power_of_two`](../math.lm2#L39349):**

```lm2
math.transform\pffft\pffft_is_power_of_two(input_N)
```

<a id="worked-capi_188a6ab40bb54de2"></a>
**Пример на LMX · `pffft_is_power_of_two`**

Проверим, является ли длина блока 768 степенью двойки.

```lm2
BlockLength:
    return: int
    run:
        samples :int 768
        return: math.transform\pffft\pffft_is_power_of_two(samples)
```

Результат равен 0. Число 768 лежит между 512 и 1024.

**Реализация C:** [pffft_common.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-50)

Источник: [pffft.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-299) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343) · [pffft.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-300) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_a3e174b4f11c18dc"></a>
## `pffft_is_valid_size`

простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5 , возвращает bool

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_is_valid_size ( int N , pffft_transform_t cplx )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_is_valid_size`](../math.lm2#L39402):**

```lm2
math.transform\pffft\pffft_is_valid_size(input_N input_cplx)
```

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393)

Источник: [pffft.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-302) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393) · [pffft.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-306) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_9e60a93b1dd3493c"></a>
## `pffft_min_fft_size`

простой помощник для получения минимально возможного размера FFT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_min_fft_size ( pffft_transform_t transform )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_min_fft_size`](../math.lm2#L39846):**

```lm2
math.transform\pffft\pffft_min_fft_size(input_transform)
```

<a id="worked-capi_9e60a93b1dd3493c"></a>
**Пример на LMX · `pffft_min_fft_size`**

Сравним результат `pffft_min_fft_size` с порогом 16, включая саму границу.

```lm2
int:
    measured := math.transform\pffft\pffft_min_fft_size(transform)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840)

Источник: [pffft.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-291) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840) · [pffft.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-292) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_f1cd2a169f04671b"></a>
## `pffft_nearest_transform_size`

определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |
| `higher` | `int` | bool-flag для поиска ближайшего более высокого значения; остальное ниже. |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_nearest_transform_size`](../math.lm2#L39451):**

```lm2
math.transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
```

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440)

Источник: [pffft.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-308) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440) · [pffft.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-312) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_c3302ee56493b5a8"></a>
## `pffft_new_setup`

подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFT_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `@PFFFT_Setup`.

```c
PFFFT_EXPORT PFFFT_Setup * pffft_new_setup ( int N , pffft_transform_t transform )
```

**Нативный результат:** `PFFFT_Setup *`.

**Форма вызова [`pffft_new_setup`](../math.lm2#L39435):**

```lm2
math.transform\pffft\pffft_new_setup(input_N input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [LMX adapter: math.lm2:39426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39426)

Источник: [pffft.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-129) · [LMX adapter: math.lm2:39426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39426) · [pffft.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-134) · [LMX adapter: math.lm2:39426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39426)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_59749e9a3e6b7a49"></a>
## `pffft_next_power_of_two`

простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_next_power_of_two ( int N )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_next_power_of_two`](../math.lm2#L39355):**

```lm2
math.transform\pffft\pffft_next_power_of_two(input_N)
```

**Реализация C:** [pffft_common.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-49)

Источник: [pffft.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-294) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343) · [pffft.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-297) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_ac88ada43f30995a"></a>
## `pffft_simd_arch`

идентификатор возвращаемой string используемой архитектуры (SSE/NEON/Altivec/..)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
PFFFT_EXPORT const char * pffft_simd_arch ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`pffft_simd_arch`](../math.lm2#L39826):**

```lm2
math.transform\pffft\pffft_simd_arch()
```

**Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116) · [LMX adapter: math.lm2:39820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39820)

Источник: [pffft.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-285) · [LMX adapter: math.lm2:39820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39820) · [pffft.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-286) · [LMX adapter: math.lm2:39820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39820)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_e894367463387d6e"></a>
## `pffft_simd_size`

вернуть 4 или 1, была ли включена поддержка инструкций SSE/NEON/Altivec при сборке pffft.c

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_simd_size ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_simd_size`](../math.lm2#L39835):**

```lm2
math.transform\pffft\pffft_simd_size()
```

**Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76) · [LMX adapter: math.lm2:39829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39829)

Источник: [pffft.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-282) · [LMX adapter: math.lm2:39829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39829) · [pffft.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-283) · [LMX adapter: math.lm2:39829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39829)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_33ae0ce19380a7d3"></a>
## `pffft_transform`

Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @float` | Входные данные, используемые операцией. † |
| `output` | `@float` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@float` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffft_transform ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_transform`](../math.lm2#L39803):**

```lm2
math.transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Обычно вам потребуется масштабировать обратное преобразование на 1/N.

pointer 'work' должен указывать на область из N (2*N для комплексного fft) чисел с плавающей запятой, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFTs, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
В этом случае используйте heap с pffft_aligned_malloc().

Для реального прямого преобразования (PFFFT_REAL | PFFFT_FORWARD)  с реальным входом и длиной входа (= преобразования) N выходной array представляет собой комплекс 'mostly':
index k в 1 .. N/2 -1   соответствует частоте k * Samplerate / N index k == 0 является особым случаем:
часть real() содержит результат для частоты DC 0, часть imag() содержит результат для частоты Найквиста Samplerate/2. Как частота 0, так и компоненты половинной частоты, которые являются действительными, собраны в первой записи как F(0)+i*F(N/2).

При размере выходных комплексных значений N/2 (=N действительных/изображенных значений) очевидно, что результат для отрицательных частот не выводится, что является причиной симметрии.

input и output могут ссылаться на одну область memory (alias).

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786)

Источник: [pffft.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-136) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786) · [pffft.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-169) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_b49ad375cea68ddd"></a>
## `pffft_transform_ordered`

Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @float` | Входные данные, используемые операцией. † |
| `output` | `@float` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@float` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffft_transform_ordered ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_transform_ordered`](../math.lm2#L39816):**

```lm2
math.transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786)

Источник: [pffft.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-171) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786) · [pffft.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-178) · [LMX adapter: math.lm2:39786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39786)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="scenario-more_science_real_fft_roundtrip"></a>
**Постоянный сигнал и обратное БПФ**

Преобразуем 32 вещественных отсчёта, каждый равен 1. В упорядоченном спектре PFFFT первый элемент хранит постоянную составляющую, второй — частоту Найквиста.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_pffft.lm2"

RealFftRoundtrip:
    return: int
    run:
        plan :@math.transform\pffft\PFFFT_Setup math.transform\pffft_new_setup(32 numeric_extra_pffft.realTransform())
        @float:
            input := math.transform\pffft_aligned_malloc(32 * sizeof(float))
            spectrum := math.transform\pffft_aligned_malloc(32 * sizeof(float))
            output := math.transform\pffft_aligned_malloc(32 * sizeof(float))
        standard.assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
        i :int 0
        while: i < 32
            input[i] := 1
            i := i + 1
        math.transform\pffft_transform_ordered(plan input spectrum 0 numeric_extra_pffft.forward())
        standard.assert(math.fabsf(spectrum[0] - 32) < 1e-5)
        i := 1
        while: i < 32
            standard.assert(math.fabsf(spectrum[i]) < 1e-5)
            i := i + 1
        math.transform\pffft_transform_ordered(plan spectrum output 0 numeric_extra_pffft.backward())
        i := 0
        while: i < 32
            standard.assert(math.fabsf(output[i] / 32 - 1) < 1e-5)
            i := i + 1
        math.transform\pffft_aligned_free(output)
        math.transform\pffft_aligned_free(spectrum)
        math.transform\pffft_aligned_free(input)
        math.transform\pffft_destroy_setup(plan)
        standard.puts("DC = 32; inverse / 32 restores 32 unit samples")
        return: 0
```

Постоянная составляющая равна 32, остальные коэффициенты — нулю. Обратное преобразование делим на 32 и получаем исходные единицы с допуском 10⁻⁵.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7a606ef8e29c59c0"></a>
## `pffft_zconvert_zp`

Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffft_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `in` | `const: @float` | Спектр фильтра вещественного преобразования во внутреннем порядке для перевода в специальное представление с нулевой фазой. † |
| `out` | `@float` | Место для результата операции. † |
| `scaling` | `float` | Дополнительное усиление фильтра сверх встроенной нормировки обратного преобразования. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_zconvert_zp ( const PFFFT_Setup * setup , const float * in , float * out , float scaling )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_zconvert_zp`](../math.lm2#L39762):**

```lm2
math.transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При масштабировании == 1 конвейер Transform(x, FORWARD) ->
pffft_zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку x с фильтром с единичным коэффициентом усиления.
'scaling' задает дополнительный коэффициент усиления.

Предостережение относительно макета: неупорядоченный макет REAL упаковывает два вещественных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffft_zconvert_zp() сохраняет эту полосу (масштабированную), поэтому выходные данные не представляют собой простой спектр: умножайте его только на pffft_zconvolve_zp(), но никогда на pffft_zconvolve_scale() или pffft_zconvolve(), которые будут перекрестно умножать полосы DC и Найквиста.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [LMX adapter: math.lm2:39745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39745)

Источник: [pffft.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-236) · [LMX adapter: math.lm2:39745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39745) · [pffft.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-261) · [LMX adapter: math.lm2:39745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39745)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_db5b7a515f1cb600"></a>
## `pffft_zconvolve`

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |

```c
PFFFT_EXPORT void pffft_zconvolve ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve`](../math.lm2#L39667):**

```lm2
math.transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [LMX adapter: math.lm2:39653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39653)

Источник: [pffft.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-222) · [LMX adapter: math.lm2:39653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39653) · [pffft.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-234) · [LMX adapter: math.lm2:39653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39653)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_b4aee48f806e89dc"></a>
## `pffft_zconvolve_accumulate`

Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Спектр, обновляемый добавлением dft_a*dft_b*scaling. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffft_zconvolve_accumulate ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve_accumulate`](../math.lm2#L39708):**

```lm2
math.transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692)

Источник: [pffft.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-194) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692) · [pffft.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-206) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_0e75a16e23f8f315"></a>
## `pffft_zconvolve_no_accu`

устаревший синоним для pffft_zconvolve_scale()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

**Тип результата LMX:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffft_zconvolve_no_accu ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Нативный результат:** `void PFFFT_DEPRECATED`.

**Форма вызова [`pffft_zconvolve_no_accu`](../math.lm2#L39740):**

```lm2
math.transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устаревший синоним для pffft_zconvolve_scale() — сохранен для совместимости с ABI.

</details>

**Реализация C:** [pffft.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-140)

Источник: [pffft.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-139) · [pffft.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-277) · [LMX adapter: math.lm2:39726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39726) · [pffft.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-280) · [LMX adapter: math.lm2:39726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39726)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_9a3fe418ccbf59b2"></a>
## `pffft_zconvolve_scale`

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @float` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffft_zconvolve_scale ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve_scale`](../math.lm2#L39722):**

```lm2
math.transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692)

Источник: [pffft.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-208) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692) · [pffft.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-220) · [LMX adapter: math.lm2:39692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39692)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_dad96c7b27d27536"></a>
## `pffft_zconvolve_zp`

Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. . Без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер Transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_x` | `const: @float` | Спектр прямого PFFFT_REAL входного сигнала во внутреннем порядке. † |
| `dft_hzp` | `const: @float` | Специальный спектр фильтра с нулевой фазой из zconvert_zp с его обработкой DC/Nyquist. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_zconvolve_zp ( const PFFFT_Setup * setup , const float * dft_x , const float * dft_hzp , float * dft_ab )
```

**Нативный результат:** `int`.

**Форма вызова [`pffft_zconvolve_zp`](../math.lm2#L39687):**

```lm2
math.transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [LMX adapter: math.lm2:39671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39671)

Источник: [pffft.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-263) · [LMX adapter: math.lm2:39671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39671) · [pffft.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-275) · [LMX adapter: math.lm2:39671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39671)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_83cd2482efaad04e"></a>
## `pffft_zreorder`

вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @float` | Спектральный массив для преобразования между внутренним порядком PFFFT и каноническим чередованием. † |
| `output` | `@float` | Выходной спектральный массив в порядке, выбранном direction. † |
| `direction` | `pffft_direction_t` | FORWARD преобразует внутренний порядок в канонический; BACKWARD выполняет обратную перестановку. † |

```c
PFFFT_EXPORT void pffft_zreorder ( const PFFFT_Setup * setup , const float * input , float * output , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffft_zreorder`](../math.lm2#L39781):**

```lm2
math.transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [LMX adapter: math.lm2:39767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39767)

Источник: [pffft.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-180) · [LMX adapter: math.lm2:39767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39767) · [pffft.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-192) · [LMX adapter: math.lm2:39767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39767)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_00bd0b300b25ffa7"></a>
## `pffftd_aligned_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Блок, полученный соответствующим выровненным распределителем. † |

```c
PFFFT_EXPORT void pffftd_aligned_free ( void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_aligned_free`](../math.lm2#L39871):**

```lm2
math.transform\pffft\pffftd_aligned_free(input_arg1)
```

**Реализация C:** [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

Источник: [pffft_double.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-314) · [LMX adapter: math.lm2:39857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39857) · [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_ba4a1fea26e1dd13"></a>
## `pffftd_aligned_malloc`

buffer double должны иметь правильное alignment (граница byte 32 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFFT_EXPORT void * pffftd_aligned_malloc ( size_t nb_bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`pffftd_aligned_malloc`](../math.lm2#L39924):**

```lm2
math.transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
```

**Реализация C:** [pffft_common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-52)

Источник: [pffft_double.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-307) · [LMX adapter: math.lm2:39904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39904) · [pffft_double.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-312) · [LMX adapter: math.lm2:39904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39904)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_111168c5ab8ee2d3"></a>
## `pffftd_destroy_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PFFFTD_Setup` | План FFT, полученный соответствующей функцией new_setup. † |

```c
PFFFT_EXPORT void pffftd_destroy_setup ( PFFFTD_Setup * )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_destroy_setup`](../math.lm2#L39890):**

```lm2
math.transform\pffft\pffftd_destroy_setup(input_arg1)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [LMX adapter: math.lm2:39886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39886)

Источник: [pffft_double.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-140) · [LMX adapter: math.lm2:39886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39886)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_a99734d03a6e4910"></a>
## `pffftd_is_power_of_two`

простой помощник для определения степени 2 - возвращает bool

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_is_power_of_two ( int N )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_is_power_of_two`](../math.lm2#L39361):**

```lm2
math.transform\pffft\pffftd_is_power_of_two(input_N)
```

**Реализация C:** [pffft_common.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-55)

Источник: [pffft_double.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-303) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343) · [pffft_double.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-304) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_4829caf128e34c20"></a>
## `pffftd_is_valid_size`

простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_is_valid_size ( int N , pffft_transform_t cplx )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_is_valid_size`](../math.lm2#L39409):**

```lm2
math.transform\pffft\pffftd_is_valid_size(input_N input_cplx)
```

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393)

Источник: [pffft_double.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-283) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393) · [pffft_double.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-286) · [LMX adapter: math.lm2:39393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39393)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_cf0de83186bac8aa"></a>
## `pffftd_min_fft_size`

простой помощник для получения минимально возможного размера FFT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_min_fft_size ( pffft_transform_t transform )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_min_fft_size`](../math.lm2#L39852):**

```lm2
math.transform\pffft\pffftd_min_fft_size(input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840)

Источник: [pffft_double.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-280) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840) · [pffft_double.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-281) · [LMX adapter: math.lm2:39840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39840)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_584b5da861efd983"></a>
## `pffftd_nearest_transform_size`

определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |
| `higher` | `int` | bool-flag для поиска ближайшего более высокого значения; остальное ниже. |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_nearest_transform_size`](../math.lm2#L39460):**

```lm2
math.transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
```

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440)

Источник: [pffft_double.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-288) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440) · [pffft_double.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-292) · [LMX adapter: math.lm2:39440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39440)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_ea58aafe997c0eef"></a>
## `pffftd_new_setup`

подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFTD_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `@PFFFTD_Setup`.

```c
PFFFT_EXPORT PFFFTD_Setup * pffftd_new_setup ( int N , pffft_transform_t transform )
```

**Нативный результат:** `PFFFTD_Setup *`.

**Форма вызова [`pffftd_new_setup`](../math.lm2#L39422):**

```lm2
math.transform\pffft\pffftd_new_setup(input_N input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [LMX adapter: math.lm2:39413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39413)

Источник: [pffft_double.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-134) · [LMX adapter: math.lm2:39413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39413) · [pffft_double.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-139) · [LMX adapter: math.lm2:39413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39413)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_7485ae620a95019d"></a>
## `pffftd_next_power_of_two`

простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_next_power_of_two ( int N )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_next_power_of_two`](../math.lm2#L39367):**

```lm2
math.transform\pffft\pffftd_next_power_of_two(input_N)
```

<a id="worked-capi_7485ae620a95019d"></a>
**Пример на LMX · `pffftd_next_power_of_two`**

Найдём ближайшую сверху степень двойки для блока из 1000 отсчётов.

```lm2
TransformLength:
    return: int
    run:
        samples :int 1000
        return: math.transform\pffft\pffftd_next_power_of_two(samples)
```

Получаем 1024. Для дополнения блока нужно 24 нуля.

**Реализация C:** [pffft_common.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-54)

Источник: [pffft_double.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-297) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343) · [pffft_double.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-300) · [LMX adapter: math.lm2:39343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39343)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_781b5fb639d7cc5f"></a>
## `pffftd_simd_arch`

идентификатор возвращаемой string используемой архитектуры (AVX/..)

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `const: @char`.

```c
PFFFT_EXPORT const char * pffftd_simd_arch ( )
```

**Нативный результат:** `const char *`.

**Форма вызова `pffftd_simd_arch`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116) · [Описание LMX: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)

Источник: [pffft_double.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-277) · [Описание LMX: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79) · [pffft_double.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-278) · [Описание LMX: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_08308df63450de47"></a>
## `pffftd_simd_size`

вернуть 4 или 1, была ли включена поддержка инструкций AVX при сборке pffft-double.c

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_simd_size ( )
```

**Нативный результат:** `int`.

**Форма вызова `pffftd_simd_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76) · [Описание LMX: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)

Источник: [pffft_double.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-274) · [Описание LMX: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80) · [pffft_double.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-275) · [Описание LMX: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_5362253430a56a22"></a>
## `pffftd_transform`

Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @double` | Входные данные, используемые операцией. † |
| `output` | `@double` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@double` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffftd_transform ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_transform`](../math.lm2#L39635):**

```lm2
math.transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Обычно вам потребуется масштабировать обратное преобразование на 1/N.

pointer 'work' должен указывать на область из N (2*N для комплексного fft) двойных значений, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFT, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
В этом случае используйте heap с pffft_aligned_malloc().

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618)

Источник: [pffft_double.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-141) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618) · [pffft_double.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-161) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_a8d6ae5f8030bab3"></a>
## `pffftd_transform_ordered`

Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @double` | Входные данные, используемые операцией. † |
| `output` | `@double` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@double` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffftd_transform_ordered ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_transform_ordered`](../math.lm2#L39648):**

```lm2
math.transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618)

Источник: [pffft_double.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-163) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618) · [pffft_double.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-170) · [LMX adapter: math.lm2:39618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39618)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_cfd896b40ad5fd76"></a>
## `pffftd_zconvert_zp`

Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffftd_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `in` | `const: @double` | Спектр фильтра вещественного преобразования во внутреннем порядке для перевода в специальное представление с нулевой фазой. † |
| `out` | `@double` | Место для результата операции. † |
| `scaling` | `double` | Дополнительное усиление фильтра сверх встроенной нормировки обратного преобразования. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvert_zp ( const PFFFTD_Setup * setup , const double * in , double * out , double scaling )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_zconvert_zp`](../math.lm2#L39594):**

```lm2
math.transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При масштабировании == 1 конвейер pffftd_transform(x, FORWARD) ->
pffftd_zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку x с фильтром с единичным коэффициентом усиления.
'scaling' задает дополнительный коэффициент усиления.

Предостережение относительно макета: неупорядоченный макет REAL упаковывает два действительных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffftd_zconvert_zp() сохраняет эту полосу (масштабируется), поэтому выходные данные
не является простым спектром: умножайте его только с помощью pffftd_zconvolve_zp(), но никогда с pffftd_zconvolve_scale() или pffftd_zconvolve(), что приведет к перекрестному умножению полос DC и Найквиста.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [LMX adapter: math.lm2:39577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39577)

Источник: [pffft_double.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-228) · [LMX adapter: math.lm2:39577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39577) · [pffft_double.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-253) · [LMX adapter: math.lm2:39577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39577)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_5da5784b4b91239c"></a>
## `pffftd_zconvolve`

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |

```c
PFFFT_EXPORT void pffftd_zconvolve ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve`](../math.lm2#L39499):**

```lm2
math.transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [LMX adapter: math.lm2:39485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39485)

Источник: [pffft_double.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-214) · [LMX adapter: math.lm2:39485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39485) · [pffft_double.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-226) · [LMX adapter: math.lm2:39485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39485)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_d6952572548f3dd4"></a>
## `pffftd_zconvolve_accumulate`

Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Спектр, обновляемый добавлением dft_a*dft_b*scaling. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_accumulate ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve_accumulate`](../math.lm2#L39540):**

```lm2
math.transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524)

Источник: [pffft_double.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-186) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524) · [pffft_double.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-198) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_cf0edb3ec8e6e267"></a>
## `pffftd_zconvolve_no_accu`

устаревший синоним для pffftd_zconvolve_scale()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

**Тип результата LMX:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffftd_zconvolve_no_accu ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Нативный результат:** `void PFFFT_DEPRECATED`.

**Форма вызова [`pffftd_zconvolve_no_accu`](../math.lm2#L39572):**

```lm2
math.transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устаревший синоним для pffftd_zconvolve_scale() — сохранен для совместимости с ABI.

</details>

**Реализация C:** [pffft_double.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-151)

Источник: [pffft_double.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-150) · [pffft_double.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-269) · [LMX adapter: math.lm2:39558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39558) · [pffft_double.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-272) · [LMX adapter: math.lm2:39558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39558)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_abc7542406b96db3"></a>
## `pffftd_zconvolve_scale`

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const: @double` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_scale ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve_scale`](../math.lm2#L39554):**

```lm2
math.transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524)

Источник: [pffft_double.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-200) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524) · [pffft_double.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-212) · [LMX adapter: math.lm2:39524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39524)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_a1632329012c18dc"></a>
## `pffftd_zconvolve_zp`

Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. , без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_x` | `const: @double` | Спектр прямого PFFFT_REAL входного сигнала во внутреннем порядке. † |
| `dft_hzp` | `const: @double` | Специальный спектр фильтра с нулевой фазой из zconvert_zp с его обработкой DC/Nyquist. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvolve_zp ( const PFFFTD_Setup * setup , const double * dft_x , const double * dft_hzp , double * dft_ab )
```

**Нативный результат:** `int`.

**Форма вызова [`pffftd_zconvolve_zp`](../math.lm2#L39519):**

```lm2
math.transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [LMX adapter: math.lm2:39503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39503)

Источник: [pffft_double.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-255) · [LMX adapter: math.lm2:39503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39503) · [pffft_double.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-267) · [LMX adapter: math.lm2:39503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39503)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)


<a id="method-capi_6d8f51fef65e0cd6"></a>
## `pffftd_zreorder`

вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const: @double` | Спектральный массив для преобразования между внутренним порядком PFFFT и каноническим чередованием. † |
| `output` | `@double` | Выходной спектральный массив в порядке, выбранном direction. † |
| `direction` | `pffft_direction_t` | FORWARD преобразует внутренний порядок в канонический; BACKWARD выполняет обратную перестановку. † |

```c
PFFFT_EXPORT void pffftd_zreorder ( const PFFFTD_Setup * setup , const double * input , double * output , pffft_direction_t direction )
```

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zreorder`](../math.lm2#L39613):**

```lm2
math.transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [LMX adapter: math.lm2:39599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39599)

Источник: [pffft_double.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-172) · [LMX adapter: math.lm2:39599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39599) · [pffft_double.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-184) · [LMX adapter: math.lm2:39599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39599)

[По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../../../../html/read.html?doc=html/reading/fourier.ru.md&lang=ru)
