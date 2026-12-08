# base:zlib — справка по методам

Закреплённая версия исходников: `1.4`. Лицензия: zlib; LICENSE сохранён.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_8a8201965bb8d0b4"></a>
## `adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `uLong` | Контрольная сумма до обработки этого блока байтов; для первого блока используется начальное значение алгоритма. † |
| `buf` | `@const_Bytef` | Байты для добавления в контрольную сумму; нулевой указатель запрашивает начальное значение. † |
| `len` | `uInt` | Число входных байтов для обновления контрольной суммы. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32 ( uLong adler , const Bytef * buf , uInt len )
```

Эти function не связаны со сжатием, но все равно экспортируются, поскольку могут быть полезны в приложениях, использующих библиотеку сжатия.

**Нативный результат:** `uLong`.

**Форма вызова [`adler32`](../archive.lm2#L12586):**

```lm2
archive\zlib\adler32(input_adler input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [adler32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-128)

Источник: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_dcae325360586b57"></a>
## `adler32_combine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uLong` | Контрольная сумма первой последовательности байтов при объединении. † |
| `arg2` | `uLong` | Контрольная сумма второй последовательности байтов, добавляемой после первой. † |
| `arg3` | `z_off_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_combine ( uLong , uLong , z_off_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`adler32_combine`](../archive.lm2#L12669):**

```lm2
archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [adler32.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-158)

Источник: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030) · [adler32.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L158)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_6f13e96144726dd7"></a>
## `adler32_combine64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uLong` | Контрольная сумма первой последовательности байтов при объединении. † |
| `arg2` | `uLong` | Контрольная сумма второй последовательности байтов, добавляемой после первой. † |
| `arg3` | `z_off64_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_combine64 ( uLong , uLong , z_off64_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`adler32_combine64`](../archive.lm2#L12648):**

```lm2
archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [adler32.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-162)

Источник: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993) · [adler32.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L162)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_7c929f7e26849776"></a>
## `adler32_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `uLong` | Контрольная сумма до обработки этого блока байтов; для первого блока используется начальное значение алгоритма. † |
| `buf` | `@const_Bytef` | Байты для добавления в контрольную сумму; нулевой указатель запрашивает начальное значение. † |
| `len` | `z_size_t` | Число входных байтов для обновления контрольной суммы. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_z ( uLong adler , const Bytef * buf , z_size_t len )
```

Обновите работающую контрольную сумму Adler-32 byte buf[0..len-1] и верните обновленную контрольную сумму. Значение Adler-32 находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение контрольной суммы.

Контрольная сумма Adler-32 почти так же надежна, как и CRC-32 , но ее можно вычислить гораздо быстрее.

Пример использования:

uLong adler = adler32(0L, Z_NULL, 0);

while (read_buffer(buffer, length) != EOF) {
adler = adler32(adler, buffer, length);
}
if (adler != original_adler) error();

**Нативный результат:** `uLong`.

**Форма вызова [`adler32_z`](../archive.lm2#L12617):**

```lm2
archive\zlib\adler32_z(input_adler input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [adler32.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-61)

Источник: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_f8a226c7916c7675"></a>
## `compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@uLongf` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `uLong` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT compress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )
```

Следующие служебные function реализованы поверх основных потоко-ориентированных function. Для упрощения интерфейса предполагаются некоторые опции по умолчанию (уровень сжатия и использование memory, стандартные function memory allocation). Исходный код этих служебных function можно изменить, если вам нужны специальные опции. Версии function _z используют для длины type size_t. Обратите внимание, что в Windows long — это bit 32.

**Нативный результат:** `int`.

**Форма вызова [`compress`](../archive.lm2#L12473):**

```lm2
archive\zlib\compress(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-82)

Источник: [zlib.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1266) · [zlib.h:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1275)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0732eecb50673d02"></a>
## `compress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@uLongf` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `uLong` | Длина или размер данных, на которые ссылается `source`. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT compress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen , int level )
```

Сжимает исходный buffer в целевой buffer. sourceLen — длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть не меньше значения, возвращаемого compressBound(sourceLen). . При выходе destLen — это фактический размер сжатых данных. compress() эквивалентен compress2() с parameter уровня Z_DEFAULT_COMPRESSION.

compress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места.

**Нативный результат:** `int`.

**Форма вызова [`compress2`](../archive.lm2#L12505):**

```lm2
archive\zlib\compress2(input_dest input_destLen input_source input_sourceLen input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-67)

Источник: [zlib.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1279) · [zlib.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1292)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_8efb72d423249d2d"></a>
## `compress2_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@z_size_t` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `z_size_t` | Длина или размер данных, на которые ссылается `source`. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT compress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen , int level )
```

========================================================================= Сжимает исходный buffer в целевой buffer. parameter level имеет то же значение, что и в deflateInit. sourceLen  — это длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть как минимум на 0.1% больше, чем sourceLen плюс 12 byte. На выходе destLen — это фактический размер сжатого buffer.

compress2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, Z_STREAM_ERROR, если parameter уровня недействителен.

Версии function _z принимают argument длины size_t.

**Нативный результат:** `int`.

**Форма вызова [`compress2_z`](../archive.lm2#L12570):**

```lm2
archive\zlib\compress2_z(input_dest input_destLen input_source input_sourceLen input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-24)

Источник: [compress.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/compress.c#L11) · [zlib.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1295)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_c96172ff21b7735e"></a>
## `compressBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sourceLen` | `uLong` | Длина несжатых входных данных в байтах для вычисления верхней границы размера результата. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT compressBound ( uLong sourceLen )
```

Сжимает исходный buffer в целевой buffer. parameter level имеет то же значение, что и в deflateInit. sourceLen  — это длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть не меньше значения, возвращаемого compressBound(sourceLen). . При выходе destLen — это фактический размер сжатых данных.

compress2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, Z_STREAM_ERROR, если parameter уровня недействителен.

**Нативный результат:** `uLong`.

**Форма вызова [`compressBound`](../archive.lm2#L13183):**

```lm2
archive\zlib\compressBound(input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-96)

Источник: [zlib.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1298) · [zlib.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1311)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_c30b04673b66d467"></a>
## `compressBound_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sourceLen` | `z_size_t` | Длина несжатых входных данных в байтах для вычисления верхней границы размера результата. † |

**Тип результата LMX:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT compressBound_z ( z_size_t sourceLen )
```

====================================================================== Если memLevel или windowBits для deflateInit() изменен, то эту function необходимо обновить.

**Нативный результат:** `z_size_t`.

**Форма вызова [`compressBound_z`](../archive.lm2#L13295):**

```lm2
archive\zlib\compressBound_z(input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-91)

Источник: [compress.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/compress.c#L87) · [zlib.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1312)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a9a44b5bf4e2afda"></a>
## `compress_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@z_size_t` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `z_size_t` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT compress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )
```

**Нативный результат:** `int`.

**Форма вызова [`compress_z`](../archive.lm2#L12541):**

```lm2
archive\zlib\compress_z(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-77)

Источник: [zlib.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1277)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_339deaaf0dc42c50"></a>
## `crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uLong` | Контрольная сумма до обработки этого блока байтов; для первого блока используется начальное значение алгоритма. † |
| `buf` | `@const_Bytef` | Байты для добавления в контрольную сумму; нулевой указатель запрашивает начальное значение. † |
| `len` | `uInt` | Число входных байтов для обновления контрольной суммы. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32 ( uLong crc , const Bytef * buf , uInt len )
```

ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

Объедините две контрольные суммы Adler-32 в одну.  Для двух последовательностей byte seq1 и seq2 длиной len1 и len2 были рассчитаны контрольные суммы Adler-32 для каждой, adler1 и adler2.  adler32_combine() возвращает объединенную контрольную сумму Adler-32 последовательностей seq1 и seq2, требуя только adler1, adler2 и len2.  Обратите внимание, что type z_off_t (например, off_t) представляет собой integer со знаком.  Если len2 отрицательное значение, результат не имеет смысла или полезности.

**Нативный результат:** `uLong`.

**Форма вызова [`crc32`](../archive.lm2#L12600):**

```lm2
archive\zlib\crc32(input_crc input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-946)

Источник: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_1ed8b56517cc7169"></a>
## `crc32_combine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uLong` | Контрольная сумма первой последовательности байтов при объединении. † |
| `arg2` | `uLong` | Контрольная сумма второй последовательности байтов, добавляемой после первой. † |
| `arg3` | `z_off_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine ( uLong , uLong , z_off_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_combine`](../archive.lm2#L12676):**

```lm2
archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-981)

Источник: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031) · [crc32.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L981)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a41f845b98b94ab5"></a>
## `crc32_combine64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uLong` | Контрольная сумма первой последовательности байтов при объединении. † |
| `arg2` | `uLong` | Контрольная сумма второй последовательности байтов, добавляемой после первой. † |
| `arg3` | `z_off64_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine64 ( uLong , uLong , z_off64_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_combine64`](../archive.lm2#L12655):**

```lm2
archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-976)

Источник: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994) · [crc32.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L976)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_1edb3d5c722d3869"></a>
## `crc32_combine_gen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_off_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_gen ( z_off_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_combine_gen`](../archive.lm2#L13273):**

```lm2
archive\zlib\crc32_combine_gen(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-964)

Источник: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032) · [crc32.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L964)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_593e8de0636544ff"></a>
## `crc32_combine_gen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_off64_t` | Длина в байтах второй последовательности, контрольная сумма которой объединяется. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_gen64 ( z_off64_t )
```

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_combine_gen64`](../archive.lm2#L13253):**

```lm2
archive\zlib\crc32_combine_gen64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-954)

Источник: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995) · [crc32.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L954)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b5abdd00091862fc"></a>
## `crc32_combine_op`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc1` | `uLong` | Контрольная сумма первой последовательности байтов при объединении. † |
| `crc2` | `uLong` | Контрольная сумма второй последовательности байтов, добавляемой после первой. † |
| `op` | `uLong` | Оператор объединения CRC, ранее вычисленный для длины второй последовательности. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_op ( uLong crc1 , uLong crc2 , uLong op )
```

ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

Возвращает operator, соответствующий длине len2, который будет использоваться с crc32_combine_op(). len2 должно быть неотрицательным, иначе возвращается ноль.

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_combine_op`](../archive.lm2#L13170):**

```lm2
archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crc32.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-969)

Источник: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b0e53a585b0dc546"></a>
## `crc32_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uLong` | Контрольная сумма до обработки этого блока байтов; для первого блока используется начальное значение алгоритма. † |
| `buf` | `@const_Bytef` | Байты для добавления в контрольную сумму; нулевой указатель запрашивает начальное значение. † |
| `len` | `z_size_t` | Число входных байтов для обновления контрольной суммы. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_z ( uLong crc , const Bytef * buf , z_size_t len )
```

Обновите работающий CRC-32  с помощью byte buf[0..len-1] и верните обновленное значение CRC-32. A CRC-32 , которое находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение crc. Предварительное и постобусловливание (дополнение до единицы) выполняется внутри этой function, поэтому приложение не должно выполнять его.

Пример использования:

uLong crc = crc32(0L, Z_NULL, 0);

while (read_buffer(buffer, length) != EOF) {
crc = crc32(crc, buffer, length);
}
if (crc != original_crc) error();

**Нативный результат:** `uLong`.

**Форма вызова [`crc32_z`](../archive.lm2#L12634):**

```lm2
archive\zlib\crc32_z(input_crc input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [crc32.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-508) · [crc32.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-626)

Источник: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_7ab0247d4e073e7f"></a>
## `deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `flush` | `int` | Режим Z_* сброса или завершения, определяющий остановку операции и выдачу накопленных данных. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflate ( z_streamp strm , int flush )
```

ZEXTERN int ZEXPORT deflateInit(z_streamp strm, int уровень);

Инициализирует состояние внутреннего stream для сжатия.  field zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.  Если для zalloc и zfree установлено значение Z_NULL, deflateInit , они обновляются для использования function распределения по умолчанию.  total_in, total_out, adler и msg инициализируются.

Уровень сжатия должен быть Z_DEFAULT_COMPRESSION или между 0 и 9:
1 , что дает лучшую скорость, 9 дает лучшее сжатие, 0 вообще не дает сжатия (входные данные просто копируются блоком за раз).  Z_DEFAULT_COMPRESSION запрашивает компромисс по умолчанию между скоростью и сжатием (в настоящее время эквивалентен уровню 6).

deflateInit  возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если уровень не является допустимым уровнем сжатия, или Z_VERSION_ERROR, если версия библиотеки zlib (zlib_version) несовместим с версией, принятой вызывающей стороной (ZLIB_VERSION имеет значение null, если нет сообщения об ошибке. deflateInit не выполняет никакого сжатия).
это будет сделано с помощью deflate().

**Нативный результат:** `int`.

**Форма вызова [`deflate`](../archive.lm2#L12803):**

```lm2
archive\zlib\deflate(input_strm input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1000)

Источник: [zlib.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L231) · [zlib.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L254)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_2f397ebbe75c4840"></a>
## `deflateBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `sourceLen` | `uLong` | Длина несжатых входных данных в байтах для вычисления верхней границы размера результата. † |

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT deflateBound ( z_streamp strm , uLong sourceLen )
```

Точная настройка parameter внутреннего сжатия deflate. Это должен использовать только тот, кто понимает алгоритм, используемый zlib deflate для поиска наиболее подходящей string, и даже в этом случае только самый фанатичный оптимизатор, пытающийся выжать последний сжатый bit для своих конкретных входных данных. Прочтите исходный код deflate.c, чтобы узнать значение parameter max_lazy, good_length, nice_length,  и max_chain.

deflateTune() может быть вызван после deflateInit() или deflateInit2() и возвращает Z_OK в случае успеха или Z_STREAM_ERROR в случае недопустимого stream выкачивания.

**Нативный результат:** `uLong`.

**Форма вызова [`deflateBound`](../archive.lm2#L13081):**

```lm2
archive\zlib\deflateBound(input_strm input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-948)

Источник: [zlib.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L758) · [zlib.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L770)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_e2879a1aa3425556"></a>
## `deflateBound_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `sourceLen` | `z_size_t` | Длина несжатых входных данных в байтах для вычисления верхней границы размера результата. † |

**Тип результата LMX:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT deflateBound_z ( z_streamp strm , z_size_t sourceLen )
```

===================================================================== Для windowBits по умолчанию для 15 и memLevel из 8, эта function возвращает близкую к точной, а также небольшую верхнюю границу сжатого размера. Это расширение ~0.03% плюс небольшая константа.

Для любых настроек, отличных от значений по умолчанию для windowBits и memLevel, возвращается одна из двух границ наихудшего случая. Это максимум расширение на ~4% или ~13% плюс небольшая константа.

И 0.03%, и 4% происходят из служебных данных хранимых блоков. Первый предназначен для сохраненных блоков размером 16383 byte (memLevel == 8), , тогда как второй предназначен для сохраненных блоков размером 127 byte (наихудший случай memLevel == 1). ). Расширение происходит за счет пяти byte заголовка для каждого сохраненного блока.

Большее расширение 13% является результатом размера окна, меньшего или равного размеру buffer символов (windowBits <= memLevel + 7). ). В этом случае некоторые из сжимаемых данных могут выскользнуть из скользящего окна, препятствуя выдаче сохраненного блока. Тогда единственным выбором является фиксированный или динамический блок, где фиксированный блок ограничивает максимальное расширение до 9 bit на единицу. 8-битовый byte плюс bit 10 для каждого блока. Наименьший размер блока, для которого это может произойти, — 255 (memLevel == 2).

. Сдвиги используются для аппроксимации делений для ускорения.

**Нативный результат:** `z_size_t`.

**Форма вызова [`deflateBound_z`](../archive.lm2#L13096):**

```lm2
archive\zlib\deflateBound_z(input_strm input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-875)

Источник: [deflate.c:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L851) · [zlib.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L771)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_e82eb228d2f5d3e6"></a>
## `deflateCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `source` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateCopy ( z_streamp dest , z_streamp source )
```

Возвращает скользящий словарь, поддерживаемый функцией deflate. dictLength установлено на количество byte в словаре, и это количество byte копируется в словарь. словарь должен иметь достаточно места, где byte 32768 всегда достаточно. Если deflateGetDictionary() вызывается со словарем, равным Z_NULL, то возвращается только длина словаря и ничего не копируется. Аналогично, если dictLength равен Z_NULL, то он не установлен.

deflateGetDictionary() может возвращать длину, меньшую размера окна, даже если во входных данных было указано значение, превышающее размер окна. В этом случае он может вернуть до 258 byte меньше из-за того, как реализация deflate в zlib управляет скользящим окном и упреждающим поиском совпадений, где совпадения могут иметь длину до 258 byte. Если приложению нужны последние введенные byte размера окна, то приложение должно будет сохранить их за пределами zlib.

deflateGetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream противоречиво.

====================================================================== Скопируйте исходное состояние в состояние назначения.
Чтобы упростить исходный код, это не поддерживается для 16-bit MSDOS (у которого все равно недостаточно memory для дублирования состояний сжатия).

**Нативный результат:** `int`.

**Форма вызова [`deflateCopy`](../archive.lm2#L13353):**

```lm2
archive\zlib\deflateCopy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1336)

Источник: [deflate.c:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L1331) · [zlib.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L665) · [zlib.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L684)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_1ffcad38347ab4e5"></a>
## `deflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateEnd ( z_streamp strm )
```

deflate сжимает как можно больше данных и останавливается, когда input buffer становится пустым или output buffer заполняется. Это может привести к некоторой задержке вывода (чтение входных данных без создания каких-либо выходных данных), за исключением случаев принудительной очистки.

Подробная семантика следующая.  deflate выполняет одно или оба следующих действия:

- Сжимайте больше входных данных, начиная с next_in, и обновляйте next_in и avail_in соответственно.  Если не все входные данные могут быть обработаны (поскольку в output buffer недостаточно места), next_in и avail_in обновляются, и обработка возобновляется с этого момента для следующего вызова deflate().

- Создайте больше выходных данных, начиная с next_out, и обновите next_out и avail_out соответственно.  Это действие является обязательным, если сброс parameter не равен нулю.
Принудительная очистка часто ухудшает степень сжатия, поэтому этот parameter следует устанавливать только при необходимости.  Некоторые выходные данные могут быть предоставлены, даже если сброс равен нулю.

Перед вызовом deflate() приложение должно убедиться, что хотя бы одно из действий возможно, предоставив больше входных данных и/или потребляя больше выходных данных, и обновив avail_in или avail_out соответственно; avail_out никогда не должен быть нулевым перед вызовом.  Приложение может использовать сжатый вывод, когда оно хочет, например, когда output buffer полон (avail_out
== 0), или после каждого вызова deflate(). Если deflate возвращает Z_OK и с нулевым значением avail_out, его необходимо вызвать снова после освобождения места в output buffer, поскольку может быть еще больше выходных данных. См. deflatePending(), который можно использовать при желании, чтобы определить, есть ли в очереди output buffer или нет. в этом случае выход больше.

Обычно для parameter сброса установлено значение Z_NO_FLUSH, что позволяет deflate решить, какой объем данных нужно накопить перед выводом, чтобы максимизировать сжатие.

Если parameter сброс установлен на Z_SYNC_FLUSH, весь ожидающий вывод сбрасывается в output buffer, а вывод выравнивается по границе byte, так что декомпрессор может получить все доступные входные данные.  (В частности, avail_in равен нулю после вызова, если было достаточно места для вывода.
предоставляется перед вызовом.) Сброс может ухудшить сжатие для некоторых алгоритмов сжатия, поэтому его следует использовать только при необходимости.  Это завершает текущий блок выкачивания и следует за ним пустой сохраненный блок, состоящий из трех bit плюс bit-заполнители для следующего byte, за которым следуют четыре byte (00 00 ff ff).

Если для parameter сброс установлено значение Z_PARTIAL_FLUSH, весь ожидающий вывод сбрасывается в output buffer, но вывод не выравнивается по границе byte.  Все входные данные на данный момент будут доступны декомпрессору, как и для Z_SYNC_FLUSH.
На этом текущий блок выкачивания завершается, а за ним следует пустой блок фиксированных кодов длиной 10 bit.  Это гарантирует, что будет выведено достаточно byte, чтобы декомпрессор завершил блок до появления пустого блока с фиксированными кодами.

Если для parameter Flush установлено значение Z_BLOCK, блок дефлирования завершается и генерируется, как и в случае с Z_SYNC_FLUSH, но вывод не выравнивается по границе byte, и до семи bit текущего блока сохраняется для записи в качестве следующего byte после завершения следующего блока дефлирования.  В этом случае в этот момент декомпрессору может не быть предоставлено достаточно bit для завершения распаковки данных, переданных на данный момент в компрессор.  Возможно, ему придется дождаться выдачи следующего блока.  Это для продвинутых приложений, которым необходимо контролировать выброс блоков сдувания.

Если для parameter сброс установлено значение Z_FULL_FLUSH, весь вывод сбрасывается, как и в случае с Z_SYNC_FLUSH, а состояние сжатия сбрасывается, так что распаковка может быть возобновлена ​​с этой точки, если предыдущие сжатые данные были повреждены или если требуется произвольный доступ.  Слишком частое использование Z_FULL_FLUSH может серьезно ухудшить сжатие.

Если deflate возвращает avail_out == 0, , эту function необходимо вызвать еще раз с тем же значением параметраlush и большим объемом выходного пространства (обновленный avail_out), пока сброс не завершится (deflate возвращает ненулевой avail_out).  В случае Z_FULL_FLUSH или Z_SYNC_FLUSH убедитесь, что avail_out больше шести, когда начинается маркер сброса, чтобы избежать повторения маркеров сброса при повторном вызове deflate(), когда avail_out == 0.

. Если parameter сброс установлен на Z_FINISH, ожидающий ввод обрабатывается, ожидающий вывод сбрасывается и deflate возвращается с Z_STREAM_END, если было достаточно места для вывода.  Если deflate возвращает Z_OK или Z_BUF_ERROR, эту function необходимо вызвать еще раз с Z_FINISH и большим выходным пространством (обновленный avail_out), но без входных данных, пока она не вернет Z_STREAM_END или ошибку.  После того, как deflate возвратил Z_STREAM_END, единственными возможными операциями с stream являются deflateReset или deflateEnd.

Z_FINISH , которые можно использовать в первом вызове deflate после deflateInit, если все сжатие должно быть выполнено за один шаг.  Для завершения за один вызов avail_out должен быть не меньше значения, возвращаемого deflateBound (см. ниже).  Тогда deflate гарантированно вернет Z_STREAM_END.  Если предоставлено недостаточно места для вывода, deflate не вернет Z_STREAM_END, и его необходимо вызвать снова, как описано выше.

deflate() устанавливает для strm->adler контрольную сумму Adler-32 всех прочитанных на данный момент входных данных (то есть total_in byte).  Если генерируется stream gzip, то strm->adler будет контрольной суммой CRC-32  прочитанного на данный момент ввода.  (См. deflateInit2 ниже.)

deflate() может обновить strm->data_type, если сможет правильно предположить type входных данных (Z_BINARY или Z_TEXT).  В случае сомнений данные считаются двоичными.  Это field предназначено только для информационных целей и никак не влияет на алгоритм сжатия.

deflate() возвращает Z_OK, если был достигнут некоторый прогресс (обработано больше входных данных или произведено больше выходных данных), Z_STREAM_END, если весь ввод был использован и весь вывод был произведен (только если для parameter сброс установлено значение
Z_FINISH), Z_STREAM_ERROR , если состояние stream было противоречивым (например, если next_in или next_out было Z_NULL или состояние было случайно переписано приложением), или Z_BUF_ERROR, если прогресс невозможен (например, avail_in или avail_out) был равен нулю).  Обратите внимание, что Z_BUF_ERROR не является фатальным, и deflate() можно вызвать снова с большим количеством входного и большего выходного пространства для продолжения сжатия.

**Нативный результат:** `int`.

**Форма вызова [`deflateEnd`](../archive.lm2#L13373):**

```lm2
archive\zlib\deflateEnd(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1312)

Источник: [zlib.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L255) · [zlib.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L367)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_d8ae9843d9ba0e0a"></a>
## `deflateGetDictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `dictionary` | `@Bytef` | Буфер для текущих байтов словаря скользящего окна. † |
| `dictLength` | `@uInt` | Принимает число байтов, находящихся в текущем словаре. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )
```

Инициализирует словарь сжатия из заданной последовательности byte без создания сжатого вывода. При использовании format zlib эту function необходимо вызывать сразу после deflateInit, deflateInit2  или deflateReset и перед любым вызовом deflate. При выполнении необработанного выкачивания эту function необходимо вызывать либо перед любым вызовом выкачивания, либо сразу после завершения блока выкачивания, т. е. после того, как весь ввод был использован и весь вывод был доставлен при использовании любой из опций сброса Z_BLOCK, Z_PARTIAL_FLUSH, Z_SYNC_FLUSH,  или Z_FULL_FLUSH. Компрессор и декомпрессор должны использовать один и тот же словарь (см. inflateSetDictionary).

Словарь должен состоять из string (последовательностей byte), которые могут позже встретиться в данных, подлежащих сжатию, при этом наиболее часто используемые string желательно помещать в конец словаря.  Использование словаря наиболее полезно, когда данные, подлежащие сжатию, короткие и могут быть предсказаны с хорошей точностью; тогда данные можно сжать лучше, чем с пустым словарем по умолчанию.

В зависимости от размера structure данных сжатия, выбранного deflateInit или deflateInit2, часть словаря фактически может быть отброшена, например, если словарь больше, чем размер окна, указанный в deflateInit или deflateInit2.  Таким образом, string, которые могут оказаться наиболее полезными, следует помещать в конец словаря, а не в начало.  Кроме того, текущая реализация deflate будет использовать максимум размер окна минус 262 byte предоставленного словаря.

По возвращении из этой function для strm->adler устанавливается значение словаря Adler-32; декомпрессор может позже использовать это значение, чтобы определить, какой словарь использовался компрессором.  (Значение Adler-32 применяется ко всему словарю, даже если компрессором фактически используется только часть словаря.) Если было запрошено необработанное дефлирование, то значение Adler-32 не вычисляется и strm->adler не устанавливается.

deflateSetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если parameter недействителен (например, словарь имеет значение Z_NULL) или состояние stream противоречиво (например, если для этого stream уже была вызвана дефляция или если не на границе блока для необработанного дефляции).  deflateSetDictionary не выполняет никакого сжатия: это будет сделано с помощью deflate().

**Нативный результат:** `int`.

**Форма вызова [`deflateGetDictionary`](../archive.lm2#L12998):**

```lm2
archive\zlib\deflateGetDictionary(input_strm input_dictionary input_dictLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-625)

Источник: [zlib.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L621) · [zlib.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_c302209dfbb81ea5"></a>
## `deflateInit2_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |
| `method` | `int` | Идентификатор метода сжатия; эта реализация требует Z_DEFLATED. † |
| `windowBits` | `int` | Логарифмический размер скользящего окна и выбор raw-deflate либо оболочки gzip. † |
| `memLevel` | `int` | Уровень внутренней памяти сжатия, управляющий таблицами хеширования и хранением ожидающих символов. † |
| `strategy` | `int` | Стратегия сжатия Z_*, выбирающая поиск совпадений и способ кодирования данных. † |
| `version` | `const_char_ptr` | Строка версии zlib вызывающей стороны для проверки совместимости ABI при инициализации. † |
| `stream_size` | `int` | Значение sizeof(z_stream) вызывающей стороны, сравниваемое с размером структуры в библиотеке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateInit2_ ( z_streamp strm , int level , int method , int windowBits , int memLevel , int strategy , const char * version , int stream_size )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateInit2_`](../archive.lm2#L12960):**

```lm2
archive\zlib\deflateInit2_(input_strm input_level input_method input_windowBits input_memLevel input_strategy input_version input_stream_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-387)

Источник: [zlib.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1917)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_db085480176c5ee7"></a>
## `deflateInit_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |
| `version` | `const_char_ptr` | Строка версии zlib вызывающей стороны для проверки совместимости ABI при инициализации. † |
| `stream_size` | `int` | Значение sizeof(z_stream) вызывающей стороны, сравниваемое с размером структуры в библиотеке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateInit_ ( z_streamp strm , int level , const char * version , int stream_size )
```

deflateInit и inflateInit — это макросы, позволяющие проверить версию zlib и представление z_stream compiler:

**Нативный результат:** `int`.

**Форма вызова [`deflateInit_`](../archive.lm2#L12856):**

```lm2
archive\zlib\deflateInit_(input_strm input_level input_version input_stream_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-379)

Источник: [zlib.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1910) · [zlib.h:1913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1913)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_dac5e153fedd9bb1"></a>
## `deflateParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |
| `strategy` | `int` | Стратегия сжатия Z_*, выбирающая поиск совпадений и способ кодирования данных. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateParams ( z_streamp strm , int level , int strategy )
```

Эта function эквивалентна deflateEnd, за которой следует deflateInit, но не освобождает и не перераспределяет внутреннее состояние сжатия. stream оставит без изменений уровень сжатия и любые другие атрибуты, которые могли быть установлены. total_in, total_out, adler и msg инициализируются.

deflateReset возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL).

**Нативный результат:** `int`.

**Форма вызова [`deflateParams`](../archive.lm2#L12914):**

```lm2
archive\zlib\deflateParams(input_strm input_level input_strategy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-793)

Источник: [zlib.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L705) · [zlib.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L715)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_c9b9bfdb872fe6a4"></a>
## `deflatePending`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `pending` | `@uint` | Принимает число сформированных, но ещё не выданных выходных байтов. † |
| `bits` | `@int` | Принимает число ожидающих битов, ещё не образующих полный выходной байт. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflatePending ( z_streamp strm , unsigned * pending , int * bits )
```

deflateBound() возвращает верхнюю границу сжатого размера после дефляции sourceLen byte. Его необходимо вызывать после deflateInit() или deflateInit2(), а также после deflateSetHeader() или deflateSetDictionary(), если они используются. Это будет использоваться для выделения output buffer для дефляции за один проход и поэтому будет вызываться перед deflate(). Если этот первый вызов deflate() предоставляет входные byte sourceLen, output buffer, выделенный для размера, возвращаемого deflateBound(), и значение сброса Z_FINISH, то deflate() гарантированно вернет Z_STREAM_END. Обратите внимание, что сжатый размер может оказаться больше значения, возвращаемого функцией deflateBound(), если используются параметры очистки, отличные от Z_FINISH или Z_NO_FLUSH.

deflateBound_z() — то же самое, но принимает и возвращает длину size_t.  Обратите внимание, что в Windows long — это bit 32.

**Нативный результат:** `int`.

**Форма вызова [`deflatePending`](../archive.lm2#L13065):**

```lm2
archive\zlib\deflatePending(input_strm input_pending input_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-736)

Источник: [zlib.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L772) · [zlib.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L788)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_5b4cc48e2fc4e58c"></a>
## `deflatePrime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `bits` | `int` | Число младших битов value для вставки в выход raw-deflate. † |
| `value` | `int` | Целое число, запрошенные младшие биты которого вставляются в битовый буфер потока. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflatePrime ( z_streamp strm , int bits , int value )
```

deflateUsed() возвращает в *bit самое последнее количество bit выкачивания, использованных в последнем byte при сбросе до границы byte. Результат будет 1..8,  или 0, если сброса еще не было. Это помогает определить местоположение последнего bit stream выкачивания.

deflateUsed возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.

**Нативный результат:** `int`.

**Форма вызова [`deflatePrime`](../archive.lm2#L12888):**

```lm2
archive\zlib\deflatePrime(input_strm input_bits input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-759)

Источник: [zlib.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L808) · [zlib.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0199d8daa46d846b"></a>
## `deflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateReset ( z_streamp strm )
```

Устанавливает stream назначения как полную копию исходного stream.

Эта function может быть полезна, когда будет опробовано несколько стратегий сжатия, например, когда существует несколько способов предварительной обработки входных данных с помощью фильтра.  stream, которые будут отброшены, затем следует освободить вызовом deflateEnd.  Обратите внимание, что deflateCopy дублирует состояние внутреннего сжатия, которое может быть довольно большим, поэтому эта стратегия медленная и может потреблять много memory.

deflateCopy возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc был Z_NULL).  msg остается неизменным как в источнике, так и в пункте назначения.  Если deflateCopy завершается сбоем и dest не Z_NULL, тогда dest->state устанавливается в Z_NULL, а dest в противном случае не изменяется, так что deflateEnd(dest) можно вызывать безопасно, хотя dest не является пригодным для использования stream.

**Нативный результат:** `int`.

**Форма вызова [`deflateReset`](../archive.lm2#L13379):**

```lm2
archive\zlib\deflateReset(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-718)

Источник: [zlib.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L686) · [zlib.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L704)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_d4317138babdac47"></a>
## `deflateResetKeep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateResetKeep ( z_streamp )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateResetKeep`](../archive.lm2#L13315):**

```lm2
archive\zlib\deflateResetKeep(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-644)

Источник: [zlib.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2051) · [deflate.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L644)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0c48af9d462f9377"></a>
## `deflateSetDictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `dictionary` | `@const_Bytef` | Байты предварительного словаря для инициализации истории сжатия или распаковки. † |
| `dictLength` | `uInt` | Число байтов предварительного словаря. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )
```

ZEXTERN int ZEXPORT deflateInit2(z_streamp strm, уровень int, method int, стратегия int windowBits, int memLevel, int );

Это еще одна версия deflateInit с большим количеством возможностей сжатия.  field zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.

parameter method — это method сжатия.  В этой версии библиотеки это должен быть Z_DEFLATED.

parameter windowBits представляет собой логарифм по основанию два от размера окна (размера buffer истории).  Для этой версии библиотеки оно должно находиться в диапазоне 8..15 .  Большие значения этого parameter приводят к лучшему сжатию за счет использования memory.  Значением по умолчанию является 15, если вместо него используется deflateInit.

Для текущей реализации deflate() значение windowBits 8 (размер окна 256 byte) не поддерживается.  В результате запрос 8 приведет к 9 (окно 512-byte).  В этом случае передача 8 в inflateInit2() приведет к ошибке, когда заголовок zlib с 9 сверяется с инициализацией inflate().  Решение состоит в том, чтобы не использовать 8 с deflateInit2() с этой инициализацией или, по крайней мере, в этом случае использовать 9 с inflateInit2().

windowBits  (также может быть -8..-15  для необработанного дефлирования).  В данном случае -windowBits определяет размер окна.  deflate() затем сгенерирует необработанные данные deflate без заголовка или концевика zlib и не будет вычислять проверочное значение.

windowBits также может быть больше 15 для дополнительного кодирования gzip.  Добавьте 16 к windowBits, чтобы записать простой заголовок и трейлер gzip вокруг сжатых данных вместо оболочки zlib.  Заголовок gzip не будет иметь ни имени файла, ни дополнительных данных, ни комментариев, ни времени модификации (установлено в ноль), ни CRC заголовка, а для операционной системы будет установлено соответствующее значение, если операционная система была определена во время компиляции.  Если записывается stream gzip, strm->adler — это CRC-32  вместо Adler-32.

Для кодирования raw deflate или gzip запрос на байтовое окно 256 отклоняется как недействительный, поскольку только заголовок zlib предоставляет средство передачи размера окна декомпрессору.

parameter memLevel указывает, сколько memory следует выделить для состояния внутреннего сжатия.  memLevel=1  использует минимум memory, но работает медленно и снижает степень сжатия; memLevel=9  использует максимум memory для оптимальной скорости.  Значение по умолчанию — 8.  См. zconf.h, чтобы узнать общее использование memory в зависимости от windowBits и memLevel.

parameter стратегии используется для настройки алгоритма сжатия.  Используйте значение Z_DEFAULT_STRATEGY для обычных данных, Z_FILTERED для данных, созданных фильтром (или предиктором), Z_RLE, чтобы ограничить расстояния совпадения единицей (кодирование длин серий), или Z_HUFFMAN_ONLY, чтобы принудительно использовать только кодирование Хаффмана (без сопоставления string).  Отфильтрованные данные состоят в основном из небольших значений с несколько случайным распределением, создаваемых фильтрами PNG.  В этом случае алгоритм сжатия настроен на лучшее сжатие.  Эффект Z_FILTERED заключается в том, чтобы принудительно использовать больше кода Хаффмана и меньше совпадений string, чем по умолчанию; он занимает промежуточное положение между Z_DEFAULT_STRATEGY и Z_HUFFMAN_ONLY.
Z_RLE , почти так же быстр, как Z_HUFFMAN_ONLY, но должен обеспечивать лучшее сжатие данных изображения PNG, чем только Huffman.  Степень совпадения string от большинства до отсутствия: Z_DEFAULT_STRATEGY, Z_FILTERED, Z_RLE, , затем Z_HUFFMAN_ONLY. parameter стратегии влияет на степень сжатия, но никогда не влияет на правильность сжатого вывода, даже если он не установлен оптимально для данных данных.  Z_FIXED использует сопоставление string по умолчанию, но предотвращает использование динамических кодов Хаффмана, что позволяет использовать более простой декодер для специальных приложений.

deflateInit2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если какой-либо parameter недействителен (например, недопустимый parameter).
method) или Z_VERSION_ERROR, если версия библиотеки zlib (zlib_version) несовместима с версией, принятой вызывающей стороной (ZLIB_VERSION).  msg имеет значение null, если нет сообщения об ошибке.  deflateInit2 не выполняет никаких действий.
сжатие: это будет сделано с помощью deflate().

**Нативный результат:** `int`.

**Форма вызова [`deflateSetDictionary`](../archive.lm2#L13024):**

```lm2
archive\zlib\deflateSetDictionary(input_strm input_dictionary input_dictLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-558)

Источник: [zlib.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L542) · [zlib.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L618)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b5680217daa75adf"></a>
## `deflateSetHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `head` | `gz_headerp` | Метаданные заголовка gzip для записи, включая необязательное имя файла, комментарий и дополнительные данные. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateSetHeader ( z_streamp strm , gz_headerp head )
```

deflatePrime() вставляет bit в output stream выкачивания. Цель состоит в том, чтобы эта function использовалась для запуска вывода выкачивания с bit, оставшимися от предыдущего stream выкачивания при добавлении к нему. Таким образом, эту function можно использовать только для необработанного дефлирования и ее необходимо использовать перед первым вызовом deflate() после deflateInit2() или deflateReset(). bit должны быть меньше или равны 16, и что многие из младших bit значения будут вставлены в выходные данные.

deflatePrime возвращает Z_OK в случае успеха, Z_BUF_ERROR, если во внутреннем buffer недостаточно места для вставки bit, или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.

**Нативный результат:** `int`.

**Форма вызова [`deflateSetHeader`](../archive.lm2#L12743):**

```lm2
archive\zlib\deflateSetHeader(input_strm input_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-728)

Источник: [zlib.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L821) · [zlib.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_6a181ca348b0264d"></a>
## `deflateTune`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `good_length` | `int` | Длина совпадения, при которой поиск становится более быстрым и ограниченным. † |
| `max_lazy` | `int` | Порог длины совпадения, ниже которого проверяется следующая позиция для поиска лучшего совпадения. † |
| `nice_length` | `int` | Достаточная длина совпадения для прекращения дальнейшего поиска. † |
| `max_chain` | `int` | Максимальное число кандидатов хеш-цепочки при поиске совпадений. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateTune ( z_streamp strm , int good_length , int max_lazy , int nice_length , int max_chain )
```

Динамически обновляйте уровень сжатия и стратегию сжатия. Интерпретация уровня и стратегии аналогична deflateInit2(). Это можно использовать для переключения между сжатием и прямым копированием входных данных или для переключения на другой тип входных данных, требующий другой стратегии. Если метод сжатия (который является function уровня) или стратегия изменены, и если с момента инициализации или сброса состояния были какие-либо вызовы deflate(), то доступные на данный момент входные данные сжимаются со старым уровнем и стратегией с использованием deflate(strm, Z_BLOCK). Существует три подхода к уровням сжатия 0, 1..3,  и 4..9  соответственно. Новый уровень и стратегия вступят в силу при следующем вызове deflate().

Если функция deflate(strm, Z_BLOCK) выполняется функцией deflateParams() и для ее завершения недостаточно места на выходе, то изменение parameter не вступит в силу.  В этом случае deflateParams() можно вызвать снова с теми же parameter и большим количеством выходного пространства, чтобы повторить попытку.

Чтобы гарантировать изменение parameter с первой попытки, перед вызовом deflateParams() stream deflate должен быть сброшен с помощью deflate() с Z_BLOCK или другим запросом на сброс до тех пор, пока strm.avail_out не станет равным нулю.
Тогда перед вызовом deflateParams() больше не нужно предоставлять входные данные.
Если это будет сделано, старый уровень и стратегия будут применены к данным, сжатым до deflateParams(), а новый уровень и стратегия будут применены к данным, сжатым после deflateParams().

deflateParams . В случае успеха возвращается Z_OK, Z_STREAM_ERROR, если состояние исходного stream было противоречивым или если parameter недействителен, или Z_BUF_ERROR, если не хватало выходного пространства для завершения сжатия доступных входных данных перед изменением стратегии или подхода.  Обратите внимание, что в случае Z_BUF_ERROR parameter не изменяются.  return value Z_BUF_ERROR не является фатальным, и в этом случае deflateParams() можно повторить с большим количеством выходного пространства.

**Нативный результат:** `int`.

**Форма вызова [`deflateTune`](../archive.lm2#L12936):**

```lm2
archive\zlib\deflateTune(input_strm input_good_length input_max_lazy input_nice_length input_max_chain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-838)

Источник: [zlib.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L718) · [zlib.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L753)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_892497a51e2ef979"></a>
## `deflateUsed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `bits` | `@int` | Принимает число использованных битов последнего байта при последнем выравнивающем сбросе; ноль, если такого сброса не было. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT deflateUsed ( z_streamp strm , int * bits )
```

deflatePending() возвращает количество byte и bit вывода, которые были сгенерированы, но еще не представлены в доступном выводе. Непредоставленные byte могут быть связаны с использованием доступного выходного пространства. Количество непредоставленных выходных bit находится между 0 и 7, где они ожидают присоединения дополнительных bit для заполнения полного byte. Если ожидание или bit равны Z_NULL, то эти значения не устанавливаются.

deflatePending возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.  Если int — это bit 16, а memLevel — это 9, то количество ожидающих byte может не поместиться в unsigned число. В этом случае возвращается Z_BUF_ERROR, а *pending устанавливается в максимальное значение без знака.

**Нативный результат:** `int`.

**Форма вызова [`deflateUsed`](../archive.lm2#L13048):**

```lm2
archive\zlib\deflateUsed(input_strm input_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deflate.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-751)

Источник: [zlib.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L791) · [zlib.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_556216ec025c953e"></a>
## `get_crc_table`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@const_z_crc_t_FAR`.

```c
ZEXTERN const z_crc_t FAR * ZEXPORT get_crc_table ( void )
```

===================================================================== Эта function может использоваться ассемблерными версиями crc32() и для принудительной генерации таблиц CRC в многопоточном приложении.

**Нативный результат:** `const z_crc_t FAR *`.

**Форма вызова [`get_crc_table`](../archive.lm2#L13116):**

```lm2
archive\zlib\get_crc_table()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [crc32.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-482)

Источник: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a1e00c410ab43255"></a>
## `gzbuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `size` | `uint` | Требуемый размер внутреннего буфера файла gzip в байтах. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzbuffer ( gzFile file , unsigned size )
```

Свяжите gzFile с file descriptor fd. file descriptor получаются из таких вызовов, как open, dup, creat, pipe или fileno (если файл ранее был открыт с помощью fopen). parameter режима такой же, как в gzopen. 'e' в режиме установит flag fd для закрытия файла при вызове execve(). 'N' в режиме установит flag неблокировки fd.

Следующий вызов gzclose для возвращенного gzFile также закроет file descriptor fd, точно так же, как fclose(fdopen(fd, mode)) закрывает file descriptor fd.  Если вы хотите оставить fd открытым, используйте fd = dup(fd_keep); gz = gzdopen(fd, mode);.  Дублированный descriptor следует сохранить во избежание утечки, поскольку gzdopen не закрывает fd в случае сбоя.  Если вы используете fileno() для получения file descriptor из FILE *, вам придется использовать dup(), чтобы избежать double-close() file descriptor.  И gzclose(), и fclose() закроют связанный file descriptor, поэтому у них должны быть разные file descriptor.

gzdopen возвращает NULL, если для выделения состояния gzFile недостаточно memory, если указан недопустимый режим (не указан 'r', 'w',  или 'a' или указан '+') или если fd равен -1.  file descriptor не используется до следующей операции чтения, записи, поиска или закрытия gz*, поэтому gzdopen не обнаружит, что fd недействителен (если только fd не равен -1).

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzbuffer`](../archive.lm2#L12342):**

```lm2
archive\zlib\gzbuffer(input_file input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-327)

Источник: [gzlib.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L326) · [zlib.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1409) · [zlib.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1433)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_1810fb9c7e729028"></a>
## `gzclearerr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

```c
ZEXTERN void ZEXPORT gzclearerr ( gzFile file )
```

Возвращает сообщение об ошибке для последней ошибки, произошедшей в файле. Если errnum не NULL, *errnum задается как номер ошибки zlib. Если ошибка произошла в файловой системе, а не в библиотеке сжатия, для *errnum устанавливается значение Z_ERRNO, и приложение может обратиться к errno, чтобы получить точный error code. Об ошибке сообщает gzerror() сразу после ее обнаружения, что может произойти до того, как будут возвращены все данные, прочитанные до ошибки.

Приложение не должно изменять возвращаемую string.  Будущие вызовы этой function могут сделать недействительной ранее возвращенную string.  Если файл закрыт, string, ранее возвращенная gzerror, больше не будет доступна.

gzerror() следует использовать для различения ошибок от конца файла для тех function, которые указаны выше, которые не различают эти случаи в своих return value.

-- см. zlib.h --

**Нативный результат:** `void`.

**Форма вызова [`gzclearerr`](../archive.lm2#L12171):**

```lm2
archive\zlib\gzclearerr(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-535)

Источник: [gzlib.c:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L534) · [zlib.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1785) · [zlib.h:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1802)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_6d54667e67cd07d8"></a>
## `gzclose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzclose ( gzFile file )
```

Возвращайте true (1), если файл копируется непосредственно во время чтения, или false (0), если файл представляет собой распаковываемый stream gzip.

Если входной файл пуст, gzdirect() вернет true, поскольку входные данные не содержат stream gzip.

Если gzdirect() используется сразу после gzopen() или gzdopen(), это приведет к выделению buffer, позволяющих прочитать файл и определить, является ли он файлом gzip. Поэтому, если используется gzbuffer(), его следует вызывать перед gzdirect(). Если входные данные записываются одновременно или устройство неблокируется, то gzdirect() может дать другой ответ после того, как будут накоплены четыре byte входных данных, что необходимо для подтверждения или отклонения заголовка gzip. До этого gzdirect() вернет true (1).

При записи gzdirect() возвращает true (1), если была запрошена прозрачная запись ("wT" для режима gzopen()), или false (0) в противном случае.  (Примечание:
gzdirect() не требуется при записи.  Прозрачная запись должна быть явно запрошена, чтобы приложение уже знало ответ.  При статическом связывании использование gzdirect() будет включать весь код zlib для чтения и распаковки файлов gzip, что может быть нежелательно.)

gzclose() находится в отдельном файле, поэтому он подключается только в том случае, если он используется.
Таким образом, вместо этого можно использовать другие function gzclose, чтобы избежать связывания ненужных процедур сжатия или распаковки.

**Нативный результат:** `int`.

**Форма вызова [`gzclose`](../archive.lm2#L12111):**

```lm2
archive\zlib\gzclose(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzclose.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=ru#line-11)

Источник: [gzclose.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzclose.c#L8) · [zlib.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1736) · [zlib.h:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1759)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_79a3d1a6a6c1cc3e"></a>
## `gzclose_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzclose_r ( gzFile file )
```

Очистите весь ожидающий вывод для файла, при необходимости закройте файл и освободите состояние (де) сжатия. Обратите внимание, что после закрытия файла вы не можете вызвать gzerror с файлом, поскольку его structure были освобождены. gzclose не должен вызываться более одного раза для одного и того же файла, так же как free не должен вызываться более одного раза в одном и том же месте.

gzclose вернет Z_STREAM_ERROR, если файл недействителен, Z_ERRNO при ошибке операции с файлом, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если последнее чтение завершилось в середине stream gzip, или Z_OK в случае успеха.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzclose_r`](../archive.lm2#L12119):**

```lm2
archive\zlib\gzclose_r(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-704)

Источник: [gzread.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L703) · [zlib.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1760) · [zlib.h:1772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1772)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_031f6828d460df24"></a>
## `gzclose_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzclose_w ( gzFile file )
```

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzclose_w`](../archive.lm2#L12125):**

```lm2
archive\zlib\gzclose_w(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-702)

Источник: [gzwrite.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L701) · [zlib.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1773)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0a6af755a632c4c0"></a>
## `gzdirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzdirect ( gzFile file )
```

Возвращайте true (1), если индикатор конца файла был установлен во время чтения, и false (0) в противном случае. Обратите внимание, что индикатор конца файла устанавливается только в том случае, если чтение пыталось пройти за конец ввода, но не удалось. Следовательно, как и feof(), gzeof() может возвращать false, даже если больше нет данных для чтения, в случае, если последний запрос на чтение был для точного количества byte, оставшихся во входном файле. Это произойдет, если размер входного файла точно кратен размеру buffer.

Если gzeof() возвращает true, то function чтения больше не будут возвращать данные, если только индикатор конца файла не будет сброшен function gzclearerr() и входной файл не увеличился с момента обнаружения предыдущего конца файла.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzdirect`](../archive.lm2#L12134):**

```lm2
archive\zlib\gzdirect(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-684)

Источник: [gzread.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L683) · [zlib.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1721) · [zlib.h:1735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1735)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_9a76d5faa4712f98"></a>
## `gzdopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Существующий файловый дескриптор для оболочки потока gzip. † |
| `mode` | `const_char_ptr` | Режим открытия: чтение, запись или добавление, с необязательным уровнем либо стратегией сжатия. † |

**Тип результата LMX:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzdopen ( int fd , const char * mode )
```

ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

Откройте файл gzip (.gz) по указанному пути для чтения и распаковки или сжатия и записи.  parameter режима такой же, как в fopen ("rb" или "wb"), но также может включать уровень сжатия ("wb9") или стратегию: 'f' для отфильтрованных данных, как в "wb6f", 'h' , для сжатия только по методу Хаффмана, как в "wb1h",
'R' , для кодирования длин серий, как в "wb1R" или 'F' для фиксированного сжатия кода, как в "wb9F".  (Дополнительную информацию о parameter стратегии см. в описании deflateInit2.) 'T' запросит прозрачную запись или добавление без сжатия и без использования format gzip. 'T' нельзя использовать для принудительного прозрачного чтения. Прозрачное чтение выполняется автоматически, если в начале нет заголовка gzip. Прозрачное чтение можно отключить с помощью опции 'G', которая вместо этого вернет ошибку, если заголовок gzip отсутствует. 'N' откроет файл в неблокирующем режиме.

'a' можно использовать вместо 'w', чтобы запросить добавление записываемого stream gzip к файлу.  '+' приведет к ошибке, поскольку чтение и запись в один и тот же файл gzip не поддерживаются.  Добавление 'x' при записи создаст исключительно файл, что не удастся, если файл уже существует.  В системах, которые его поддерживают, добавление 'e' при чтении или записи установит flag закрытия файла при вызове execve().

Эти function, как и gzip, будут читать и декодировать последовательность stream gzip в файле.  Для создания такого файла можно использовать function добавления gzopen().  (Также см. gzflush() для другого способа сделать это.) При добавлении gzopen не проверяет, начинается ли файл с stream gzip, а также не ищет конец stream gzip, чтобы начать добавление.  gzopen просто добавит stream gzip к существующему файлу.

gzopen можно использовать для чтения файла, который не имеет format gzip; в этом случае gzread будет напрямую читать файл без распаковки.  При чтении это будет обнаружено автоматически путем поиска магического двухбайтового заголовка gzip.

gzopen возвращает NULL, если файл не удалось открыть, если было недостаточно memory для выделения состояния gzFile или если был указан недопустимый режим (не был указан 'r', 'w',  или 'a' или был предоставлен '+').
errno можно проверить, чтобы определить, была ли причина сбоя gzopen в том, что файл не удалось открыть. Обратите внимание: если 'N' находится в режиме неблокировки, сам open() может завершиться неудачей, чтобы не блокироваться. В этом случае gzopen() вернет NULL, а ошибка будет EAGAIN или EWOULDBLOCK. Затем можно повторить вызов gzopen(). Если приложению необходимо заблокировать открытие файла, оно может использовать open() без O_NONBLOCK, а затем gzdopen() с результирующим file descriptor и 'N' в режиме, который установит его в неблокирующий режим.

-- см. zlib.h --

**Нативный результат:** `gzFile`.

**Форма вызова [`gzdopen`](../archive.lm2#L12419):**

```lm2
archive\zlib\gzdopen(input_fd input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-303)

Источник: [gzlib.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L302) · [zlib.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1360) · [zlib.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_170b26f56b8111e3"></a>
## `gzeof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzeof ( gzFile file )
```

ZEXTERN z_off_t ZEXPORT gzoffset (файл gzFile);

Возвращает текущее сжатое (фактическое) offset чтения или записи файла.  Это offset включает в себя количество byte, предшествующих stream gzip, например, при добавлении или при использовании gzdopen() для чтения.  При чтении offset не включает еще неиспользованный буферизованный ввод.  Эту информацию можно использовать для индикатора прогресса.  В случае ошибки gzoffset() возвращает -1.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzeof`](../archive.lm2#L12140):**

```lm2
archive\zlib\gzeof(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-502)

Источник: [gzlib.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L501) · [zlib.h:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1710) · [zlib.h:1720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1720)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_2e5cfd16b44b5c42"></a>
## `gzerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `errnum` | `@int` | Принимает текущий код ошибки zlib потока gzip. † |

**Тип результата LMX:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT gzerror ( gzFile file , int * errnum )
```

То же, что и gzclose(), но gzclose_r() используется только при чтении, а gzclose_w() — только при записи или добавлении. Преимущество использования их вместо gzclose() заключается в том, что они позволяют избежать связывания кода сжатия или распаковки zlib, который не используется только при чтении или только записи соответственно. Если используется gzclose(), то код сжатия и распаковки будет включен в приложение при связывании со статической библиотекой zlib.

-- см. zlib.h --

**Нативный результат:** `const char *`.

**Форма вызова [`gzerror`](../archive.lm2#L12326):**

```lm2
archive\zlib\gzerror(input_file input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-517)

Источник: [gzlib.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L516) · [zlib.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1774) · [zlib.h:1784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1784)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_39c9b673b8c6afb6"></a>
## `gzflush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `flush` | `int` | Режим Z_* сброса или завершения, определяющий остановку операции и выдачу накопленных данных. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzflush ( gzFile file , int flush )
```

Нажмите c обратно в stream, чтобы файл был прочитан как первый символ при следующем чтении. Всегда разрешен хотя бы один символ возврата. gzungetc() возвращает введенный символ или -1 в случае ошибки. gzungetc() завершится ошибкой, если c равен -1, и может завершиться ошибкой, если символ был отправлен, но еще не прочитан. Если gzungetc используется сразу после gzopen или gzdopen, допускается, по крайней мере, размер output buffer для передаваемых символов. (См. gzbuffer выше.) Вставленный символ будет отброшен, если положение stream будет изменено с помощью gzseek() или gzrewind().

gzungetc(-1, file) заставит выполнить любой ожидающий поиск. Затем gztell() сообщит о позиции, даже если запрошенный поиск достиг конца файла.
Это можно использовать для определения количества несжатых byte в файле gzip без необходимости чтения его в buffer.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzflush`](../archive.lm2#L12277):**

```lm2
archive\zlib\gzflush(input_file input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-638)

Источник: [gzwrite.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L637) · [zlib.h:1638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1638) · [zlib.h:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1654)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_9098d5c5caac5b42"></a>
## `gzfread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `voidp` | Буфер для распакованных байтов; gzgets добавляет завершающий ноль C-строки. † |
| `size` | `z_size_t` | Размер одного передаваемого элемента в байтах. † |
| `nitems` | `z_size_t` | Число передаваемых элементов. † |
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT gzfread ( voidp buf , z_size_t size , z_size_t nitems , gzFile file )
```

Чтение и распаковка до len несжатых byte из файла в buf. Если входной файл не в format gzip, gzread копирует заданное количество byte в buffer непосредственно из файла.

Достигнув конца stream gzip во входных данных, gzread продолжит чтение в поисках другого stream gzip.  Во входной файл можно объединить любое количество stream gzip, и все они будут распакованы с помощью gzread().
Если после stream gzip встречается что-то иное, чем stream gzip, оставшийся мусор игнорируется (и ошибка не возвращается).

gzread можно использовать для чтения файла gzip, который записывается одновременно.
Достигнув конца ввода, gzread вернется с доступными данными.  Если error code, возвращаемый gzerror, — Z_OK или Z_BUF_ERROR, то gzclearerr можно использовать для очистки индикатора конца файла, чтобы разрешить повторную попытку gzread.  Z_OK указывает, что stream gzip был завершен при последнем gzread.  Z_BUF_ERROR указывает, что входной файл закончился в середине stream gzip.  Обратите внимание, что gzread не возвращает -1 в случае неполного stream gzip.  Эта ошибка откладывается до вызова gzclose(), который вернет Z_BUF_ERROR, если последнее чтение gzread завершилось в середине stream gzip.  Альтернативно, gzerror можно использовать перед gzclose, чтобы обнаружить этот случай.

gzread можно использовать для чтения файла gzip на неблокирующем устройстве. Если ввод зависает и нет несжатых данных для возврата, то gzread() вернет -1, а errno будет EAGAIN или EWOULDBLOCK. Затем gzread() можно вызвать снова.

gzread возвращает количество фактически прочитанных несжатых byte, меньшее, чем len для конца файла или -1 в случае ошибки.  Если len слишком велик, чтобы поместиться в int, ничего не читается, возвращается -1, и состояние ошибки устанавливается на Z_STREAM_ERROR. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов будет сигнализировать об ошибке.

-- см. zlib.h --

**Нативный результат:** `z_size_t`.

**Форма вызова [`gzfread`](../archive.lm2#L12694):**

```lm2
archive\zlib\gzfread(input_buf input_size input_nitems input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-474)

Источник: [gzread.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L473) · [zlib.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1461) · [zlib.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1496)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a868d4771011d947"></a>
## `gzfwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `voidpc` | Несжатые исходные байты для записи через поток gzip. † |
| `size` | `z_size_t` | Размер одного передаваемого элемента в байтах. † |
| `nitems` | `z_size_t` | Число передаваемых элементов. † |
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT gzfwrite ( voidpc buf , z_size_t size , z_size_t nitems , gzFile file )
```

Сжать и записать несжатые byte len в buf в файл. gzwrite возвращает количество записанных несжатых byte или 0 в случае ошибки или если len равен 0. Если место назначения записи неблокирующее, то gzwrite() может вернуть количество записанных byte, отличное от 0 и меньшее len.

Если len не помещается в int, то возвращается 0 и ничего не записывается.

-- см. zlib.h --

**Нативный результат:** `z_size_t`.

**Форма вызова [`gzfwrite`](../archive.lm2#L12713):**

```lm2
archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-295)

Источник: [gzwrite.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L294) · [zlib.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1527) · [zlib.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1536)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_be5fc5f0501c8383"></a>
## `gzgetc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzgetc ( gzFile file )
```

Сожмите и запишите c, преобразованный в unsigned char, в файл. gzputc возвращает записанное значение или -1 в случае ошибки.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzgetc`](../archive.lm2#L12147):**

```lm2
archive\zlib\gzgetc(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-515)

Источник: [gzread.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L509) · [zlib.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1615) · [zlib.h:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1620)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_d9c28913cbc51c6e"></a>
## `gzgetc_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzgetc_ ( gzFile file )
```

обратная совместимость

**Нативный результат:** `int`.

**Форма вызова [`gzgetc_`](../archive.lm2#L12153):**

```lm2
archive\zlib\gzgetc_(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-546)

Источник: [zlib.h:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_286f3946baacb07a"></a>
## `gzgets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `buf` | `@char` | Буфер для распакованных байтов; gzgets добавляет завершающий ноль C-строки. † |
| `len` | `int` | Вместимость выходного буфера с учётом завершающего нуля. † |

**Тип результата LMX:** `@char`.

```c
ZEXTERN char * ZEXPORT gzgets ( gzFile file , char * buf , int len )
```

Сжать и записать в файл заданную string s с null terminator, исключая null terminator.

gzputs возвращает количество записанных символов или -1 в случае ошибки.
Количество записанных символов может быть меньше длины string, если место назначения записи неблокируется.

Если длина string не умещается в int, то возвращается -1 и ничего не записывается.

-- см. zlib.h --

**Нативный результат:** `char *`.

**Форма вызова [`gzgets`](../archive.lm2#L12310):**

```lm2
archive\zlib\gzgets(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-618)

Источник: [gzread.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L617) · [zlib.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1583) · [zlib.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1595)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_823ffe2616e2fc21"></a>
## `gzoffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gzoffset ( gzFile )
```

-- см. zlib.h --

**Нативный результат:** `z_off_t`.

**Форма вызова [`gzoffset`](../archive.lm2#L12094):**

```lm2
archive\zlib\gzoffset(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-494)

Источник: [gzlib.c:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L493) · [zlib.h:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029) · [gzlib.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_18ac386cd974b6da"></a>
## `gzoffset64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gzoffset64 ( gzFile )
```

-- см. zlib.h --

**Нативный результат:** `z_off64_t`.

**Форма вызова [`gzoffset64`](../archive.lm2#L12078):**

```lm2
archive\zlib\gzoffset64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-473)

Источник: [gzlib.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L472) · [zlib.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992) · [gzlib.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_17cd3a7d21342928"></a>
## `gzopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `arg2` | `const_char_ptr` | Режим открытия: чтение, запись или добавление, с необязательным уровнем либо стратегией сжатия. † |

**Тип результата LMX:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen ( const char * , const char * )
```

-- см. zlib.h --

**Нативный результат:** `gzFile`.

**Форма вызова [`gzopen`](../archive.lm2#L12038):**

```lm2
archive\zlib\gzopen(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-293)

Источник: [gzlib.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L292) · [zlib.h:2026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2026) · [gzlib.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L293)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_51bf3d064f33db40"></a>
## `gzopen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `arg2` | `const_char_ptr` | Режим открытия: чтение, запись или добавление, с необязательным уровнем либо стратегией сжатия. † |

**Тип результата LMX:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen64 ( const char * , const char * )
```

предоставить function offset bit 64, если определен _LARGEFILE64_SOURCE, и/или изменить обычные function на bit 64, если _FILE_OFFSET_BITS равно 64 (если оба значения верны, приложение получает function *64, а обычные function изменяются на 64 bit) — если они установлены в системах без поддержки больших файлов, _LFS64_LARGEFILE также должно быть истинным, за исключением родной Windows, где всегда доступны offset bit 64.

-- см. zlib.h --

**Нативный результат:** `gzFile`.

**Форма вызова [`gzopen64`](../archive.lm2#L12047):**

```lm2
archive\zlib\gzopen64(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-298)

Источник: [gzlib.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L297) · [zlib.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1981) · [zlib.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1989) · [gzlib.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L298)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_08c1d54b709ca484"></a>
## `gzopen_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_wchar_t_ptr` | Путь файла gzip в широких символах. † |
| `mode` | `const_char_ptr` | Режим открытия: чтение, запись или добавление, с необязательным уровнем либо стратегией сжатия. † |

**Тип результата LMX:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen_w ( const wchar_t * path , const char * mode )
```

-- см. zlib.h --

**Нативный результат:** `gzFile`.

**Форма вызова [`gzopen_w`](../archive.lm2#L12215):**

```lm2
archive\zlib\gzopen_w(input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-321)

Источник: [gzlib.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L319) · [zlib.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2053)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_5b87b4f410281082"></a>
## `gzprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORTVA gzprintf ( gzFile file , const char * format , ... )
```

Сжимайте и записывайте элементы данных размером size из buf в файл, дублируя интерфейс fwrite() stdio, с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

gzfwrite() возвращает количество полных записанных элементов размера size или ноль, если произошла ошибка.  Если произведение размера и нитемов переполняется, т.е. товар не помещается в z_size_t, то ничего не записывается, возвращается ноль и устанавливается состояние ошибки Z_STREAM_ERROR.

При записи одновременно читаемого файла или неблокируемого файла размером != 1 может быть записан частичный элемент без возможности узнать, какая его часть не была записана, что приведет к потере данных.  В этом случае вместо этого используйте size == 1 или gzwrite().

**Нативный результат:** `int`.

**Форма вызова `gzprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [gzwrite.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-513)

Источник: [zlib.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1538) · [zlib.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_3d5b0067bcb615e0"></a>
## `gzputc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `c` | `int` | Значение байта для записи либо возврата перед следующим чтением. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzputc ( gzFile file , int c )
```

Чтение и распаковка byte из файла в buf до тех пор, пока не будут прочитаны символы len-1, или пока символ новой string не будет прочитан и передан в buf, или пока не встретится условие конца файла. Если читаются какие-либо символы или если len равен единице, string завершается нулевым символом. Если символы не считываются из-за конца файла или len меньше единицы, то buffer остается нетронутым.

gzgets возвращает buf, который представляет собой строку с нулевым завершением, или возвращает NULL для конца файла или в случае ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет NULL, чтобы сигнализировать об ошибке.

gzgets можно использовать как для одновременно записываемого файла, так и для неблокирующего устройства, как для gzread(). Однако строки могут быть разбиты посередине, и при необходимости приложение сможет собрать их заново.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzputc`](../archive.lm2#L12262):**

```lm2
archive\zlib\gzputc(input_file input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-322)

Источник: [gzwrite.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L321) · [zlib.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1596) · [zlib.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_35d590cff62f0579"></a>
## `gzputs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `s` | `const_char_ptr` | Текст с завершающим нулём для записи без этого нулевого байта. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzputs ( gzFile file , const char * s )
```

Преобразование, форматирование, сжатие и запись argument (...) в файл под управлением строкового format, как в fprintf. gzprintf возвращает количество фактически записанных несжатых byte или отрицательный error code zlib в случае ошибки. Количество записываемых несжатых byte ограничено 8191 или на единицу меньше размера buffer, заданного gzbuffer(). Вызывающий абонент должен убедиться, что этот предел не превышен. Если оно превышено, то gzprintf() вернет ошибку (0), в которой ничего не будет записано.

В последнем случае также может произойти переполнение buffer с непредсказуемыми последствиями, что возможно только в том случае, если zlib был скомпилирован с небезопасными function sprintf() или vsprintf(), поскольку безопасные function snprintf() и vsnprintf() были недоступны. Это справедливо только для compiler C, отличного от ANSI. Возможно, zlib был создан без gzprintf(), поскольку безопасные function были недоступны, а небезопасный вариант gzprintf() был невозможен, и в этом случае gzprintf() возвращает Z_STREAM_ERROR. Все эти возможности можно определить с помощью zlibCompileFlags().

Если возвращается Z_BUF_ERROR, значит ничего не было записано из-за остановки в неблокируемом пункте назначения записи. Операцию можно повторить.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzputs`](../archive.lm2#L12231):**

```lm2
archive\zlib\gzputs(input_file input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-365)

Источник: [gzwrite.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L364) · [zlib.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1560) · [zlib.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1582)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_7dbf06d55aafa756"></a>
## `gzread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `buf` | `voidp` | Буфер для распакованных байтов; gzgets добавляет завершающий ноль C-строки. † |
| `len` | `uint` | Число несжатых байтов, запрашиваемых из потока gzip или передаваемых ему. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzread ( gzFile file , voidp buf , unsigned len )
```

Динамически обновляйте уровень сжатия и стратегию для файла. Значение этих parameter см. в описании deflateInit2. Ранее предоставленные данные сбрасываются перед применением изменений parameter.

gzsetparams возвращает Z_OK в случае успеха, Z_STREAM_ERROR, если файл не был открыт для записи, Z_ERRNO, если произошла ошибка при записи сброшенных данных, или Z_MEM_ERROR, если возникла ошибка memory allocation.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzread`](../archive.lm2#L12358):**

```lm2
archive\zlib\gzread(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-425)

Источник: [gzread.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L424) · [zlib.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1450) · [zlib.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_39d5fe2fcc1c1a22"></a>
## `gzrewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzrewind ( gzFile file )
```

ZEXTERN z_off_t ZEXPORT gzseek (файл gzFile, offset z_off_t, откуда int);

Установите начальную позицию для offset относительно того, откуда для следующего gzread или gzwrite в файле.  offset представляет собой количество byte в stream несжатых данных.  parameter откуда определяется как в lseek(2); значение SEEK_END не поддерживается.

Если файл открыт для чтения, эта function эмулируется, но может работать очень медленно.  Если файл открыт для записи, поддерживается только прямой поиск; Затем gzseek сжимает последовательность нулей до новой начальной позиции. При чтении или записи любой фактический поиск откладывается до следующей операции чтения или записи или операции закрытия при записи.

gzseek возвращает результирующее местоположение offset, измеренное в byte от начала несжатого stream, или -1 в случае ошибки, в частности, если файл открыт для записи и новая начальная позиция будет предшествовать текущей позиции, или если результирующая позиция не может быть представлена ​​в type offset. Если gzseek возвращает -1, позиция stream не изменится.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzrewind`](../archive.lm2#L12159):**

```lm2
archive\zlib\gzrewind(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-351)

Источник: [gzlib.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L350) · [zlib.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1669) · [zlib.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1692)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_87e00f770687a721"></a>
## `gzseek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `arg2` | `z_off_t` | Смещение в несжатых данных относительно основания whence. † |
| `arg3` | `int` | Основание перемещения, например SEEK_SET или SEEK_CUR, в координатах несжатых данных. † |

**Тип результата LMX:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gzseek ( gzFile , z_off_t , int )
```

-- см. zlib.h --

**Нативный результат:** `z_off_t`.

**Форма вызова [`gzseek`](../archive.lm2#L12406):**

```lm2
archive\zlib\gzseek(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-442)

Источник: [gzlib.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L441) · [zlib.h:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2027) · [gzlib.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0b19132193476a02"></a>
## `gzseek64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `arg2` | `z_off64_t` | Смещение в несжатых данных относительно основания whence. † |
| `arg3` | `int` | Основание перемещения, например SEEK_SET или SEEK_CUR, в координатах несжатых данных. † |

**Тип результата LMX:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gzseek64 ( gzFile , z_off64_t , int )
```

-- см. zlib.h --

**Нативный результат:** `z_off64_t`.

**Форма вызова [`gzseek64`](../archive.lm2#L12391):**

```lm2
archive\zlib\gzseek64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-372)

Источник: [gzlib.c:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L371) · [zlib.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1990) · [gzlib.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L372)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_f2ad655befc6e27c"></a>
## `gzsetparams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `level` | `int` | Уровень усилий сжатия, включая Z_DEFAULT_COMPRESSION; более высокий уровень обычно расширяет поиск совпадений. † |
| `strategy` | `int` | Стратегия сжатия Z_*, выбирающая поиск совпадений и способ кодирования данных. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzsetparams ( gzFile file , int level , int strategy )
```

Установите размер внутреннего buffer, используемый function этой библиотеки для размера файла. Размер buffer по умолчанию составляет 8192 byte. Эту function необходимо вызывать после gzopen() или gzdopen() и перед любыми другими вызовами, которые читают или записывают файл. Выделение буферной memory всегда откладывается до первого чтения или записи. Выделяется в три раза больший размер буферного пространства. Больший размер buffer, например, 64К или 128Кбайт, заметно увеличит скорость распаковки (чтения).

Новый размер buffer также влияет на максимальную длину gzprintf().

gzbuffer() возвращает 0 в случае успеха или -1 в случае сбоя, например, если был вызван слишком поздно.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzsetparams`](../archive.lm2#L12295):**

```lm2
archive\zlib\gzsetparams(input_file input_level input_strategy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-665)

Источник: [gzwrite.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L664) · [zlib.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1434) · [zlib.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1449)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_298564dd244a2d0a"></a>
## `gztell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gztell ( gzFile )
```

-- см. zlib.h --

**Нативный результат:** `z_off_t`.

**Форма вызова [`gztell`](../archive.lm2#L12100):**

```lm2
archive\zlib\gztell(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-465)

Источник: [gzlib.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L464) · [zlib.h:2028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2028) · [gzlib.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L465)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_d7b505a2f7facb20"></a>
## `gztell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gztell64 ( gzFile )
```

-- см. zlib.h --

**Нативный результат:** `z_off64_t`.

**Форма вызова [`gztell64`](../archive.lm2#L12084):**

```lm2
archive\zlib\gztell64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzlib.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-450)

Источник: [gzlib.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L449) · [zlib.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1991) · [gzlib.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_4ae43767855c2781"></a>
## `gzungetc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Значение байта для записи либо возврата перед следующим чтением. † |
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzungetc ( int c , gzFile file )
```

Прочитайте и распакуйте один byte из файла. gzgetc возвращает этот byte или -1 в случае конца файла или ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет -1, чтобы сигнализировать об ошибке.

Это реализовано как макрос для скорости. Таким образом, он не выполняет всю проверку, которую выполняют другие function. Т.е. он не проверяет, является ли файл NULL, а также не проверяется, был ли затерт файл structure, на который указывает, или нет.

gzgetc можно использовать для чтения файла gzip на неблокирующем устройстве. Если ввод зависает и нет несжатых данных для возврата, то gzgetc() вернет -1, а errno будет EAGAIN или EWOULDBLOCK. Затем gzread() можно вызвать снова.

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzungetc`](../archive.lm2#L12434):**

```lm2
archive\zlib\gzungetc(input_c input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzread.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-551)

Источник: [gzread.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L550) · [zlib.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1621) · [zlib.h:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1637)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a065b82e35cc92ed"></a>
## `gzvprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORTVA gzvprintf ( gzFile file , const char * format , va_list va )
```

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzvprintf`](../archive.lm2#L12246):**

```lm2
archive\zlib\gzvprintf(input_file input_format input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-420)

Источник: [gzwrite.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L419) · [zlib.h:2058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_941515acb3004feb"></a>
## `gzwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `gzFile` | Дескриптор чтения или записи файла в формате gzip. † |
| `buf` | `voidpc` | Несжатые исходные байты для записи через поток gzip. † |
| `len` | `uint` | Число несжатых байтов, запрашиваемых из потока gzip или передаваемых ему. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT gzwrite ( gzFile file , voidpc buf , unsigned len )
```

Считайте и распакуйте элементы размером до нескольких элементов из файла в buf, в противном случае действуйте так же, как это делает gzread(). Это дублирует интерфейс stdio fread() с type запроса и возврата size_t. Если библиотека определяет size_t, то z_size_t идентичен size_t. Если нет, то z_size_t — это integer type без знака, который может содержать pointer.

gzfread() возвращает количество прочитанных полных элементов размера size или ноль, если был достигнут конец файла и полный элемент не удалось прочитать, или если произошла ошибка.  Если возвращается ноль, необходимо обратиться к gzerror(), чтобы определить, произошла ли ошибка.  Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет ноль, а gzerror() сообщит об ошибке.  Если умножение размера и числа переполняется, т. е. товар не помещается в z_size_t, то ничего не считывается, возвращается ноль и устанавливается состояние ошибки Z_STREAM_ERROR.

В случае, если достигнут конец файла и в конце доступен только частичный элемент, т. е. оставшаяся длина несжатых данных не кратна размеру, тогда последний частичный элемент все равно считывается в buf и устанавливается flag конца файла.  Длина прочитанного частичного элемента не указывается, но ее можно определить по результату gztell().  Это поведение такое же, как и у реализаций fread() в обычных библиотеках. Это может привести к потере данных, если использовать размер != 1 при чтении одновременно записываемого файла или неблокирующего файла. В этом случае вместо этого используйте size == 1 или gzread().

-- см. zlib.h --

**Нативный результат:** `int`.

**Форма вызова [`gzwrite`](../archive.lm2#L12376):**

```lm2
archive\zlib\gzwrite(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [gzwrite.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-270)

Источник: [gzwrite.c:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L269) · [zlib.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1498) · [zlib.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_a554bff72fc1c357"></a>
## `inflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `flush` | `int` | Режим Z_* сброса или завершения, определяющий остановку операции и выдачу накопленных данных. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflate ( z_streamp strm , int flush )
```

ZEXTERN int ZEXPORT inflateInit(z_streamp стрм);

Инициализирует состояние внутреннего stream для распаковки.  field next_in, avail_in, zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.  В текущей версии inflate предоставленный ввод не читается и не используется.  Выделение скользящего окна будет отложено до первого вызова inflate (если распаковка не завершится при первом вызове).  Если для zalloc и zfree установлено значение Z_NULL, inflateInit , они обновляются для использования function распределения по умолчанию.  total_in, total_out, adler и msg инициализируются.

inflateInit возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_VERSION_ERROR, если версия библиотеки zlib несовместима с версией, предполагаемой вызывающей стороной, или Z_STREAM_ERROR, если parameter недопустимы, например null pointer на structure.  msg имеет значение null, если нет сообщения об ошибке.  inflateInit не выполняет распаковку.
Фактическая декомпрессия будет выполняться function inflate().  Таким образом, next_in, avail_in,
next_out,  и avail_out не используются и не изменяются.  Текущая реализация inflateInit() не обрабатывает никакой информации заголовка — она откладывается до вызова inflate().

inflate() использует конечный автомат для обработки как можно большего количества входных данных и генерации как можно большего количества выходных данных перед возвратом.  Конечный автомат структурирован примерно следующим образом:

for (;;) switch (state) {
...
case STATEn:
if (not enough input data or output space to make progress)
return;
... make progress ...
state = STATEm;
break;
...
}

поэтому, когда inflate() вызывается снова, тот же случай предпринимается снова, и если соответствующие ресурсы предоставлены, машина переходит в следующее состояние.  Макрос NEEDBITS() обычно используется для того, чтобы состояние оценивало, может ли оно продолжать работу или должно вернуться.  NEEDBITS() возвращает результат, если запрошенные bit недоступны.  Типичное использование макроса BITS
это:

NEEDBITS(n);
... do something with BITS(n) ...
DROPBITS(n);

где NEEDBITS(n) либо возвращается из function inflate(), если входных данных недостаточно для загрузки n bit в аккумулятор, либо продолжается.  BITS(n) возвращает младшие n bit аккумулятора.  По завершении DROPBITS(n) удаляет младшие n bit из аккумулятора.  INITBITS() очищает аккумулятор и устанавливает количество доступных bit в ноль.  BYTEBITS() отбрасывает ровно столько bit, сколько нужно, чтобы аккумулятор оказался на границе byte.  После BYTEBITS() и NEEDBITS(8),  BITS(8)  вернет следующий byte в stream.

NEEDBITS(n) использует PULLBYTE() для получения доступного входного byte или для возврата, если доступного ввода нет.  При декодировании кодов переменной длины PULLBYTE() напрямую используется для того, чтобы получить ровно столько byte, сколько необходимо для декодирования следующего кода, и не более того.

Некоторые состояния зацикливаются до тех пор, пока не получат достаточно входных данных, гарантируя, что сохраняется достаточно информации о состоянии, чтобы продолжить цикл с того места, где он остановился, если NEEDBITS() вернется в цикл.  Например, в случае NEEDBITS() want, need и keep должны быть частью сохраненного состояния.

**Результат:** case STATEw:
while (want < need) {
NEEDBITS(n);
keep[want++] = BITS(n);
DROPBITS(n);
}
state = STATEx;
case STATEx:

Как показано выше, если следующее состояние также является следующим случаем, то break опускается.

Состояние также может вернуться, если для завершения этого состояния недостаточно свободного места.  Эти состояния копируют сохраненные данные, записывают буквальный byte и копируют соответствующую string.

При возврате "goto inf_leave" используется для обновления общих счетчиков.
обновите проверочное значение и определите, был ли достигнут какой-либо прогресс во время этого вызова inflate(), чтобы вернуть правильный код возврата.
Прогресс определяется как изменение в strm->avail_in или strm->avail_out.
Когда окно существует, goto inf_leave обновляет его последним записанным output.  Если goto inf_leave происходит в середине распаковки и в данный момент окна нет, goto inf_leave создаст его и скопирует
вывод в окно для следующего вызова inflate().

В этой реализации parameter flush функции inflate() влияет только на код возврата (согласно zlib.h).  inflate() всегда записывает в strm->next_out как можно больше данных, учитывая доступное пространство и предоставленные входные данные — эффект описан в zlib.h файла Z_SYNC_FLUSH.  Кроме того, функция inflate() всегда откладывает выделение и копирование в скользящее окно до тех пор, пока это не станет необходимым.
обеспечивает эффект, описанный в zlib.h для Z_FINISH, когда доступен весь input stream.  Таким образом, единственное, что на самом деле делает parameter flush:
если для flush установлено значение Z_FINISH, функция inflate() не может вернуть Z_OK.  Вместо этого он вернет Z_BUF_ERROR, если он не достиг конца stream.

**Форма вызова [`inflate`](../archive.lm2#L12825):**

```lm2
archive\zlib\inflate(input_strm input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-482)

Источник: [inflate.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L400) · [zlib.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L381) · [zlib.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L405)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_57021f75b7730042"></a>
## `inflateBack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `in` | `in_func` | Обработчик, предоставляющий следующий блок сжатых входных байтов. † |
| `in_desc` | `@void_FAR` | Контекст приложения для обработчика сжатого входа. † |
| `out` | `out_func` | Обработчик, принимающий блок распакованных выходных байтов. † |
| `out_desc` | `@void_FAR` | Контекст приложения для обработчика распакованного выхода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateBack ( z_streamp strm , in_func in , void FAR * in_desc , out_func out , void FAR * out_desc )
```

strm предоставляет function распределения memory и оконный buffer при вводе, а также предоставляет информацию о неиспользуемом вводе при возврате. Для возврата Z_DATA_ERROR strm также выдаст сообщение об ошибке.

in() и out() — это function ввода и вывода обратного вызова.  Когда inflateBack() требуется дополнительная информация, она вызывает function in().  Когда inflateBack() заполняет окно выводом или когда он завершает работу с данными в окне, он вызывает out() для записи данных.  Приложение не должно изменять предоставленные входные данные до тех пор, пока in() не будет вызвана снова или inflateBack() не вернется.  Приложение не должно изменять buffer окна/вывода до тех пор, пока inflateBack() не вернет результат.

in() и out() вызываются с parameter descriptor, предоставленным в вызове inflateBack().  Этот parameter может представлять собой structure, предоставляющую информацию, необходимую для чтения или записи, а также накопленную информацию на входе и выходе, такую ​​как итоговые и контрольные значения.

in() должен возвращать ноль в случае неудачи.  out() должен возвращать ненулевое значение в случае ошибки.  Если in() или out() завершаются неудачно, inflateBack() возвращает Z_BUF_ERROR.  strm->next_in можно проверить на наличие Z_NULL, чтобы увидеть, был ли именно in() или out() причиной ошибки.  В противном случае inflateBack() возвращает Z_STREAM_END в случае успеха, Z_DATA_ERROR в случае ошибки format дефлирования или Z_MEM_ERROR, если не удалось выделить memory для состояния.
inflateBack() также может возвращать Z_STREAM_ERROR, если входные parameter неверны, т. е. strm равен Z_NULL или состояние не было инициализировано.

**Нативный результат:** `int`.

**Форма вызова [`inflateBack`](../archive.lm2#L12773):**

```lm2
archive\zlib\inflateBack(input_strm input_in input_in_desc input_out input_out_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [infback.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-191)

Источник: [infback.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L164) · [zlib.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_4a01498f10b76792"></a>
## `inflateBackEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateBackEnd ( z_streamp strm )
```

inflateBack() выполняет raw inflate с помощью одного вызова, используя интерфейс обратного вызова для ввода и вывода. Это потенциально более эффективно, чем inflate() для приложений файлового ввода-вывода, поскольку позволяет избежать копирования между выводом и скользящим окном, просто делая само окно output buffer. inflate() может работать быстрее на современных CPUs при использовании с большими buffer. inflateBack() доверяет приложению не изменять output buffer, переданный function вывода, по крайней мере, до тех пор, пока inflateBack() не вернет результат.

inflateBackInit() должен быть вызван первым, чтобы выделить внутреннее состояние и инициализировать состояние с помощью предоставленного пользователем оконного buffer.
Затем inflateBack() можно использовать несколько раз для раздувания полного, необработанного stream выкачивания при каждом вызове.  Затем вызывается inflateBackEnd() для освобождения выделенного состояния.

Необработанный stream deflate — это stream без заголовка или трейлера zlib или gzip.
Эта процедура обычно используется в утилите, которая читает файлы zip или gzip и записывает несжатые файлы.  Утилита будет декодировать заголовок и обрабатывать трейлер самостоятельно, поэтому эта процедура ожидает распаковки только необработанного stream дефляции.  Это отличается от поведения по умолчанию function inflate(), которая ожидает заголовок и трейлер zlib вокруг stream deflate.

inflateBack() использует две подпрограммы, предоставленные вызывающей стороной, которые затем вызываются inflateBack() для ввода и вывода.  inflateBack() вызывает эти процедуры до тех пор, пока не прочитает полный stream выкачивания и не выпишет все несжатые данные или пока не встретит ошибку.  parameter function и type return value определены выше в определениях type in_func и out_func.  inflateBack() вызовет in(in_desc, &buf), который должен вернуть количество byte предоставленного ввода и pointer на этот ввод в buf.  Если доступных входных данных нет, in() должна вернуть ноль (buf в этом случае игнорируется), а inflateBack() вернет ошибку buffer.  inflateBack() вызовет(out_desc, buf, len) для записи несжатых данных buf[0..len-1].
out() должен возвращать ноль в случае успеха или ненулевое значение в случае неудачи.  Если out() возвращает ненулевое значение, inflateBack() вернет ошибку.  Ни in(), ни out() не разрешено изменять содержимое окна, предоставленного inflateBackInit(), которое также является buffer, который out() использует для записи.
Длина, записанная out(), будет не более размера окна.  Любой ненулевой
объем ввода может быть предоставлен с помощью in().

Для удобства inflateBack() можно предоставить входные данные при первом вызове, установив strm->next_in и strm->avail_in.  Если этот ввод исчерпан, будет вызвана function in().  Поэтому strm->next_in необходимо инициализировать перед вызовом inflateBack().  Если strm->next_in равен Z_NULL, то для ввода будет немедленно вызвана function in().  Если strm->next_in не Z_NULL, тогда необходимо также инициализировать strm->avail_in, а затем, если strm->avail_in не равно нулю, входные данные изначально будут взяты из strm->next_in[0 ..  strm->avail_in - 1].

. parameter in_desc и out_desc function inflateBack() передаются в качестве первого parameter function in() и out() соответственно при их вызове.  Эти descriptor могут опционально использоваться для передачи любой информации, которая необходима function in() и out(), предоставленным вызывающим объектом, для выполнения своей работы.

По возвращении inflateBack() установит strm->next_in и strm->avail_in для возврата любого неиспользуемого ввода, предоставленного последним вызовом in().  return value inflateBack() могут быть Z_STREAM_END в случае успеха, Z_BUF_ERROR, если in() или out() вернули ошибку, Z_DATA_ERROR, если в stream выкачивания произошла ошибка форматирования (в этом случае parameter strm->msg установлен для указания характера ошибки) или Z_STREAM_ERROR, если stream не был правильно инициализирован.
В случае Z_BUF_ERROR ошибку ввода или вывода можно отличить с помощью strm->next_in, который будет Z_NULL только в том случае, если in() вернул ошибку.  Если strm->next_in не Z_NULL, то Z_BUF_ERROR возник из-за того, что out() вернул ненулевое значение.  (in() всегда будет вызываться перед out(), поэтому strm->next_in гарантированно будет определен, если out() возвращает ненулевое значение.) Обратите внимание, что inflateBack() не может вернуть Z_OK.

**Нативный результат:** `int`.

**Форма вызова [`inflateBackEnd`](../archive.lm2#L13388):**

```lm2
archive\zlib\inflateBackEnd(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [infback.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-572)

Источник: [zlib.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1145) · [zlib.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_9953739ba03a2b26"></a>
## `inflateBackInit_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `windowBits` | `int` | Двоичный логарифм размера предоставленного окна распаковки. † |
| `window` | `@unsigned_char_FAR` | Предоставленный буфер из 2^windowBits байтов для скользящего окна распаковки. † |
| `version` | `const_char_ptr` | Строка версии zlib вызывающей стороны для проверки совместимости ABI при инициализации. † |
| `stream_size` | `int` | Значение sizeof(z_stream) вызывающей стороны, сравниваемое с размером структуры в библиотеке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateBackInit_ ( z_streamp strm , int windowBits , unsigned char FAR * window , const char * version , int stream_size )
```

strm предоставляет function распределения memory в zalloc и zfree или Z_NULL для использования function распределения memory библиотеки.

windowBits находится в диапазоне 8..15, , а окно — это предоставляемое пользователем окно и output buffer размером 2**windowBits bytes.

**Нативный результат:** `int`.

**Форма вызова [`inflateBackInit_`](../archive.lm2#L12980):**

```lm2
archive\zlib\inflateBackInit_(input_strm input_windowBits input_window input_version input_stream_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [infback.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-25)

Источник: [infback.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L18) · [zlib.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_d23ff18223153a5e"></a>
## `inflateCodesUsed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `ulong`.

```c
ZEXTERN unsigned long ZEXPORT inflateCodesUsed ( z_streamp )
```

**Нативный результат:** `unsigned long`.

**Форма вызова [`inflateCodesUsed`](../archive.lm2#L13338):**

```lm2
archive\zlib\inflateCodesUsed(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1438)

Источник: [zlib.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049) · [inflate.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1438)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_664606b37b67bffc"></a>
## `inflateCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `source` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateCopy ( z_streamp dest , z_streamp source )
```

Пропускает недействительные сжатые данные до тех пор, пока не будет найдена возможная точка полной очистки (см. выше описание дефляции с помощью Z_FULL_FLUSH) или пока не будут пропущены все доступные входные данные. Выход не предусмотрен.

inflateSync ищет шаблон 00 00 FF FF  в сжатых данных.
Все точки полного смыва имеют этот шаблон, но не все случаи этого шаблона являются точками полного смыва.

inflateSync возвращает Z_OK, если была найдена возможная точка полного сброса, Z_BUF_ERROR, если больше не было введено никаких входных данных, Z_DATA_ERROR, если точка сброса не найдена, или Z_STREAM_ERROR, если structure stream была противоречивой.
В случае успеха приложение может сохранить текущее значение total_in, которое указывает, где были найдены действительные сжатые данные.  В случае ошибки приложение может повторно вызывать inflateSync, каждый раз предоставляя больше входных данных до успешного завершения или конца входных данных.

**Нативный результат:** `int`.

**Форма вызова [`inflateCopy`](../archive.lm2#L13361):**

```lm2
archive\zlib\inflateCopy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1346)

Источник: [zlib.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L953) · [zlib.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_2607f21c261c4951"></a>
## `inflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateEnd ( z_streamp strm )
```

inflate распаковывает как можно больше данных и останавливается, когда input buffer становится пустым или output buffer заполняется. Это может привести к некоторой задержке вывода (чтение входных данных без создания каких-либо выходных данных), за исключением случаев принудительной очистки.

Подробная семантика следующая.  inflate выполняет одно или оба следующих действия:

- Распакуйте больше входных данных, начиная с next_in, и обновите next_in и avail_in соответственно.  Если не все входные данные могут быть обработаны (поскольку в output buffer недостаточно места), то next_in и avail_in соответственно обновляются, и обработка возобновится с этого момента для следующего вызова inflate().

- Создайте больше выходных данных, начиная с next_out, и обновите next_out и avail_out соответственно.  inflate() обеспечивает максимально возможный объем вывода до тех пор, пока не закончатся входные данные или не останется места в output buffer (см. ниже о parameter сброса).

Перед вызовом inflate() приложение должно убедиться, что хотя бы одно из действий возможно, предоставив больше входных данных и/или потребляя больше выходных данных, и соответствующим образом обновив значения next_* и avail_*.  Если вызывающая функция inflate() не предоставляет как доступное входное, так и доступное выходное пространство, возможно, прогресс не будет достигнут.  Приложение может использовать несжатый вывод, когда оно хочет, например, когда output buffer полон (avail_out == 0), или после каждого вызова inflate(). Если inflate возвращает Z_OK и с нулевым значением avail_out, его необходимо вызвать снова после освобождения места в output buffer, поскольку может быть больше ожидающих вывода.

parameter сброса функции inflate() может быть Z_NO_FLUSH, Z_SYNC_FLUSH, Z_FINISH,
Z_BLOCK,  или Z_TREES.  Z_SYNC_FLUSH . Запросы, которые inflate() сбрасывают в output buffer как можно больше выходных данных.  Z_BLOCK требует, чтобы функция inflate() остановилась, если и когда она достигнет следующей границы блока deflate.  При декодировании format zlib или gzip это приведет к тому, что функция inflate() вернется сразу после заголовка и перед первым блоком.  При выполнении необработанного надувания функция inflate() продолжит обработку первого блока и вернется, когда
добирается до конца этого блока или когда у него заканчиваются данные.

Опция Z_BLOCK помогает добавлять или объединять stream дефляции.
Чтобы помочь в этом, при возврате inflate() всегда устанавливает strm->data_type в число неиспользуемых bit во входных данных, взятых из strm->next_in, плюс 64, если inflate() в данный момент декодирует последний блок в stream deflate, плюс 128, если inflate() возвращается сразу после декодирования кода конца блока или декодирование полного заголовка вплоть до первого byte stream выкачивания.  Конец блока не будет указан до тех пор, пока все несжатые данные из этого блока не будут записаны в strm->next_out.  Число неиспользуемых bit, как правило, может быть больше семи, за исключением случаев, когда установлен bit 7 в data_type, и в этом случае количество неиспользуемых bit будет меньше восьми.  data_type устанавливается, как отмечено здесь, каждый раз, когда функция inflate() возвращает значение для всех опций сброса, и поэтому может использоваться для определения количества потребляемых в данный момент входных данных в bit.

Опция Z_TREES ведет себя так же, как Z_BLOCK, но она также возвращает значение, когда достигается конец каждого заголовка блока deflate, прежде чем какие-либо фактические данные в этом блоке будут декодированы.  Это позволяет вызывающей стороне определить длину заголовка блока deflate для последующего использования при произвольном доступе внутри блока deflate.
256 добавляется к значению strm->data_type, когда функция inflate() возвращается сразу после достижения конца заголовка блока deflate.

inflate() обычно следует вызывать до тех пор, пока она не вернет Z_STREAM_END или ошибку.  Однако если вся распаковка должна выполняться за один шаг (один вызов инфляции), parameter сброса должен быть установлен на Z_FINISH.  В этом случае весь ожидающий ввод обрабатывается, а весь ожидающий вывод сбрасывается; avail_out должен быть достаточно большим, чтобы вместить все несжатые данные для завершения операции.  (Для этой цели размер несжатых данных может быть сохранен компрессором.) Использование Z_FINISH не требуется для выполнения инфляции за один шаг.  Однако его можно использовать, чтобы сообщить inflate о том, что для одного вызова inflate() можно использовать более быстрый подход.  Z_FINISH также сообщает inflate, что после завершения stream stream не поддерживает скользящее окно, что уменьшает объем memory, занимаемый inflate.  Если stream не завершается, либо из-за того, что предоставлен не весь stream, либо из-за того, что предоставлено недостаточно места для вывода, то будет выделено скользящее окно, и можно будет снова вызвать inflate(), чтобы продолжить операцию, как если бы использовался Z_NO_FLUSH.

В этой реализации функция inflate() всегда сбрасывает в output buffer как можно больше выходных данных и всегда использует более быстрый подход при первом вызове.  Таким образом, влияние параметраlush в этой реализации влияет на return value inflate(), как отмечено ниже, когда inflate() возвращается раньше, когда используется Z_BLOCK или Z_TREES, и когда inflate() избегает выделения memory для скользящего окна, когда используется Z_FINISH.

Если после этого вызова необходим предустановленный словарь (см. inflateSetDictionary ниже), inflate устанавливает strm->adler в контрольную сумму Adler-32 словаря, выбранного компрессором, и возвращает Z_NEED_DICT; в противном случае он устанавливает в strm->adler контрольную сумму Adler-32 всех полученных на данный момент выходных данных (то есть total_out byte) и возвращает Z_OK, Z_STREAM_END  или error code, как описано ниже.  В конце stream функция inflate() проверяет, что вычисленная контрольная сумма Adler-32 равна сумме, сохраненной компрессором, и возвращает Z_STREAM_END, только если контрольная сумма правильна.

inflate() может распаковывать и проверять данные дефляции, упакованные в zlib или gzip.  type заголовка определяется автоматически, если он запрошен при инициализации с помощью inflateInit2().  Любая информация, содержащаяся в gzip
заголовок не сохраняется, если не используется inflateGetHeader().  При обработке данных дефляции, упакованных в gzip, для parameter strm->adler32 устанавливается значение CRC-32  полученного на данный момент вывода.  CRC-32  проверяется по трейлеру gzip, как и несжатая длина по модулю 2^32.

inflate() возвращает Z_OK, если был достигнут некоторый прогресс (обработано больше входных данных или создано больше выходных данных), Z_STREAM_END, если достигнут конец сжатых данных и создан весь несжатый вывод, Z_NEED_DICT, если на этом этапе необходим заранее заданный словарь, Z_DATA_ERROR, если входные данные были повреждены (input stream не соответствует format zlib или неверен) проверить значение, в этом случае strm->msg указывает на string с более конкретной ошибкой), Z_STREAM_ERROR, если structure stream была противоречивой (например, next_in или next_out была Z_NULL, или состояние было случайно переписано приложением), Z_MEM_ERROR, если не хватило memory, Z_BUF_ERROR, если прогресс невозможен или в output buffer недостаточно места при использовании Z_FINISH.  Обратите внимание, что Z_BUF_ERROR не является фатальным, и inflate() можно вызвать снова с большим количеством входного и большего выходного пространства, чтобы продолжить распаковку.  Если возвращается Z_DATA_ERROR, приложение может затем вызвать inflateSync() для поиска хорошего блока сжатия, если необходимо попытаться частично восстановить данные.

**Нативный результат:** `int`.

**Форма вызова [`inflateEnd`](../archive.lm2#L13396):**

```lm2
archive\zlib\inflateEnd(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1164)

Источник: [zlib.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L406) · [zlib.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_0d3f0be93261f3f3"></a>
## `inflateGetDictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `dictionary` | `@Bytef` | Буфер для текущих байтов словаря скользящего окна. † |
| `dictLength` | `@uInt` | Принимает число байтов, находящихся в текущем словаре. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )
```

Инициализирует словарь распаковки из заданной несжатой последовательности byte. Эту function необходимо вызывать сразу после вызова inflate, если этот вызов вернул Z_NEED_DICT. Словарь, выбранный компрессором, можно определить по значению Adler-32, возвращаемому этим вызовом инфляции. Компрессор и декомпрессор должны использовать один и тот же словарь (см. deflateSetDictionary). Для необработанного расширения эту function можно вызвать в любое время для установки словаря. Если предоставленный словарь меньше окна и в окне уже есть данные, то предоставленный словарь исправит то, что там есть. Приложение должно убедиться, что предоставлен словарь, который использовался для сжатия.

inflateSetDictionary возвращает Z_OK в случае успеха, Z_STREAM_ERROR, если parameter недействителен (например, словарь Z_NULL) или состояние stream противоречиво, Z_DATA_ERROR, если данный словарь не соответствует ожидаемому (неверное значение Adler-32).  inflateSetDictionary не выполняет никакой распаковки: это будет сделано последующими вызовами inflate().

**Нативный результат:** `int`.

**Форма вызова [`inflateGetDictionary`](../archive.lm2#L13008):**

```lm2
archive\zlib\inflateGetDictionary(input_strm input_dictionary input_dictLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1176)

Источник: [zlib.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L917) · [zlib.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_05da648a2748092c"></a>
## `inflateGetHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `head` | `gz_headerp` | Запись для прочитанного заголовка gzip; её необязательные буферы принимают дополнительные данные, имя файла и комментарий. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateGetHeader ( z_streamp strm , gz_headerp head )
```

Эта function возвращает два значения: одно в младших bit 16 return value, а другое в оставшихся старших bit, полученных путем сдвига return value вниз по bit 16. Если верхнее значение — -1, а нижнее — ноль, то inflate() в данный момент декодирует информацию за пределами блока. Если верхнее значение равно -1, а нижнее значение не равно нулю, то inflate находится в середине сохраненного блока, при этом нижнее значение равно количеству byte из входных данных, оставшихся для копирования. Если верхнее значение не -1, то это количество bit назад от текущей позиции bit на входе кода (литерала или пары длина/расстояние), обрабатываемого в данный момент. В этом случае нижнее значение — это количество byte, уже отправленных для этого кода.

Код обрабатывается, если inflate ожидает дополнительных входных данных для завершения декодирования кода или если он завершил декодирование, но ожидает большего выходного пространства для записи литерала или сопоставления данных.

inflateMark() используется для обозначения мест во входных данных для произвольного доступа, которые могут находиться в битовых позициях, а также для обозначения тех случаев, когда выходные данные кода могут пересекать границы блоков произвольного доступа.  Текущее местоположение во input stream можно определить из avail_in и data_type, как указано в описании parameter сброса Z_BLOCK для инфляции.

inflateMark возвращает значение, указанное выше, или -65536, если предоставленное состояние исходного stream было противоречивым.

**Нативный результат:** `int`.

**Форма вызова [`inflateGetHeader`](../archive.lm2#L12753):**

```lm2
archive\zlib\inflateGetHeader(input_strm input_head)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1229)

Источник: [zlib.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1046) · [zlib.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_16a6e3d99ab36f24"></a>
## `inflateInit2_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `windowBits` | `int` | Ограничение размера окна и режим принятия оболочек zlib/gzip/raw при распаковке. † |
| `version` | `const_char_ptr` | Строка версии zlib вызывающей стороны для проверки совместимости ABI при инициализации. † |
| `stream_size` | `int` | Значение sizeof(z_stream) вызывающей стороны, сравниваемое с размером структуры в библиотеке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateInit2_ ( z_streamp strm , int windowBits , const char * version , int stream_size )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateInit2_`](../archive.lm2#L12871):**

```lm2
archive\zlib\inflateInit2_(input_strm input_windowBits input_version input_stream_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-181)

Источник: [zlib.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_621ee93a0b2addcd"></a>
## `inflateInit_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `version` | `const_char_ptr` | Строка версии zlib вызывающей стороны для проверки совместимости ABI при инициализации. † |
| `stream_size` | `int` | Значение sizeof(z_stream) вызывающей стороны, сравниваемое с размером структуры в библиотеке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateInit_ ( z_streamp strm , const char * version , int stream_size )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateInit_`](../archive.lm2#L12727):**

```lm2
archive\zlib\inflateInit_(input_strm input_version input_stream_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-222)

Источник: [zlib.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b68b4064ff145a96"></a>
## `inflateMark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `long`.

```c
ZEXTERN long ZEXPORT inflateMark ( z_streamp strm )
```

Эта function вставляет bit во input stream инфляции. Цель состоит в том, чтобы использовать inflatePrime(), чтобы начать раздувание с битовой позиции в середине byte. Предоставленные bit будут использоваться до использования любых byte из next_in. Эту function следует использовать с необработанным выполнением инфляции перед первым вызовом function inflate(), после inflateInit2() или inflateReset(). Его также можно использовать после того, как возврат inflate() указывает на конец блока или заголовка deflate при использовании Z_BLOCK. bit должны быть меньше или равны 16, и что многие из младших bit значения будут вставлены во входные данные. Остальные bit значения могут быть ненулевыми и будут игнорироваться.

Если значение bit отрицательное, то битовый buffer input stream очищается.  Затем inflatePrime() можно вызвать снова, чтобы поместить bit в buffer.  Это используется для очистки оставшихся bit после подачи описания блока перед подачей расширенных кодов.

inflatePrime возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым или если bit выходят за пределы диапазона.  Если inflate находился в середине обработки заголовка, концевика или длины сохраненного блока, то в битовом buffer может быть только восемь bit.
В этом случае bit > 8 считаются выходящими за пределы диапазона.  Однако при использовании, как описано выше, в buffer всегда будут доступны bit 16 для вставки.  Как отмечено в документации выше, inflate записывает количество bit в битовом buffer при возврате в data_type. 32 minus, то есть количество bit, доступных для вставки.  inflatePrime не обновляет data_type новым количеством bit в buffer.

**Нативный результат:** `long`.

**Форма вызова [`inflateMark`](../archive.lm2#L13424):**

```lm2
archive\zlib\inflateMark(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1427)

Источник: [zlib.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1017) · [zlib.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_cf96981af11e46b2"></a>
## `inflatePrime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `bits` | `int` | Число младших битов value для добавления перед сжатым входом; отрицательное значение очищает битовый буфер. † |
| `value` | `int` | Целое число, запрошенные младшие биты которого вставляются в битовый буфер потока. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflatePrime ( z_streamp strm , int bits , int value )
```

Эта function аналогична inflateReset, но она также позволяет изменять запросы на перенос и размер окна. parameter windowBits интерпретируется так же, как и для inflateInit2. Если размер окна изменен, то memory, выделенная для окна, освобождается, и при необходимости окно будет перераспределено с помощью function inflate().

inflateReset2 возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL) или если parameter windowBits недействителен.

**Нативный результат:** `int`.

**Форма вызова [`inflatePrime`](../archive.lm2#L12898):**

```lm2
archive\zlib\inflatePrime(input_strm input_bits input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-227)

Источник: [zlib.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1002) · [zlib.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b378aa4274160a42"></a>
## `inflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateReset ( z_streamp strm )
```

Устанавливает stream назначения как полную копию исходного stream.

Эта function может быть полезна при случайном доступе к большому stream.  Первый проход через stream может периодически записывать состояние инфляции, что позволяет перезапустить инфляцию в тех точках при случайном доступе к stream.

inflateCopy возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc был Z_NULL).  msg остается неизменным как в источнике, так и в пункте назначения.  Если inflateCopy завершается с ошибкой и dest не Z_NULL, тогда dest->state устанавливается в Z_NULL, а dest в противном случае не изменяется, так что inflateEnd(dest) можно вызывать безопасно, хотя dest не является пригодным для использования stream.

**Нативный результат:** `int`.

**Форма вызова [`inflateReset`](../archive.lm2#L13402):**

```lm2
archive\zlib\inflateReset(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-125)

Источник: [zlib.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L973) · [zlib.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_b46cc13a6d16ac72"></a>
## `inflateReset2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `windowBits` | `int` | Ограничение размера окна и режим принятия оболочек zlib/gzip/raw при распаковке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateReset2 ( z_streamp strm , int windowBits )
```

Эта function эквивалентна inflateEnd, за которым следует inflateInit, но не освобождает и не перераспределяет внутреннее состояние декомпрессии. stream сохранит атрибуты, которые могли быть установлены inflateInit2. total_in, total_out, adler, и инициализируются сообщения.

inflateReset возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL).

**Нативный результат:** `int`.

**Форма вызова [`inflateReset2`](../archive.lm2#L12839):**

```lm2
archive\zlib\inflateReset2(input_strm input_windowBits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-144)

Источник: [zlib.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L990) · [zlib.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_8e2859bd4f74975b"></a>
## `inflateResetKeep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateResetKeep ( z_streamp )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateResetKeep`](../archive.lm2#L13320):**

```lm2
archive\zlib\inflateResetKeep(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-100)

Источник: [zlib.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050) · [inflate.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_145ab89df2254791"></a>
## `inflateSetDictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `dictionary` | `@const_Bytef` | Байты предварительного словаря для инициализации истории сжатия или распаковки. † |
| `dictLength` | `uInt` | Число байтов предварительного словаря. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )
```

ZEXTERN int ZEXPORT inflateInit2(z_streamp стрм, int windowBits);

Это еще одна версия inflateInit с дополнительным parameter.  field next_in, avail_in, zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.

parameter windowBits представляет собой логарифм по основанию два от максимального размера окна (размера buffer истории).  Для этой версии библиотеки оно должно находиться в диапазоне 8..15 .  Значением по умолчанию является 15, если вместо него используется inflateInit.  windowBits должен быть больше или равен значению windowBits, предоставленному deflateInit2() во время сжатия, или он должен быть равен 15, если deflateInit2() не использовался.  Если в качестве входных данных указан сжатый stream с большим размером окна, функция inflate() может вернуть значение Z_DATA_ERROR.

windowBits , которое также может быть нулевым, чтобы запросить использование размера окна в заголовке zlib сжатого stream.

windowBits также может быть -8..-15  для необработанного надувания.  В данном случае -windowBits определяет размер окна.  Затем inflate() будет обрабатывать необработанные данные выкачивания, не ища заголовок zlib или gzip, не генерируя проверочное значение и не ища каких-либо проверочных значений для сравнения в конце stream.  Это предназначено для использования с другими format, использующими format сжатых данных deflate, например zip.  Эти format предоставляют свои собственные проверочные значения.  Если пользовательский format разрабатывается с использованием необработанного format дефляции для сжатых данных, рекомендуется применять к несжатым данным проверочное значение, например Adler-32 или CRC-32 , как это делается в format zlib, gzip и zip.  Для большинства приложений format zlib следует использовать как есть.  Обратите внимание, что приведенные выше комментарии об использовании deflateInit2() относятся к величине windowBits.

windowBits , которая также может быть больше, чем 15 для дополнительного декодирования gzip.  Добавьте 32 к windowBits, чтобы включить декодирование zlib и gzip с автоматическим определением заголовков, или добавьте 16, чтобы декодировать только format gzip (format zlib
верните Z_DATA_ERROR).  Если декодируется stream gzip, strm->adler — это CRC-32  вместо Adler-32.  В отличие от утилиты Gunzip и gzread() (см. ниже), inflate() *не* автоматически декодирует объединенные элементы gzip.
inflate() вернет Z_STREAM_END в конце элемента gzip.  Состояние необходимо будет сбросить, чтобы продолжить декодирование последующего элемента gzip.  Это необходимо* сделать, если после элемента gzip имеется больше данных, чтобы распаковка соответствовала стандарту gzip (RFC 1952).

inflateInit2  возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_VERSION_ERROR, если версия библиотеки zlib несовместима с версией, предполагаемой вызывающим объектом, или Z_STREAM_ERROR, если parameter недействительны, например, null pointer на structure. msg устанавливается в значение null, если нет сообщения об ошибке. inflateInit2 не выполняет никакой распаковки, за исключением возможного чтения заголовка zlib, если он присутствует: фактическая распаковка будет выполняться с помощью функции inflate() (поэтому next_in и avail_in могут быть изменены, но next_out и avail_out не используются и не изменяются.) Текущая реализация inflateInit2() не обрабатывает никакой информации заголовка — она откладывается до вызова inflate().

**Нативный результат:** `int`.

**Форма вызова [`inflateSetDictionary`](../archive.lm2#L13032):**

```lm2
archive\zlib\inflateSetDictionary(input_strm input_dictionary input_dictLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1196)

Источник: [zlib.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L860) · [zlib.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_ee375976dbb4d324"></a>
## `inflateSync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strm` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateSync ( z_streamp strm )
```

Возвращает скользящий словарь, поддерживаемый функцией инфляции. dictLength установлено на количество byte в словаре, и это количество byte копируется в словарь. словарь должен иметь достаточно места, где byte 32768 всегда достаточно. Если inflateGetDictionary() вызывается со словарем, равным Z_NULL, то возвращается только длина словаря и ничего не копируется. Аналогично, если dictLength равен Z_NULL, то он не установлен.

inflateGetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream противоречиво.

**Нативный результат:** `int`.

**Форма вызова [`inflateSync`](../archive.lm2#L13411):**

```lm2
archive\zlib\inflateSync(input_strm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1274)

Источник: [zlib.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L940) · [zlib.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_3278cf11cf1a5cda"></a>
## `inflateSyncPoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateSyncPoint ( z_streamp )
```

Возвращает true, если function inflate в данный момент находится в конце блока, сгенерированного Z_SYNC_FLUSH или Z_FULL_FLUSH. Эта function используется одной реализацией PPP для обеспечения дополнительной проверки безопасности. PPP использует Z_SYNC_FLUSH, но удаляет byte длины результирующего пустого сохраненного блока. При распаковке PPP проверяет, что в конце входного packet inflate ожидает byte этой длины.

**Нативный результат:** `int`.

**Форма вызова [`inflateSyncPoint`](../archive.lm2#L13329):**

```lm2
archive\zlib\inflateSyncPoint(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1338)

Источник: [inflate.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1330) · [zlib.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045) · [inflate.c:1338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_9bb0967a4b8064e8"></a>
## `inflateUndermine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `arg2` | `int` | Запрашивает принятие недопустимо далёких совпадений; действует только в сборке с INFLATE_ALLOW_INVALID_DISTANCE_TOOFAR_ARRR. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateUndermine ( z_streamp , int )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateUndermine`](../archive.lm2#L12785):**

```lm2
archive\zlib\inflateUndermine(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1396)

Источник: [zlib.h:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047) · [inflate.c:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1396)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_473ff69ba9e1e63f"></a>
## `inflateValidate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `z_streamp` | Поток сжатия или распаковки zlib и текущее состояние ввода-вывода. † |
| `arg2` | `int` | Включить или отключить проверку контрольной суммы оболочки при распаковке. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT inflateValidate ( z_streamp , int )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateValidate`](../archive.lm2#L12791):**

```lm2
archive\zlib\inflateValidate(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inflate.c:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1411)

Источник: [zlib.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048) · [inflate.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_1b2367fd3fbb099e"></a>
## `uncompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@uLongf` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `uLong` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT uncompress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )
```

compressBound() возвращает верхнюю границу сжатого размера после сжатия() или compress2() для byte sourceLen. Он будет использоваться перед вызовом compress() или compress2() для выделения buffer назначения.

**Нативный результат:** `int`.

**Форма вызова [`uncompress`](../archive.lm2#L12483):**

```lm2
archive\zlib\uncompress(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uncompr.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-97)

Источник: [zlib.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1313) · [zlib.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1319)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_fd975ff62d3200b7"></a>
## `uncompress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@uLongf` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `@uLong` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT uncompress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong * sourceLen )
```

Распаковывает исходный buffer в целевой buffer. sourceLen — длина исходного buffer в byte. При вводе *destLen — это общий размер целевого buffer, который должен быть достаточно большим, чтобы вместить все несжатые данные. (Размер несжатых данных должен быть предварительно сохранен компрессором и передан в распаковщик каким-либо механизмом, выходящим за рамки этой библиотеки сжатия.) При выходе *destLen — это фактический размер несжатых данных.

uncompress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, или Z_DATA_ERROR, если входные данные повреждены или неполны.  В случае, когда места недостаточно, uncompress() заполнит output buffer несжатыми данными до этого момента.

**Нативный результат:** `int`.

**Форма вызова [`uncompress2`](../archive.lm2#L12453):**

```lm2
archive\zlib\uncompress2(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uncompr.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-83)

Источник: [zlib.h:1323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1323) · [zlib.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1339)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_20877c6265cc66a2"></a>
## `uncompress2_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@z_size_t` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `@z_size_t` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT uncompress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t * sourceLen )
```

======================================================================== Распаковывает исходный buffer в целевой buffer. *sourceLen — длина исходного buffer в byte. При вводе *destLen — это общий размер целевого buffer, который должен быть достаточно большим, чтобы вместить все несжатые данные. (Размер несжатых данных должен быть предварительно сохранен компрессором и передан в распаковщик каким-либо механизмом, выходящим за рамки этой библиотеки сжатия.) При выходе destLen — это размер распакованных данных, а *sourceLen — количество использованных исходных byte. При возврате source + *sourceLen указывает на первый неиспользуемый входной byte.

uncompress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, или Z_DATA_ERROR, если входные данные были повреждены, в том числе, если входные данные представляют собой неполный stream zlib.

Версии function _z принимают argument длины size_t.

**Нативный результат:** `int`.

**Форма вызова [`uncompress2_z`](../archive.lm2#L12525):**

```lm2
archive\zlib\uncompress2_z(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uncompr.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-29)

Источник: [uncompr.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/uncompr.c#L11) · [zlib.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1341)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_dbaa616433522d1d"></a>
## `uncompress_z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Bytef` | Целевое хранилище результата операции. † |
| `destLen` | `@z_size_t` | Длина или размер данных, на которые ссылается `dest`. † |
| `source` | `@const_Bytef` | Исходные данные операции. † |
| `sourceLen` | `z_size_t` | Длина или размер данных, на которые ссылается `source`. † |

**Тип результата LMX:** `int`.

```c
ZEXTERN int ZEXPORT uncompress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )
```

**Нативный результат:** `int`.

**Форма вызова [`uncompress_z`](../archive.lm2#L12549):**

```lm2
archive\zlib\uncompress_z(input_dest input_destLen input_source input_sourceLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uncompr.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-92)

Источник: [zlib.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1321)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_8b91dc377e55149b"></a>
## `zError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Код ошибки zlib для преобразования в диагностическую строку. † |

**Тип результата LMX:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT zError ( int )
```

недокументированные function (не являются частью zlib API)

экспортируется, чтобы обеспечить преобразование error code в string для compress() и uncompress().

**Нативный результат:** `const char *`.

**Форма вызова [`zError`](../archive.lm2#L12202):**

```lm2
archive\zlib\zError(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zutil.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-139)

Источник: [zutil.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L136) · [zlib.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2043) · [zlib.h:2044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2044) · [zutil.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L139)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_348355c35ddef6e6"></a>
## `zlibCompileFlags`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uLong`.

```c
ZEXTERN uLong ZEXPORT zlibCompileFlags ( void )
```

Вся memory, выделенная inflateBackInit(), освобождается.

inflateBackEnd() возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream было противоречивым.

**Нативный результат:** `uLong`.

**Форма вызова [`zlibCompileFlags`](../archive.lm2#L13125):**

```lm2
archive\zlib\zlibCompileFlags()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [zutil.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-31)

Источник: [zlib.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1213) · [zlib.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)


<a id="method-capi_c55900f765c0a145"></a>
## `zlibVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT zlibVersion ( void )
```

основные function

**Нативный результат:** `const char *`.

**Форма вызова [`zlibVersion`](../archive.lm2#L13106):**

```lm2
archive\zlib\zlibVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [zutil.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-27)

Источник: [zlib.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L222) · [zlib.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)
