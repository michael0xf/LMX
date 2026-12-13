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
            length := math\transform\pffft\pffft_next_power_of_two(samples)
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

**Форма вызова [`pffastconv_apply`](../math.lm2#L40503):**

```lm2
math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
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

Источник: [pffastconv.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40488) · [pffastconv.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40488)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:174 (pffft: pffastconv_apply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40488)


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

**Форма вызова [`pffastconv_destroy_setup`](../math.lm2#L40928):**

```lm2
math\transform\pffft\pffastconv_destroy_setup(input_arg1)
```

**Реализация C:** [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

Источник: [pffastconv.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:40923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40923) · [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:147 (pffft: pffastconv_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:40923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40923)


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

**Форма вызова [`pffastconv_free`](../math.lm2#L40908):**

```lm2
math\transform\pffft\pffastconv_free(input_arg1)
```

**Реализация C:** [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

Источник: [pffastconv.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904) · [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:177 (pffft: pffastconv_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904)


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

**Форма вызова [`pffastconv_malloc`](../math.lm2#L40957):**

```lm2
math\transform\pffft\pffastconv_malloc(input_nb_bytes)
```

**Реализация C:** [pffastconv.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-27)

Источник: [pffastconv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-18) · [pffastconv.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:176 (pffft: pffastconv_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)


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

**Форма вызова [`pffastconv_new_setup`](../math.lm2#L40411):**

```lm2
math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

'flags' — это bitmask над перечислением 'pffastconv_flags_t'.

structure PFFASTCONV_Setup не может использоваться несколькими фильтрами или параллельными thread.

</details>

**Реализация C:** [pffastconv.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-57)

Источник: [pffastconv.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40395) · [pffastconv.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40395)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:145 (pffft: pffastconv_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40395)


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

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffastconv.h:180 (pffft: pffastconv_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=ru#line-180) · [Описание LMX: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-49)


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

**Форма вызова [`pffft_aligned_free`](../math.lm2#L40913):**

```lm2
math\transform\pffft\pffft_aligned_free(input_arg1)
```

**Реализация C:** [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

Источник: [pffft.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904) · [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:320 (pffft: pffft_aligned_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904)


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

**Форма вызова [`pffft_aligned_malloc`](../math.lm2#L40964):**

```lm2
math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
```

**Реализация C:** [pffft_common.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-47)

Источник: [pffft.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951) · [pffft.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:319 (pffft: pffft_aligned_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)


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

**Форма вызова [`pffft_destroy_setup`](../math.lm2#L40946):**

```lm2
math\transform\pffft\pffft_destroy_setup(input_arg1)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [Адаптер LMX: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40942)

Источник: [pffft.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40942)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:135 (pffft: pffft_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40942)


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

**Форма вызова [`pffft_is_power_of_two`](../math.lm2#L40372):**

```lm2
math\transform\pffft\pffft_is_power_of_two(input_N)
```

<a id="worked-capi_188a6ab40bb54de2"></a>
**Пример на LMX · `pffft_is_power_of_two`**

Проверим, является ли длина блока 768 степенью двойки.

```lm2
BlockLength:
    return: int
    run:
        int: samples := 768
        return: math\transform\pffft\pffft_is_power_of_two(samples)
```

Результат равен 0. Число 768 лежит между 512 и 1024.

**Реализация C:** [pffft_common.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-50)

Источник: [pffft.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366) · [pffft.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:300 (pffft: pffft_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)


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

**Форма вызова [`pffft_is_valid_size`](../math.lm2#L40425):**

```lm2
math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
```

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)

Источник: [pffft.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416) · [pffft.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:306 (pffft: pffft_is_valid_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-306) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)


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

**Форма вызова [`pffft_min_fft_size`](../math.lm2#L40893):**

```lm2
math\transform\pffft\pffft_min_fft_size(input_transform)
```

<a id="worked-capi_9e60a93b1dd3493c"></a>
**Пример на LMX · `pffft_min_fft_size`**

Сравним результат `pffft_min_fft_size` с порогом 16, включая саму границу.

```lm2
int:
    measured := math\transform\pffft\pffft_min_fft_size(transform)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)

Источник: [pffft.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-291) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887) · [pffft.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:292 (pffft: pffft_min_fft_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)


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

**Форма вызова [`pffft_nearest_transform_size`](../math.lm2#L40474):**

```lm2
math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
```

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)

Источник: [pffft.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463) · [pffft.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:312 (pffft: pffft_nearest_transform_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)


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

**Форма вызова [`pffft_new_setup`](../math.lm2#L40458):**

```lm2
math\transform\pffft\pffft_new_setup(input_N input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [Адаптер LMX: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40449)

Источник: [pffft.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40449) · [pffft.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40449)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:134 (pffft: pffft_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40449)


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

**Форма вызова [`pffft_next_power_of_two`](../math.lm2#L40378):**

```lm2
math\transform\pffft\pffft_next_power_of_two(input_N)
```

**Реализация C:** [pffft_common.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-49)

Источник: [pffft.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366) · [pffft.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:297 (pffft: pffft_next_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)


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

**Форма вызова [`pffft_simd_arch`](../math.lm2#L40849):**

```lm2
math\transform\pffft\pffft_simd_arch()
```

**Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40843)

Источник: [pffft.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40843) · [pffft.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40843)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:286 (pffft: pffft_simd_arch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40843)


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

**Форма вызова [`pffft_simd_size`](../math.lm2#L40858):**

```lm2
math\transform\pffft\pffft_simd_size()
```

**Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40852)

Источник: [pffft.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40852) · [pffft.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40852)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:283 (pffft: pffft_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40852)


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

**Форма вызова [`pffft_transform`](../math.lm2#L40826):**

```lm2
math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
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

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)

Источник: [pffft.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809) · [pffft.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:169 (pffft: pffft_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)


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

**Форма вызова [`pffft_transform_ordered`](../math.lm2#L40839):**

```lm2
math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)

Источник: [pffft.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809) · [pffft.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:178 (pffft: pffft_transform_ordered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40809)

<a id="scenario-more_science_real_fft_roundtrip"></a>
**Постоянный сигнал и обратное БПФ**

Преобразуем 32 вещественных отсчёта, каждый равен 1. В упорядоченном спектре PFFFT первый элемент хранит постоянную составляющую, второй — частоту Найквиста.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_pffft.lm2"

RealFftRoundtrip:
    return: int
    run:
        @math\transform\pffft\PFFFT_Setup: plan := math\transform\pffft_new_setup(32 PffftNative\realTransform())
        @float:
            input := math\transform\pffft_aligned_malloc(32 * sizeof(float))
            spectrum := math\transform\pffft_aligned_malloc(32 * sizeof(float))
            output := math\transform\pffft_aligned_malloc(32 * sizeof(float))
        Standard\assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
        int: i := 0
        while: i < 32
            input[i] := 1
            i := i + 1
        math\transform\pffft_transform_ordered(plan input spectrum 0 PffftNative\forward())
        Standard\assert(math\fabsf(spectrum[0] - 32) < 1e-5)
        i := 1
        while: i < 32
            Standard\assert(math\fabsf(spectrum[i]) < 1e-5)
            i := i + 1
        math\transform\pffft_transform_ordered(plan spectrum output 0 PffftNative\backward())
        i := 0
        while: i < 32
            Standard\assert(math\fabsf(output[i] / 32 - 1) < 1e-5)
            i := i + 1
        math\transform\pffft_aligned_free(output)
        math\transform\pffft_aligned_free(spectrum)
        math\transform\pffft_aligned_free(input)
        math\transform\pffft_destroy_setup(plan)
        Standard\puts("DC = 32; inverse / 32 restores 32 unit samples")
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

**Форма вызова [`pffft_zconvert_zp`](../math.lm2#L40785):**

```lm2
math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При масштабировании == 1 конвейер Transform(x, FORWARD) ->
pffft_zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку x с фильтром с единичным коэффициентом усиления.
'scaling' задает дополнительный коэффициент усиления.

Предостережение относительно макета: неупорядоченный макет REAL упаковывает два вещественных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffft_zconvert_zp() сохраняет эту полосу (масштабированную), поэтому выходные данные не представляют собой простой спектр: умножайте его только на pffft_zconvolve_zp(), но никогда на pffft_zconvolve_scale() или pffft_zconvolve(), которые будут перекрестно умножать полосы DC и Найквиста.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [Адаптер LMX: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40768)

Источник: [pffft.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40768) · [pffft.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40768)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:261 (pffft: pffft_zconvert_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40768)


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

**Форма вызова [`pffft_zconvolve`](../math.lm2#L40690):**

```lm2
math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [Адаптер LMX: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40676)

Источник: [pffft.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40676) · [pffft.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40676)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:234 (pffft: pffft_zconvolve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40676)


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

**Форма вызова [`pffft_zconvolve_accumulate`](../math.lm2#L40731):**

```lm2
math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)

Источник: [pffft.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715) · [pffft.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:206 (pffft: pffft_zconvolve_accumulate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)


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

**Форма вызова [`pffft_zconvolve_no_accu`](../math.lm2#L40763):**

```lm2
math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устаревший синоним для pffft_zconvolve_scale() — сохранен для совместимости с ABI.

</details>

**Реализация C:** [pffft.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-140)

Источник: [pffft.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-139) · [pffft.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40749) · [pffft.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40749)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:280 (pffft: pffft_zconvolve_no_accu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40749)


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

**Форма вызова [`pffft_zconvolve_scale`](../math.lm2#L40745):**

```lm2
math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)

Источник: [pffft.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715) · [pffft.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:220 (pffft: pffft_zconvolve_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40715)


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

**Форма вызова [`pffft_zconvolve_zp`](../math.lm2#L40710):**

```lm2
math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [Адаптер LMX: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40694)

Источник: [pffft.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40694) · [pffft.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40694)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:275 (pffft: pffft_zconvolve_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-275) · [Адаптер LMX: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40694)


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

**Форма вызова [`pffft_zreorder`](../math.lm2#L40804):**

```lm2
math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [Адаптер LMX: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40790)

Источник: [pffft.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40790) · [pffft.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40790)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft.h:192 (pffft: pffft_zreorder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40790)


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

**Форма вызова [`pffftd_aligned_free`](../math.lm2#L40918):**

```lm2
math\transform\pffft\pffftd_aligned_free(input_arg1)
```

**Реализация C:** [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

Источник: [pffft_double.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904) · [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:314 (pffft: pffftd_aligned_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-314) · [Адаптер LMX: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40904)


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

**Форма вызова [`pffftd_aligned_malloc`](../math.lm2#L40971):**

```lm2
math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
```

**Реализация C:** [pffft_common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-52)

Источник: [pffft_double.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951) · [pffft_double.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:312 (pffft: pffftd_aligned_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40951)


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

**Форма вызова [`pffftd_destroy_setup`](../math.lm2#L40937):**

```lm2
math\transform\pffft\pffftd_destroy_setup(input_arg1)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200) · [Адаптер LMX: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40933)

Источник: [pffft_double.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40933)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:140 (pffft: pffftd_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40933)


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

**Форма вызова [`pffftd_is_power_of_two`](../math.lm2#L40384):**

```lm2
math\transform\pffft\pffftd_is_power_of_two(input_N)
```

**Реализация C:** [pffft_common.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-55)

Источник: [pffft_double.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366) · [pffft_double.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:304 (pffft: pffftd_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)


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

**Форма вызова [`pffftd_is_valid_size`](../math.lm2#L40432):**

```lm2
math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
```

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)

Источник: [pffft_double.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416) · [pffft_double.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:286 (pffft: pffftd_is_valid_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40416)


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

**Форма вызова [`pffftd_min_fft_size`](../math.lm2#L40899):**

```lm2
math\transform\pffft\pffftd_min_fft_size(input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)

Источник: [pffft_double.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887) · [pffft_double.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:281 (pffft: pffftd_min_fft_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40887)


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

**Форма вызова [`pffftd_nearest_transform_size`](../math.lm2#L40483):**

```lm2
math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
```

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)

Источник: [pffft_double.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463) · [pffft_double.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:292 (pffft: pffftd_nearest_transform_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40463)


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

**Форма вызова [`pffftd_new_setup`](../math.lm2#L40445):**

```lm2
math\transform\pffft\pffftd_new_setup(input_N input_transform)
```

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147) · [Адаптер LMX: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40436)

Источник: [pffft_double.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40436) · [pffft_double.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40436)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:139 (pffft: pffftd_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40436)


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

**Форма вызова [`pffftd_next_power_of_two`](../math.lm2#L40390):**

```lm2
math\transform\pffft\pffftd_next_power_of_two(input_N)
```

<a id="worked-capi_7485ae620a95019d"></a>
**Пример на LMX · `pffftd_next_power_of_two`**

Найдём ближайшую сверху степень двойки для блока из 1000 отсчётов.

```lm2
TransformLength:
    return: int
    run:
        int: samples := 1000
        return: math\transform\pffft\pffftd_next_power_of_two(samples)
```

Получаем 1024. Для дополнения блока нужно 24 нуля.

**Реализация C:** [pffft_common.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-54)

Источник: [pffft_double.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366) · [pffft_double.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:300 (pffft: pffftd_next_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40366)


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

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:278 (pffft: pffftd_simd_arch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-278) · [Описание LMX: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-79)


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

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:275 (pffft: pffftd_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-275) · [Описание LMX: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=ru#line-80)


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

**Форма вызова [`pffftd_transform`](../math.lm2#L40658):**

```lm2
math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Обычно вам потребуется масштабировать обратное преобразование на 1/N.

pointer 'work' должен указывать на область из N (2*N для комплексного fft) двойных значений, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFT, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
В этом случае используйте heap с pffft_aligned_malloc().

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)

Источник: [pffft_double.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641) · [pffft_double.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:161 (pffft: pffftd_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)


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

**Форма вызова [`pffftd_transform_ordered`](../math.lm2#L40671):**

```lm2
math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ввод и вывод могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)

Источник: [pffft_double.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641) · [pffft_double.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:170 (pffft: pffftd_transform_ordered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40641)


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

**Форма вызова [`pffftd_zconvert_zp`](../math.lm2#L40617):**

```lm2
math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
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

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774) · [Адаптер LMX: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40600)

Источник: [pffft_double.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-228) · [Адаптер LMX: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40600) · [pffft_double.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40600)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:253 (pffft: pffftd_zconvert_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40600)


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

**Форма вызова [`pffftd_zconvolve`](../math.lm2#L40522):**

```lm2
math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723) · [Адаптер LMX: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

Источник: [pffft_double.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508) · [pffft_double.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:226 (pffft: pffftd_zconvolve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40508)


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

**Форма вызова [`pffftd_zconvolve_accumulate`](../math.lm2#L40563):**

```lm2
math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)

Источник: [pffft_double.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547) · [pffft_double.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:198 (pffft: pffftd_zconvolve_accumulate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)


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

**Форма вызова [`pffftd_zconvolve_no_accu`](../math.lm2#L40595):**

```lm2
math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устаревший синоним для pffftd_zconvolve_scale() — сохранен для совместимости с ABI.

</details>

**Реализация C:** [pffft_double.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-151)

Источник: [pffft_double.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-150) · [pffft_double.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40581) · [pffft_double.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40581)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:272 (pffft: pffftd_zconvolve_no_accu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40581)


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

**Форма вызова [`pffftd_zconvolve_scale`](../math.lm2#L40577):**

```lm2
math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)

Источник: [pffft_double.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-200) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547) · [pffft_double.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:212 (pffft: pffftd_zconvolve_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40547)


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

**Форма вызова [`pffftd_zconvolve_zp`](../math.lm2#L40542):**

```lm2
math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812) · [Адаптер LMX: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40526)

Источник: [pffft_double.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40526) · [pffft_double.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40526)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:267 (pffft: pffftd_zconvolve_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40526)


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

**Форма вызова [`pffftd_zreorder`](../math.lm2#L40636):**

```lm2
math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Подробности из документации библиотеки</summary>

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

</details>

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243) · [Адаптер LMX: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40622)

Источник: [pffft_double.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40622) · [pffft_double.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40622)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Исходник C: pffft_double.h:184 (pffft: pffftd_zreorder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-40622)
