# numeric_extra:pffft — справка по методам

Закреплённая версия исходников: `snapshot bffd965c3b07`. Лицензия: Лицензия NCAR/UCAR в стиле BSD (3 условия).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_8e7e537cd920f1cf"></a>
## `pffastconv_apply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@PFFASTCONV_Setup` | Настройка свёртки с преобразованным фильтром, планом FFT и внутренними рабочими буферами. † |
| `input` | `const_float_ptr` | Входные отсчёты для фильтрации; необработанный остаток сохраняется для следующего вызова. † |
| `inputLen` | `int` | Длина или размер данных, на которые ссылается `input`. † |
| `output` | `@float` | Буфер отсчётов, полученных свёрткой. † |
| `applyFlush` | `int` | Обработать оставшийся хвост входа, даже если он не заполняет обычный рабочий блок. † |

**Тип результата LMX:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_apply ( PFFASTCONV_Setup * s , const float * input , int inputLen , float * output , int applyFlush )
```

Выполните быструю свертку.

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

**Нативный результат:** `int`.

**Форма вызова [`pffastconv_apply`](../math.lm2#L40765):**

```lm2
math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffastconv.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-142)

Источник: [pffastconv.h:149](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L149) · [pffastconv.h:174](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_apply](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)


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

**Форма вызова [`pffastconv_destroy_setup`](../math.lm2#L41167):**

```lm2
math\transform\pffft\pffastconv_destroy_setup(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-128)

Источник: [pffastconv.h:147](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147) · [pffastconv.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L128)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147)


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

**Форма вызова [`pffastconv_free`](../math.lm2#L41148):**

```lm2
math\transform\pffft\pffastconv_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-32)

Источник: [pffastconv.h:177](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177) · [pffastconv.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L32)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177)


<a id="method-capi_096bbfdadcade5ba"></a>
## `pffastconv_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFASTCONV_EXPORT void * pffastconv_malloc ( size_t nb_bytes )
```

обнаружить вкус compiler

**Нативный результат:** `void *`.

**Форма вызова [`pffastconv_malloc`](../math.lm2#L41196):**

```lm2
math\transform\pffft\pffastconv_malloc(input_nb_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffastconv.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-27)

Источник: [pffastconv.c:18](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffastconv.c#L18) · [pffastconv.h:176](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)


<a id="method-capi_0a335932014b1ae5"></a>
## `pffastconv_new_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filterCoeffs` | `const_float_ptr` | Временные коэффициенты фильтра свёртки либо корреляции при соответствующем флаге. † |
| `filterLen` | `int` | Число коэффициентов фильтра. † |
| `blockLen` | `@int` | Запрошенная длина рабочего блока на входе; принимает скорректированную длину для FFT-свёртки. † |
| `flags` | `int` | Маска PFFASTCONV_* для порядка данных, прямых буферов, симметрии фильтра и режима корреляции. † |

**Тип результата LMX:** `@PFFASTCONV_Setup`.

```c
PFFASTCONV_EXPORT PFFASTCONV_Setup * pffastconv_new_setup ( const float * filterCoeffs , int filterLen , int * blockLen , int flags )
```

подготовьтесь к выполнению быстрой свертки 'filterLen' с входными данными 'blockLen'. Выходные данные 'blockLen' могут быть больше, чтобы обеспечить быструю свертку.

'flags' — это bitmask над перечислением 'pffastconv_flags_t'.

structure PFFASTCONV_Setup не может использоваться несколькими фильтрами или параллельными thread.

**Нативный результат:** `PFFASTCONV_Setup *`.

**Форма вызова [`pffastconv_new_setup`](../math.lm2#L40674):**

```lm2
math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffastconv.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-57)

Источник: [pffastconv.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L136) · [pffastconv.h:145](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)


<a id="method-capi_9c5dbab43042a659"></a>
## `pffastconv_simd_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_simd_size ( )
```

верните 4 или 1, была ли включена поддержка инструкций SSE/Altivec при сборке pffft.c

**Нативный результат:** `int`.

**Форма вызова `pffastconv_simd_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [pffastconv.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=ru#line-37)

Источник: [pffastconv.h:179](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L179) · [pffastconv.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffastconv_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)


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

**Форма вызова [`pffft_aligned_free`](../math.lm2#L41153):**

```lm2
math\transform\pffft\pffft_aligned_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-48)

Источник: [pffft.h:320](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320) · [pffft_common.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L48)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320)


<a id="method-capi_3c43fd9c8cec40c2"></a>
## `pffft_aligned_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFFT_EXPORT void * pffft_aligned_malloc ( size_t nb_bytes )
```

buffer float должны иметь правильное alignment (граница byte 16 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

**Нативный результат:** `void *`.

**Форма вызова [`pffft_aligned_malloc`](../math.lm2#L41203):**

```lm2
math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-47)

Источник: [pffft.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L314) · [pffft.h:319](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)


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

**Форма вызова [`pffft_destroy_setup`](../math.lm2#L41185):**

```lm2
math\transform\pffft\pffft_destroy_setup(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200)

Источник: [pffft.h:135](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)


<a id="method-capi_188a6ab40bb54de2"></a>
## `pffft_is_power_of_two`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_is_power_of_two ( int N )
```

простой помощник для определения степени 2 - возвращает bool

**Нативный результат:** `int`.

**Форма вызова [`pffft_is_power_of_two`](../math.lm2#L40638):**

```lm2
math\transform\pffft\pffft_is_power_of_two(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-50)

Источник: [pffft.h:299](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L299) · [pffft.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)


<a id="method-capi_a3e174b4f11c18dc"></a>
## `pffft_is_valid_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_is_valid_size ( int N , pffft_transform_t cplx )
```

простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5 , возвращает bool

**Нативный результат:** `int`.

**Форма вызова [`pffft_is_valid_size`](../math.lm2#L40688):**

```lm2
math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91)

Источник: [pffft.h:302](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L302) · [pffft.h:306](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)


<a id="method-capi_9e60a93b1dd3493c"></a>
## `pffft_min_fft_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_min_fft_size ( pffft_transform_t transform )
```

простой помощник для получения минимально возможного размера FFT

**Нативный результат:** `int`.

**Форма вызова [`pffft_min_fft_size`](../math.lm2#L41133):**

```lm2
math\transform\pffft\pffft_min_fft_size(input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78)

Источник: [pffft.h:291](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L291) · [pffft.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)


<a id="method-capi_f1cd2a169f04671b"></a>
## `pffft_nearest_transform_size`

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

определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

**Нативный результат:** `int`.

**Форма вызова [`pffft_nearest_transform_size`](../math.lm2#L40737):**

```lm2
math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100)

Источник: [pffft.h:308](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L308) · [pffft.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)


<a id="method-capi_c3302ee56493b5a8"></a>
## `pffft_new_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `@PFFFT_Setup`.

```c
PFFFT_EXPORT PFFFT_Setup * pffft_new_setup ( int N , pffft_transform_t transform )
```

подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFT_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

**Нативный результат:** `PFFFT_Setup *`.

**Форма вызова [`pffft_new_setup`](../math.lm2#L40721):**

```lm2
math\transform\pffft\pffft_new_setup(input_N input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147)

Источник: [pffft.h:129](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L129) · [pffft.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)


<a id="method-capi_59749e9a3e6b7a49"></a>
## `pffft_next_power_of_two`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_next_power_of_two ( int N )
```

простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

**Нативный результат:** `int`.

**Форма вызова [`pffft_next_power_of_two`](../math.lm2#L40644):**

```lm2
math\transform\pffft\pffft_next_power_of_two(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-49)

Источник: [pffft.h:294](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L294) · [pffft.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)


<a id="method-capi_ac88ada43f30995a"></a>
## `pffft_simd_arch`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
PFFFT_EXPORT const char * pffft_simd_arch ( void )
```

идентификатор возвращаемой string используемой архитектуры (SSE/NEON/Altivec/..)

**Нативный результат:** `const char *`.

**Форма вызова [`pffft_simd_arch`](../math.lm2#L41093):**

```lm2
math\transform\pffft\pffft_simd_arch()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116)

Источник: [pffft.h:285](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L285) · [pffft.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)


<a id="method-capi_e894367463387d6e"></a>
## `pffft_simd_size`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_simd_size ( void )
```

вернуть 4 или 1, была ли включена поддержка инструкций SSE/NEON/Altivec при сборке pffft.c

**Нативный результат:** `int`.

**Форма вызова [`pffft_simd_size`](../math.lm2#L41102):**

```lm2
math\transform\pffft\pffft_simd_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76)

Источник: [pffft.h:282](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L282) · [pffft.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)


<a id="method-capi_33ae0ce19380a7d3"></a>
## `pffft_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_float_ptr` | Входные данные, используемые операцией. † |
| `output` | `@float` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@float` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffft_transform ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Обычно вам потребуется масштабировать обратное преобразование на 1/N.

pointer 'work' должен указывать на область из N (2*N для комплексного fft) чисел с плавающей запятой, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFTs, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
В этом случае используйте heap с pffft_aligned_malloc().

Для реального прямого преобразования (PFFFT_REAL | PFFFT_FORWARD)  с реальным входом и длиной входа (= преобразования) N выходной array представляет собой комплекс 'mostly':
index k в 1 .. N/2 -1   соответствует частоте k * Samplerate / N index k == 0 является особым случаем:
часть real() содержит результат для частоты DC 0, часть imag() содержит результат для частоты Найквиста Samplerate/2. Как частота 0, так и компоненты половинной частоты, которые являются действительными, собраны в первой записи как F(0)+i*F(N/2).
При размере выходных комплексных значений N/2 (=N действительных/изображенных значений) очевидно, что результат для отрицательных частот не выводится, что является причиной симметрии.

input и output могут ссылаться на одну область memory (alias).

**Нативный результат:** `void`.

**Форма вызова [`pffft_transform`](../math.lm2#L41072):**

```lm2
math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026)

Источник: [pffft.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L136) · [pffft.h:169](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)


<a id="method-capi_b49ad375cea68ddd"></a>
## `pffft_transform_ordered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_float_ptr` | Входные данные, используемые операцией. † |
| `output` | `@float` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@float` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffft_transform_ordered ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

ввод и вывод могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffft_transform_ordered`](../math.lm2#L41083):**

```lm2
math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030)

Источник: [pffft.h:171](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L171) · [pffft.h:178](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)


<a id="method-capi_7a606ef8e29c59c0"></a>
## `pffft_zconvert_zp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `in` | `const_float_ptr` | Спектр фильтра вещественного преобразования во внутреннем порядке для перевода в специальное представление с нулевой фазой. † |
| `out` | `@float` | Место для результата операции. † |
| `scaling` | `float` | Дополнительное усиление фильтра сверх встроенной нормировки обратного преобразования. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_zconvert_zp ( const PFFFT_Setup * setup , const float * in , float * out , float scaling )
```

Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffft_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

При масштабировании == 1 конвейер Transform(x, FORWARD) ->
pffft_zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку x с фильтром с единичным коэффициентом усиления.
'scaling' задает дополнительный коэффициент усиления.

Предостережение относительно макета: неупорядоченный макет REAL упаковывает два вещественных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffft_zconvert_zp() сохраняет эту полосу (масштабированную), поэтому выходные данные не представляют собой простой спектр: умножайте его только на pffft_zconvolve_zp(), но никогда на pffft_zconvolve_scale() или pffft_zconvolve(), которые будут перекрестно умножать полосы DC и Найквиста.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

**Нативный результат:** `int`.

**Форма вызова [`pffft_zconvert_zp`](../math.lm2#L41034):**

```lm2
math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774)

Источник: [pffft.h:236](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L236) · [pffft.h:261](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)


<a id="method-capi_db5b7a515f1cb600"></a>
## `pffft_zconvolve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |

```c
PFFFT_EXPORT void pffft_zconvolve ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab )
```

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve`](../math.lm2#L40943):**

```lm2
math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723)

Источник: [pffft.h:222](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L222) · [pffft.h:234](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)


<a id="method-capi_b4aee48f806e89dc"></a>
## `pffft_zconvolve_accumulate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Спектр, обновляемый добавлением dft_a*dft_b*scaling. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffft_zconvolve_accumulate ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve_accumulate`](../math.lm2#L40983):**

```lm2
math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619)

Источник: [pffft.h:194](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L194) · [pffft.h:206](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)


<a id="method-capi_0e75a16e23f8f315"></a>
## `pffft_zconvolve_no_accu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

**Тип результата LMX:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffft_zconvolve_no_accu ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

устаревший синоним для pffft_zconvolve_scale()

устаревший синоним для pffft_zconvolve_scale() — сохранен для совместимости с ABI.

**Нативный результат:** `void PFFFT_DEPRECATED`.

**Форма вызова [`pffft_zconvolve_no_accu`](../math.lm2#L41014):**

```lm2
math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=ru#line-140)

Источник: [pffft.c:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft.c#L139) · [pffft.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L277) · [pffft.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)


<a id="method-capi_9a3fe418ccbf59b2"></a>
## `pffft_zconvolve_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_float_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `float` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffft_zconvolve_scale ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffft_zconvolve_scale`](../math.lm2#L40996):**

```lm2
math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671)

Источник: [pffft.h:208](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L208) · [pffft.h:220](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)


<a id="method-capi_dad96c7b27d27536"></a>
## `pffft_zconvolve_zp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_x` | `const_float_ptr` | Спектр прямого PFFFT_REAL входного сигнала во внутреннем порядке. † |
| `dft_hzp` | `const_float_ptr` | Специальный спектр фильтра с нулевой фазой из zconvert_zp с его обработкой DC/Nyquist. † |
| `dft_ab` | `@float` | Выходной спектр, заменяемый частотным произведением. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffft_zconvolve_zp ( const PFFFT_Setup * setup , const float * dft_x , const float * dft_hzp , float * dft_ab )
```

Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. . Без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер Transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) дает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

**Нативный результат:** `int`.

**Форма вызова [`pffft_zconvolve_zp`](../math.lm2#L40962):**

```lm2
math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812)

Источник: [pffft.h:263](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L263) · [pffft.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)


<a id="method-capi_83cd2482efaad04e"></a>
## `pffft_zreorder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_float_ptr` | Спектральный массив для преобразования между внутренним порядком PFFFT и каноническим чередованием. † |
| `output` | `@float` | Выходной спектральный массив в порядке, выбранном direction. † |
| `direction` | `pffft_direction_t` | FORWARD преобразует внутренний порядок в канонический; BACKWARD выполняет обратную перестановку. † |

```c
PFFFT_EXPORT void pffft_zreorder ( const PFFFT_Setup * setup , const float * input , float * output , pffft_direction_t direction )
```

вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

**Нативный результат:** `void`.

**Форма вызова [`pffft_zreorder`](../math.lm2#L41051):**

```lm2
math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243)

Источник: [pffft.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L180) · [pffft.h:192](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffft_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)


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

**Форма вызова [`pffftd_aligned_free`](../math.lm2#L41158):**

```lm2
math\transform\pffft\pffftd_aligned_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-53)

Источник: [pffft_double.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314) · [pffft_common.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L53)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314)


<a id="method-capi_ba4a1fea26e1dd13"></a>
## `pffftd_aligned_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nb_bytes` | `size_t` | Требуемый размер выровненного блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
PFFFT_EXPORT void * pffftd_aligned_malloc ( size_t nb_bytes )
```

buffer double должны иметь правильное alignment (граница byte 32 на Intel и PowerPC). Эту function можно использовать для получения таких правильно выровненных buffer.

**Нативный результат:** `void *`.

**Форма вызова [`pffftd_aligned_malloc`](../math.lm2#L41210):**

```lm2
math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-52)

Источник: [pffft_double.h:307](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L307) · [pffft_double.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)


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

**Форма вызова [`pffftd_destroy_setup`](../math.lm2#L41176):**

```lm2
math\transform\pffft\pffftd_destroy_setup(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2200)

Источник: [pffft_double.h:140](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)


<a id="method-capi_a99734d03a6e4910"></a>
## `pffftd_is_power_of_two`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_is_power_of_two ( int N )
```

простой помощник для определения степени 2 - возвращает bool

**Нативный результат:** `int`.

**Форма вызова [`pffftd_is_power_of_two`](../math.lm2#L40650):**

```lm2
math\transform\pffft\pffftd_is_power_of_two(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-55)

Источник: [pffft_double.h:303](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L303) · [pffft_double.h:304](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)


<a id="method-capi_4829caf128e34c20"></a>
## `pffftd_is_valid_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `cplx` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_is_valid_size ( int N , pffft_transform_t cplx )
```

простой помощник для определения допустимого размера N - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5

**Нативный результат:** `int`.

**Форма вызова [`pffftd_is_valid_size`](../math.lm2#L40695):**

```lm2
math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-91)

Источник: [pffft_double.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L283) · [pffft_double.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)


<a id="method-capi_cf0de83186bac8aa"></a>
## `pffftd_min_fft_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_min_fft_size ( pffft_transform_t transform )
```

простой помощник для получения минимально возможного размера FFT

**Нативный результат:** `int`.

**Форма вызова [`pffftd_min_fft_size`](../math.lm2#L41139):**

```lm2
math\transform\pffft\pffftd_min_fft_size(input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-78)

Источник: [pffft_double.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L280) · [pffft_double.h:281](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)


<a id="method-capi_584b5da861efd983"></a>
## `pffftd_nearest_transform_size`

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

определить ближайший действительный размер преобразования (путем грубой силы) - факторизуется в pffft_min_fft_size() с коэффициентами 2, 3, 5.

**Нативный результат:** `int`.

**Форма вызова [`pffftd_nearest_transform_size`](../math.lm2#L40746):**

```lm2
math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-100)

Источник: [pffft_double.h:288](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L288) · [pffft_double.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)


<a id="method-capi_ea58aafe997c0eef"></a>
## `pffftd_new_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |
| `transform` | `pffft_transform_t` | Режим преобразования PFFFT_REAL либо PFFFT_COMPLEX. † |

**Тип результата LMX:** `@PFFFTD_Setup`.

```c
PFFFT_EXPORT PFFFTD_Setup * pffftd_new_setup ( int N , pffft_transform_t transform )
```

подготовьтесь к выполнению преобразований размера N — возвращаемая structure PFFFTD_Setup доступна read-only, поэтому ее можно безопасно использовать несколькими параллельными thread.

**Нативный результат:** `PFFFTD_Setup *`.

**Форма вызова [`pffftd_new_setup`](../math.lm2#L40708):**

```lm2
math\transform\pffft\pffftd_new_setup(input_N input_transform)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2147)

Источник: [pffft_double.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L134) · [pffft_double.h:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)


<a id="method-capi_7485ae620a95019d"></a>
## `pffftd_next_power_of_two`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `int` | Длина преобразования в отсчётах либо длина, проверяемая или округляемая вспомогательной функцией. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_next_power_of_two ( int N )
```

простой помощник для определения следующей степени 2 - без неточных/округлений операций с плавающей запятой

**Нативный результат:** `int`.

**Форма вызова [`pffftd_next_power_of_two`](../math.lm2#L40656):**

```lm2
math\transform\pffft\pffftd_next_power_of_two(input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_common.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=ru#line-54)

Источник: [pffft_double.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L297) · [pffft_double.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)


<a id="method-capi_781b5fb639d7cc5f"></a>
## `pffftd_simd_arch`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
PFFFT_EXPORT const char * pffftd_simd_arch ( )
```

идентификатор возвращаемой string используемой архитектуры (AVX/..)

**Нативный результат:** `const char *`.

**Форма вызова `pffftd_simd_arch`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-116)

Источник: [pffft_double.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L277) · [pffft_double.h:278](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)


<a id="method-capi_08308df63450de47"></a>
## `pffftd_simd_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_simd_size ( )
```

вернуть 4 или 1, была ли включена поддержка инструкций AVX при сборке pffft-double.c

**Нативный результат:** `int`.

**Форма вызова `pffftd_simd_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-76)

Источник: [pffft_double.h:274](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L274) · [pffft_double.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)


<a id="method-capi_5362253430a56a22"></a>
## `pffftd_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_double_ptr` | Входные данные, используемые операцией. † |
| `output` | `@double` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@double` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffftd_transform ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

Выполните преобразование Фурье. Данные z-домена сохраняются в наиболее эффективном порядке для их обратного преобразования или использования для свертки. Если вам нужно отсортировать его содержимое способом "usual", то есть как array чередующихся комплексных чисел, либо используйте pffft_transform_ordered , либо вызовите pffft_zreorder после прямого БПФ и перед обратным БПФ.

Преобразования не масштабируются: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Обычно вам потребуется масштабировать обратное преобразование на 1/N.

pointer 'work' должен указывать на область из N (2*N для комплексного fft) двойных значений, правильно выровненных. Если 'work' — это NULL, то вместо этого будет использоваться stack (вероятно, это лучшая стратегия для небольших FFT, скажем, для N < 16384). thread обычно имеют небольшой stack, поэтому не хватает memory, что обычно приводит к сбою!
В этом случае используйте heap с pffft_aligned_malloc().

ввод и вывод могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_transform`](../math.lm2#L40913):**

```lm2
math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3026)

Источник: [pffft_double.h:141](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L141) · [pffft_double.h:161](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)


<a id="method-capi_a8d6ae5f8030bab3"></a>
## `pffftd_transform_ordered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_double_ptr` | Входные данные, используемые операцией. † |
| `output` | `@double` | Буфер спектральных коэффициентов прямого преобразования либо временных отсчётов обратного. † |
| `work` | `@double` | Необязательный выровненный рабочий массив из N вещественных элементов либо 2*N для комплексного преобразования; null использует стек. † |
| `direction` | `pffft_direction_t` | Направление преобразования Фурье PFFFT_FORWARD или PFFFT_BACKWARD. † |

```c
PFFFT_EXPORT void pffftd_transform_ordered ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

Аналогично pffft_transform, но обеспечивает правильный порядок вывода (чередующиеся комплексные числа). Это похоже на вызов pffft_transform, а затем pffft_zreorder.

ввод и вывод могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_transform_ordered`](../math.lm2#L40924):**

```lm2
math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-3030)

Источник: [pffft_double.h:163](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L163) · [pffft_double.h:170](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)


<a id="method-capi_cfd896b40ad5fd76"></a>
## `pffftd_zconvert_zp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `in` | `const_double_ptr` | Спектр фильтра вещественного преобразования во внутреннем порядке для перевода в специальное представление с нулевой фазой. † |
| `out` | `@double` | Место для результата операции. † |
| `scaling` | `double` | Дополнительное усиление фильтра сверх встроенной нормировки обратного преобразования. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvert_zp ( const PFFFTD_Setup * setup , const double * in , double * out , double scaling )
```

Преобразование неупорядоченного результата прямого преобразования PFFFT_REAL (выдаваемого pffftd_transform(.., PFFFT_FORWARD))  в форму "zero-phase": мнимые векторные полосы обнуляются, реальные полосы умножаются на 'scaling' и нормализуются на 1/N. Полезно для линейно-фазовых фильтров FIR, Импульсная характеристика сосредоточена в точке t = 0 с левыми отводами, обернутыми до конца блока преобразования: их спектр не имеет мнимых компонентов. 'in' может иметь псевдоним 'out'.

При масштабировании == 1 конвейер pffftd_transform(x, FORWARD) ->
pffftd_zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку x с фильтром с единичным коэффициентом усиления.
'scaling' задает дополнительный коэффициент усиления.

Предостережение относительно макета: неупорядоченный макет REAL упаковывает два действительных граничных коэффициента F(0) и F(N/2) в первые полосы первых двух векторов, где F(N/2) занимает мнимую полосу. pffftd_zconvert_zp() сохраняет эту полосу (масштабируется), поэтому выходные данные
не является простым спектром: умножайте его только с помощью pffftd_zconvolve_zp(), но никогда с pffftd_zconvolve_scale() или pffftd_zconvolve(), что приведет к перекрестному умножению полос DC и Найквиста.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

**Нативный результат:** `int`.

**Форма вызова [`pffftd_zconvert_zp`](../math.lm2#L40875):**

```lm2
math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2774)

Источник: [pffft_double.h:228](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L228) · [pffft_double.h:253](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)


<a id="method-capi_5da5784b4b91239c"></a>
## `pffftd_zconvolve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |

```c
PFFFT_EXPORT void pffftd_zconvolve ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab )
```

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab, без накопления и без масштабирования. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и *не* переупорядочены с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся как чередующиеся комплексные числа).

выполняемая операция: dft_ab = dft_a * dft_b

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve`](../math.lm2#L40784):**

```lm2
math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2723)

Источник: [pffft_double.h:214](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L214) · [pffft_double.h:226](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)


<a id="method-capi_d6952572548f3dd4"></a>
## `pffftd_zconvolve_accumulate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Спектр, обновляемый добавлением dft_a*dft_b*scaling. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_accumulate ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

Выполните умножение частотных составляющих dft_a и dft_b и накопите их в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

выполняемая операция: dft_ab += (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve_accumulate`](../math.lm2#L40824):**

```lm2
math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2619)

Источник: [pffft_double.h:186](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L186) · [pffft_double.h:198](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)


<a id="method-capi_cf0edb3ec8e6e267"></a>
## `pffftd_zconvolve_no_accu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

**Тип результата LMX:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffftd_zconvolve_no_accu ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

устаревший синоним для pffftd_zconvolve_scale()

устаревший синоним для pffftd_zconvolve_scale() — сохранен для совместимости с ABI.

**Нативный результат:** `void PFFFT_DEPRECATED`.

**Форма вызова [`pffftd_zconvolve_no_accu`](../math.lm2#L40855):**

```lm2
math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pffft_double.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=ru#line-151)

Источник: [pffft_double.c:150](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft_double.c#L150) · [pffft_double.h:269](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L269) · [pffft_double.h:272](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)


<a id="method-capi_abc7542406b96db3"></a>
## `pffftd_zconvolve_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_a` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_b` | `const_double_ptr` | Спектр прямого FFT во внутреннем порядке PFFFT без перестановки. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |
| `scaling` | `double` | Коэффициент усиления спектрального произведения. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_scale ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

Выполните умножение частотных составляющих dft_a и dft_b и поместите результат в dft_ab. array должны были быть получены с помощью pffft_transform(.., PFFFT_FORWARD)  и не должны* переупорядочиваться с помощью pffft_zreorder (в противном случае просто выполните операцию самостоятельно, поскольку коэффициенты dft хранятся в виде чередующихся комплексных чисел).

выполняемая операция: dft_ab = (dft_a * fdt_b)*масштабирование

pointer dft_a, dft_b  и dft_ab могут иметь псевдонимы.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zconvolve_scale`](../math.lm2#L40837):**

```lm2
math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2671)

Источник: [pffft_double.h:200](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L200) · [pffft_double.h:212](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)


<a id="method-capi_a1632329012c18dc"></a>
## `pffftd_zconvolve_zp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `dft_x` | `const_double_ptr` | Спектр прямого PFFFT_REAL входного сигнала во внутреннем порядке. † |
| `dft_hzp` | `const_double_ptr` | Специальный спектр фильтра с нулевой фазой из zconvert_zp с его обработкой DC/Nyquist. † |
| `dft_ab` | `@double` | Выходной спектр, заменяемый частотным произведением. † |

**Тип результата LMX:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvolve_zp ( const PFFFTD_Setup * setup , const double * dft_x , const double * dft_hzp , double * dft_ab )
```

Умножение в частотной области неупорядоченного прямого спектра PFFFT_REAL dft_x со спектром фильтра нулевой фазы dft_hzp, полученным с помощью pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. , без накопления. При преобразовании фильтра с использованием масштабирования == 1 конвейер pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD)  обеспечивает круговую свертку с единичным усилением. Все pointer могут иметь псевдонимы.

Возвращает 0 в случае успеха, ненулевое значение, если установка не была создана для PFFFT_REAL.

**Нативный результат:** `int`.

**Форма вызова [`pffftd_zconvolve_zp`](../math.lm2#L40803):**

```lm2
math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2812)

Источник: [pffft_double.h:255](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L255) · [pffft_double.h:267](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)


<a id="method-capi_6d8f51fef65e0cd6"></a>
## `pffftd_zreorder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | План преобразования с длиной FFT, вещественным/комплексным режимом и заранее вычисленными множителями. † |
| `input` | `const_double_ptr` | Спектральный массив для преобразования между внутренним порядком PFFFT и каноническим чередованием. † |
| `output` | `@double` | Выходной спектральный массив в порядке, выбранном direction. † |
| `direction` | `pffft_direction_t` | FORWARD преобразует внутренний порядок в канонический; BACKWARD выполняет обратную перестановку. † |

```c
PFFFT_EXPORT void pffftd_zreorder ( const PFFFTD_Setup * setup , const double * input , double * output , pffft_direction_t direction )
```

вызовите pffft_zreorder(.., PFFFT_FORWARD)  после pffft_transform(..., PFFFT_FORWARD) , если вы хотите, чтобы частотные компоненты располагались в правильном порядке "canonical" в виде чередующихся комплексных чисел.

(для реальных преобразований как компоненты 0-частоты, так и компоненты половинной частоты, которые являются реальными, собираются в первой записи как F(0)+i*F(n/2+1). . Обратите внимание, что исходный fftpack действительно поместил F(n/2+1)  в конце array).

ввод и вывод не должны иметь псевдонимов.

**Нативный результат:** `void`.

**Форма вызова [`pffftd_zreorder`](../math.lm2#L40892):**

```lm2
math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=ru#line-2243)

Источник: [pffft_double.h:172](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L172) · [pffft_double.h:184](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Быстрое преобразование Фурье](https://ru.wikipedia.org/wiki/%D0%91%D1%8B%D1%81%D1%82%D1%80%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%BE%D0%B1%D1%80%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%A4%D1%83%D1%80%D1%8C%D0%B5) · [Репозиторий: pffft: pffftd_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)
