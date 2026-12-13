# graphics:lodepng — справка по методам

Закреплённая версия исходников: `7b2893e35891`. Лицензия: zlib.

<a id="example"></a>
## Пример на LMX · `lodepng_get_bpp`

Подготовим режим RGBA с глубиной 8 бит на каждый из четырёх каналов цвета и прозрачности.

```lm2
PixelBits:
    const: @image\lodepng\LodePNGColorMode: colorMode
    return: uint
    run:
        return: image\lodepng\lodepng_get_bpp(colorMode)
```

Один пиксель требует 32 бита. Это четыре байта данных до сжатия.

[`lodepng_get_bpp`](#method-capi_40c443e47b01356f)

## Практические примеры

- [Прочитать серый PNG как RGBA](#scenario-png-gray-to-rgba)
- [Сохранить цвет и прозрачность в PNG](#scenario-png-rgba-roundtrip)

## Примеры вызовов

[`lodepng_chunk_length`](#worked-capi_e2c04f972e478c6c) · [`lodepng_clear_exif`](#worked-capi_8e2df04a927711c7) · [`lodepng_error_text`](#worked-capi_239ae9440e2ecd14) · [`lodepng_huffman_code_lengths`](#worked-capi_2b3eeeea8f4cc6d0)

[`lodepng_is_greyscale_type`](#worked-capi_d1be6f62220fd214)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_26d5e7736706b048"></a>
## `lodepng_add_itext`

отодвинуть тексты 4 чанка 1 сразу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `key` | `const: @char` | Ключевое слово текстовой записи метаданных. † |
| `langtag` | `const: @char` | Языковая метка международной текстовой записи. † |
| `transkey` | `const: @char` | Переведённое ключевое слово международной текстовой записи. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_add_itext ( LodePNGInfo * info , const char * key , const char * langtag , const char * transkey , const char * str )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_add_itext`](../image.lm2#L70893):**

```lm2
image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3293)

Источник: [lodepng.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:70882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70882) · [lodepng.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:70882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70882)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:783 (lodepng: lodepng_add_itext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:70882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70882)


<a id="method-capi_8bb31ea405765036"></a>
## `lodepng_add_text`

отодвинуть оба текста одновременно

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `key` | `const: @char` | Ключевое слово текстовой записи метаданных. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_add_text ( LodePNGInfo * info , const char * key , const char * str )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_add_text`](../image.lm2#L70877):**

```lm2
image\lodepng\lodepng_add_text(input_info input_key input_str)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3215)

Источник: [lodepng.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:70868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70868) · [lodepng.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:70868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70868)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:780 (lodepng: lodepng_add_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:70868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70868)


<a id="method-capi_c16e3d5f567de123"></a>
## `lodepng_can_have_alpha`

Проверьте, указывает ли данная информация о цвете на возможность наличия непрозрачных пикселей в изображении PNG. Возвращает true, если изображение может иметь полупрозрачные или невидимые пиксели (оно все равно будет непрозрачным, если такие пиксели не используются). Возвращает false, если изображение может иметь только непрозрачные пиксели. Более подробно, он возвращает true только в том случае, если это type цвета с альфа-каналом или палитра с непрозрачными значениями, или если "key_defined" имеет значение true.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_can_have_alpha ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_can_have_alpha`](../image.lm2#L71504):**

```lm2
image\lodepng\lodepng_can_have_alpha(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3079)

Источник: [lodepng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:460 (lodepng: lodepng_can_have_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_20d0bd0545563b5b"></a>
## `lodepng_chunk_ancillary`

0: это один из критических type блоков, 1: это вспомогательный блок (см. стандарт PNG).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_ancillary ( const unsigned char * chunk )
```

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_ancillary`](../image.lm2#L70659):**

```lm2
image\lodepng\lodepng_chunk_ancillary(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2755)

Источник: [lodepng.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1057) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1058 (lodepng: lodepng_chunk_ancillary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)


<a id="method-capi_95c30cd6def3ade7"></a>
## `lodepng_chunk_append`

Добавляет фрагмент к данным на выходе. Данный чанк уже должен иметь заголовок чанка. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной буфер PNG, дополняемый новым блоком. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_append ( unsigned char * * out , size_t * outsize , const unsigned char * chunk )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_append`](../image.lm2#L71003):**

```lm2
image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2842)

Источник: [lodepng.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:70992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70992) · [lodepng.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:70992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70992) · [lodepng.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:70992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70992)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1099 (lodepng: lodepng_chunk_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:70992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70992)


<a id="method-capi_857fc7f65c859625"></a>
## `lodepng_chunk_check_crc`

возвращает 0, если crc правильный, 1, если он неправильный (0 для OK, как обычно!)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_check_crc ( const unsigned char * chunk )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_check_crc`](../image.lm2#L70681):**

```lm2
image\lodepng\lodepng_chunk_check_crc(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2781)

Источник: [lodepng.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1070) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675) · [lodepng.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675) · [lodepng.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1071 (lodepng: lodepng_chunk_check_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675)


<a id="method-capi_4e58c8b740030ae3"></a>
## `lodepng_chunk_create`

Добавляет новый фрагмент в out. Добавляемый фрагмент задается путем отдельного указания его длины, type и данных. type представляет собой буквенную string 4. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной буфер PNG, дополняемый новым блоком. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `length` | `size_t` | Количество байтов данных блока. † |
| `type` | `const: @char` | Четырёхсимвольный идентификатор типа блока PNG. † |
| `data` | `const: @uchar` | Байты данных создаваемого блока. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_create ( unsigned char * * out , size_t * outsize , size_t length , const char * type , const unsigned char * data )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_create`](../image.lm2#L71161):**

```lm2
image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2905)

Источник: [lodepng.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1101) · [Адаптер LMX: image.lm2:71145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71145) · [lodepng.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:71145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71145) · [lodepng.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:71145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1107 (lodepng: lodepng_chunk_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:71145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71145)


<a id="method-capi_19309b1e0b661c57"></a>
## `lodepng_chunk_data`

получить pointer на данные фрагмента, где входные данные указывают на заголовок фрагмента

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_data ( unsigned char * chunk )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_data`](../image.lm2#L71553):**

```lm2
image\lodepng\lodepng_chunk_data(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2773)

Источник: [lodepng.h:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1066) · [Адаптер LMX: image.lm2:71547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71547) · [lodepng.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:71547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71547) · [lodepng.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:71547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1067 (lodepng: lodepng_chunk_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:71547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71547)


<a id="method-capi_3a4f49f323c571e5"></a>
## `lodepng_chunk_data_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_data_const ( const unsigned char * chunk )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_data_const`](../image.lm2#L70639):**

```lm2
image\lodepng\lodepng_chunk_data_const(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2777)

Источник: [lodepng.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:70634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70634) · [lodepng.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:70634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1068 (lodepng: lodepng_chunk_data_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:70634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70634)


<a id="method-capi_856195355132512f"></a>
## `lodepng_chunk_find`

Находит первый чанк заданного type в диапазоне [chunk, end) или возвращает NULL, если не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `@uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |
| `type` | `const: @[]char` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_find ( unsigned char * chunk , unsigned char * end , const char type [ 5 ] )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_find`](../image.lm2#L71318):**

```lm2
image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2826)

Источник: [lodepng.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1090) · [Адаптер LMX: image.lm2:71309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71309) · [lodepng.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:71309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71309) · [lodepng.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:71309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71309)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1091 (lodepng: lodepng_chunk_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:71309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71309)


<a id="method-capi_837546cb5e998ca2"></a>
## `lodepng_chunk_find_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `const: @uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |
| `type` | `const: @[]char` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_find_const ( const unsigned char * chunk , const unsigned char * end , const char type [ 5 ] )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_find_const`](../image.lm2#L70785):**

```lm2
image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2834)

Источник: [lodepng.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777) · [lodepng.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1092 (lodepng: lodepng_chunk_find_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)


<a id="method-capi_b62d3d83e03e107f"></a>
## `lodepng_chunk_generate_crc`

генерирует правильный CRC из данных и помещает его в последние byte 4 чанка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |

```c
void lodepng_chunk_generate_crc ( unsigned char * chunk )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_chunk_generate_crc`](../image.lm2#L71576):**

```lm2
image\lodepng\lodepng_chunk_generate_crc(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2790)

Источник: [lodepng.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1073) · [Адаптер LMX: image.lm2:71571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71571) · [lodepng.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [Адаптер LMX: image.lm2:71571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71571) · [lodepng.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [Адаптер LMX: image.lm2:71571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71571)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1074 (lodepng: lodepng_chunk_generate_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [Адаптер LMX: image.lm2:71571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71571)


<a id="method-capi_e2c04f972e478c6c"></a>
## `lodepng_chunk_length`

Получает длину данных фрагмента. Общая длина чанка на 12 byte больше. Для чтения должно быть не менее 4 byte. Если значение результата слишком велико, возможно, это поврежденные данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_length ( const unsigned char * chunk )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_length`](../image.lm2#L70688):**

```lm2
image\lodepng\lodepng_chunk_length(input_chunk)
```

<a id="worked-capi_e2c04f972e478c6c"></a>
**Пример на LMX · `lodepng_chunk_length`**

Сравним результат `lodepng_chunk_length` с порогом 16, включая саму границу.

```lm2
uint: measured := image\lodepng\lodepng_chunk_length(chunk)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C в исходном .cpp:** [lodepng.cpp:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2728)

Источник: [lodepng.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1044) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675) · [lodepng.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675) · [lodepng.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1049 (lodepng: lodepng_chunk_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [Адаптер LMX: image.lm2:70675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70675)


<a id="method-capi_96866e22aa5c2733"></a>
## `lodepng_chunk_next`

Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `@uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_next ( unsigned char * chunk , unsigned char * end )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_next`](../image.lm2#L71567):**

```lm2
image\lodepng\lodepng_chunk_next(input_chunk input_end)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG. Ввод должен находиться в начале фрагмента (результат предыдущего вызова lodepng_chunk_next или 8-го byte файла PNG, в котором всегда есть первый фрагмент) или, альтернативно, может указывать на первый byte файла PNG (который является не фрагментом, а магическим заголовком, function затем пропустит его и вернет первый реальный фрагмент). Выводит pointer на начало следующего фрагмента или на конец файла или за его пределами, если после этого фрагмента больше нет или, возможно, если фрагмент поврежден. Запустите этот процесс с 8-го byte файла PNG. В неповрежденном файле PNG последний фрагмент должен иметь имя "IEND".

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2796)

Источник: [lodepng.h:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1076) · [Адаптер LMX: image.lm2:71557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71557) · [lodepng.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:71557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71557) · [lodepng.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:71557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71557)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1087 (lodepng: lodepng_chunk_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:71557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71557)


<a id="method-capi_e0aa9647e31e651e"></a>
## `lodepng_chunk_next_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `const: @uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |

**Тип результата LMX:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_next_const ( const unsigned char * chunk , const unsigned char * end )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_next_const`](../image.lm2#L70649):**

```lm2
image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2811)

Источник: [lodepng.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:70643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70643) · [lodepng.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:70643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70643)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1088 (lodepng: lodepng_chunk_next_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:70643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70643)


<a id="method-capi_76cbdbdd9beda4de"></a>
## `lodepng_chunk_private`

0: общедоступный, 1: частный (см. стандарт PNG)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_private ( const unsigned char * chunk )
```

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_private`](../image.lm2#L70665):**

```lm2
image\lodepng\lodepng_chunk_private(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2759)

Источник: [lodepng.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1060) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1061 (lodepng: lodepng_chunk_private)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)


<a id="method-capi_2ea9e4e2560964af"></a>
## `lodepng_chunk_safetocopy`

0: копировать чанк небезопасно, 1: копировать чанк безопасно (см. стандарт PNG).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_safetocopy ( const unsigned char * chunk )
```

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_safetocopy`](../image.lm2#L70671):**

```lm2
image\lodepng\lodepng_chunk_safetocopy(input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2769)

Источник: [lodepng.h:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1063) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653) · [lodepng.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1064 (lodepng: lodepng_chunk_safetocopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [Адаптер LMX: image.lm2:70653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70653)


<a id="method-capi_c2c4ffb24c61c247"></a>
## `lodepng_chunk_type`

помещает type byte 4 в string, завершающуюся нулем

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `@[]char` | Память результата для четырёхсимвольного типа блока PNG и завершающего нуля. † |
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |

```c
void lodepng_chunk_type ( char type [ 5 ] , const unsigned char * chunk )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_chunk_type`](../image.lm2#L70713):**

```lm2
image\lodepng\lodepng_chunk_type(input_type input_chunk)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2732)

Источник: [lodepng.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1051) · [Адаптер LMX: image.lm2:70706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70706) · [lodepng.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:70706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70706) · [lodepng.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:70706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70706)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1052 (lodepng: lodepng_chunk_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:70706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70706)


<a id="method-capi_ebfc725fa75d230c"></a>
## `lodepng_chunk_type_equals`

проверьте, является ли type заданным type

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const: @uchar` | Блок PNG, начинающийся с поля длины. † |
| `type` | `const: @char` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_type_equals ( const unsigned char * chunk , const char * type )
```

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_type_equals`](../image.lm2#L70772):**

```lm2
image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2738)

Источник: [lodepng.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1054) · [Адаптер LMX: image.lm2:70764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70764) · [lodepng.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:70764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70764) · [lodepng.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:70764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70764)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1055 (lodepng: lodepng_chunk_type_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:70764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70764)


<a id="method-capi_8e2df04a927711c7"></a>
## `lodepng_clear_exif`

используйте это, чтобы снова очистить метаданные exif после того, как вы их заполнили

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_exif ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_exif`](../image.lm2#L71444):**

```lm2
image\lodepng\lodepng_clear_exif(input_info)
```

<a id="worked-capi_8e2df04a927711c7"></a>
**Пример на LMX · `lodepng_clear_exif`**

Вызовем `lodepng_clear_exif` только при изменении настроек.

```lm2
if: settingsChanged
    image\lodepng\lodepng_clear_exif(info)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C в исходном .cpp:** [lodepng.cpp:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3351)

Источник: [lodepng.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:793 (lodepng: lodepng_clear_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_d39ce62e93cd2cf2"></a>
## `lodepng_clear_icc`

используйте это, чтобы снова очистить профиль после его заполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_icc ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_icc`](../image.lm2#L71450):**

```lm2
image\lodepng\lodepng_clear_icc(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3326)

Источник: [lodepng.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:789 (lodepng: lodepng_clear_icc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_750251b9d3ca687d"></a>
## `lodepng_clear_itext`

используйте это, чтобы снова очистить itexts после того, как вы их заполнили

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_itext ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_itext`](../image.lm2#L71456):**

```lm2
image\lodepng\lodepng_clear_itext(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3263)

Источник: [lodepng.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:785 (lodepng: lodepng_clear_itext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_a4bb3a5e32ae5d04"></a>
## `lodepng_clear_text`

используйте это, чтобы снова очистить тексты после их заполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_text ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_text`](../image.lm2#L71462):**

```lm2
image\lodepng\lodepng_clear_text(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3219)

Источник: [lodepng.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:781 (lodepng: lodepng_clear_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_fc57ef08b0f98dba"></a>
## `lodepng_color_mode_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_color_mode_cleanup ( LodePNGColorMode * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_mode_cleanup`](../image.lm2#L71378):**

```lm2
image\lodepng\lodepng_color_mode_cleanup(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2979)

Источник: [lodepng.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374) · [lodepng.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:428 (lodepng: lodepng_color_mode_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)


<a id="method-capi_18d4416629671d8e"></a>
## `lodepng_color_mode_copy`

return value — это error code (0 означает отсутствие ошибки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGColorMode` | Целевое хранилище результата операции. † |
| `source` | `const: @LodePNGColorMode` | Исходные данные операции. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_color_mode_copy ( LodePNGColorMode * dest , const LodePNGColorMode * source )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_color_mode_copy`](../image.lm2#L70828):**

```lm2
image\lodepng\lodepng_color_mode_copy(input_dest input_source)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2983)

Источник: [lodepng.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:70820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70820) · [lodepng.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:70820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70820)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:430 (lodepng: lodepng_color_mode_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:70820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70820)


<a id="method-capi_55414170957336cc"></a>
## `lodepng_color_mode_init`

function инициализации, очистки и копирования для использования с этой структурой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_color_mode_init ( LodePNGColorMode * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_mode_init`](../image.lm2#L71384):**

```lm2
image\lodepng\lodepng_color_mode_init(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2952)

Источник: [lodepng.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374) · [lodepng.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374) · [lodepng.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:427 (lodepng: lodepng_color_mode_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)


<a id="method-capi_e327dbdff60bc235"></a>
## `lodepng_color_mode_make`

Создает временный LodePNGColorMode, который не требует очистки (без палитры).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `LodePNGColorMode`.

```c
LodePNGColorMode lodepng_color_mode_make ( LodePNGColorType colortype , unsigned bitdepth )
```

**Нативный результат:** `LodePNGColorMode`.

**Форма вызова [`lodepng_color_mode_make`](../image.lm2#L70701):**

```lm2
image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2994)

Источник: [lodepng.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-431) · [Адаптер LMX: image.lm2:70693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70693) · [lodepng.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:70693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70693) · [lodepng.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:70693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70693)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:432 (lodepng: lodepng_color_mode_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:70693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70693)


<a id="method-capi_9d4781193cb53721"></a>
## `lodepng_color_stats_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Статистика цветов изображения, инициализируемая или накапливаемая этой операцией. † |

```c
void lodepng_color_stats_init ( LodePNGColorStats * stats )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_stats_init`](../image.lm2#L71398):**

```lm2
image\lodepng\lodepng_color_stats_init(input_stats)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4015)

Источник: [lodepng.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:71394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71394) · [lodepng.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:71394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71394)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:897 (lodepng: lodepng_color_stats_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:71394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71394)


<a id="method-capi_58558a2265a70e46"></a>
## `lodepng_compress_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGCompressSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_compress_settings_init ( LodePNGCompressSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_compress_settings_init`](../image.lm2#L71407):**

```lm2
image\lodepng\lodepng_compress_settings_init(input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2319)

Источник: [lodepng.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:71403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71403) · [lodepng.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:71403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:375 (lodepng: lodepng_compress_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:71403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71403)


<a id="method-capi_e1ee1c6a5ff07ba3"></a>
## `lodepng_compute_color_stats`

Получите LodePNGColorStats изображения. Статистика уже должна быть запущена. Возвращает error code (например, сбой выделения) или 0, если все в порядке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Статистика цветов изображения, инициализируемая или накапливаемая этой операцией. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `mode_in` | `const: @LodePNGColorMode` | Цветовой режим исходных пикселей. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_compute_color_stats ( LodePNGColorStats * stats , const unsigned char * image , unsigned w , unsigned h , const LodePNGColorMode * mode_in )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_compute_color_stats`](../image.lm2#L70863):**

```lm2
image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4050)

Источник: [lodepng.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:70849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70849) · [lodepng.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:70849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70849) · [lodepng.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:70849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70849)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:901 (lodepng: lodepng_compute_color_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:70849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70849)


<a id="method-capi_332d60c1ae3fab47"></a>
## `lodepng_convert`

Преобразует необработанный buffer из одного type цвета в другой type цвета на основе структур LodePNGColorMode для описания type входного и выходного цвета. См. справочное руководство в конце этого заголовочного файла, чтобы узнать, какие преобразования цветов поддерживаются. return value = error code LodePNG (0, если все прошло нормально, ошибка, если преобразование не поддерживается). Выходной buffer должен иметь размер (w * h * bpp + 7) / 8, , где bpp — это количество bit на пиксель выходного цветового type (lodepng_get_bpp).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@uchar` | Место для результата операции. † |
| `in` | `const: @uchar` | Исходные пиксели в режиме mode_in для преобразования в mode_out. † |
| `mode_out` | `const: @LodePNGColorMode` | Требуемый цветовой режим преобразованных пикселей. † |
| `mode_in` | `const: @LodePNGColorMode` | Цветовой режим исходных пикселей. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_convert ( unsigned char * out , const unsigned char * in , const LodePNGColorMode * mode_out , const LodePNGColorMode * mode_in , unsigned w , unsigned h )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_convert`](../image.lm2#L71304):**

```lm2
image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразует необработанный buffer из одного type цвета в другой type цвета на основе структур LodePNGColorMode для описания type входного и выходного цвета. См. справочное руководство в конце этого заголовочного файла, чтобы узнать, какие преобразования цветов поддерживаются. return value = error code LodePNG (0, если все прошло нормально, ошибка, если преобразование не поддерживается). Выходной buffer должен иметь размер (w * h * bpp + 7) / 8, , где bpp — это количество bit на пиксель выходного цветового type (lodepng_get_bpp).

Для изображений < 8 bpp в конце не должно быть bit заполнения. Для 16-bit на цвет канала используется format с прямым порядком байтов, как это делает PNG. return value — это error code LodePNG.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:3882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3882)

Источник: [lodepng.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-796) · [Адаптер LMX: image.lm2:71287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71287) · [lodepng.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-807) · [Адаптер LMX: image.lm2:71287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71287) · [lodepng.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-807) · [Адаптер LMX: image.lm2:71287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71287)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:807 (lodepng: lodepng_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-807) · [Адаптер LMX: image.lm2:71287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71287)


<a id="method-capi_4cc25f757019495a"></a>
## `lodepng_crc32`

Вычислить CRC32 buffer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @uchar` | Исходные байты для вычисления CRC-32. † |
| `len` | `size_t` | Количество исходных байтов для вычисления CRC-32. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_crc32 ( const unsigned char * buf , size_t len )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_crc32`](../image.lm2#L70798):**

```lm2
image\lodepng\lodepng_crc32(input_buf input_len)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2650)

Источник: [lodepng.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790) · [lodepng.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790) · [lodepng.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1112 (lodepng: lodepng_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)


<a id="method-capi_35d8146afdd8698b"></a>
## `lodepng_decode`

То же, что lodepng_decode_memory, но использует LodePNGState, чтобы разрешить пользовательские настройки и получить гораздо больше информации об изображении PNG и цветовом режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode ( unsigned char * * out , unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/
/*state contains extra information about the PNG such as text chunks, ...*/

```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_decode`](../image.lm2#L71282):**

```lm2
image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5532)

Источник: [lodepng.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-980) · [Адаптер LMX: image.lm2:71266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71266) · [lodepng.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:71266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71266) · [example_decode.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-90) · [lodepng.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:71266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71266)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:984 (lodepng: lodepng_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:71266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71266)


<a id="method-capi_a3f6bf3e99e19775"></a>
## `lodepng_decode24`

То же, что lodepng_decode_memory, но всегда декодирует в 24-битное необработанное изображение RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode24 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode24`](../image.lm2#L71225):**

```lm2
image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5598)

Источник: [lodepng.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212) · [lodepng.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212) · [lodepng.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:160 (lodepng: lodepng_decode24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212)


<a id="method-capi_4ef60fb082640e25"></a>
## `lodepng_decode24_file`

То же, что lodepng_decode_file, но всегда декодирует в 24-битное необработанное изображение RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode24_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode24_file`](../image.lm2#L71177):**

```lm2
image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5621)

Источник: [lodepng.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166) · [lodepng.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166) · [lodepng.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:185 (lodepng: lodepng_decode24_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166)


<a id="method-capi_caf3978dd36bb36a"></a>
## `lodepng_decode32`

То же, что lodepng_decode_memory, но всегда декодирует в 32-битное необработанное изображение RGBA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode32 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/

free(image);
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_decode32`](../image.lm2#L71235):**

```lm2
image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5594)

Источник: [lodepng.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212) · [lodepng.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212) · [example_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-64) · [lodepng.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:156 (lodepng: lodepng_decode32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:71212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71212)


<a id="method-capi_a957778a973168d6"></a>
## `lodepng_decode32_file`

То же, что lodepng_decode_file, но всегда декодирует в 32-битное необработанное изображение RGBA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode32_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
void decodeOneStep(const char* filename) {
  unsigned error;
  unsigned char* image = 0;
  unsigned width, height;

  error = lodepng_decode32_file(&image, &width, &height, filename);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  /*use image here*/

  free(image);
}

```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_decode32_file`](../image.lm2#L71186):**

```lm2
image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5617)

Источник: [lodepng.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166) · [lodepng.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166) · [example_decode.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-44) · [lodepng.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:178 (lodepng: lodepng_decode32_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71166)


<a id="method-capi_0727a498dc88b698"></a>
## `lodepng_decode_file`

Загрузите PNG с диска из файла с заданным именем. То же, что и другие function декодирования, но вместо этого принимает на вход имя файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename , LodePNGColorType colortype , unsigned bitdepth )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode_file`](../image.lm2#L71207):**

```lm2
image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:5603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5603)

Источник: [lodepng.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:71191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71191) · [lodepng.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:71191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71191) · [lodepng.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:71191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71191)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:170 (lodepng: lodepng_decode_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:71191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71191)


<a id="method-capi_61b08626f94e1fb0"></a>
## `lodepng_decode_memory`

Преобразует данные PNG в memory в необработанные данные пикселей. После декодирования его размер на w*h*(byte на пиксель) byte больше, чем изначально. Количество byte на пиксель зависит от типа цвета и разрядности. Должен быть освобожден после использования с free(*out). Примечание. Для цветов 16 (bit на канал) используется format с прямым порядком byte, как в PNG.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной parameter. pointer на buffer, который будет содержать необработанные данные пикселей. |
| `w` | `@uint` | Выходной parameter. pointer ширины пиксельных данных. |
| `h` | `@uint` | Выходной parameter. pointer высоты пиксельных данных. |
| `in` | `const: @uchar` | buffer memory с файлом PNG. |
| `insize` | `size_t` | размер входного buffer. |
| `colortype` | `LodePNGColorType` | желаемый type цвета для выходного необработанного изображения. См. объяснение цветовых type PNG. |
| `bitdepth` | `uint` | желаемую разрядность выходного необработанного изображения. См. объяснение цветовых type PNG. |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode_memory ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize , LodePNGColorType colortype , unsigned bitdepth )
```

**Результат:** error code LodePNG (0 означает отсутствие ошибки).

**Форма вызова [`lodepng_decode_memory`](../image.lm2#L71261):**

```lm2
image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5577)

Источник: [lodepng.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:71240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71240) · [lodepng.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:71240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:151 (lodepng: lodepng_decode_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:71240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71240)


<a id="method-capi_55d09ab62f1b7a04"></a>
## `lodepng_decoder_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGDecoderSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_decoder_settings_init ( LodePNGDecoderSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_decoder_settings_init`](../image.lm2#L71416):**

```lm2
image\lodepng\lodepng_decoder_settings_init(input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5626)

Источник: [lodepng.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:71412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71412) · [lodepng.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:71412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:848 (lodepng: lodepng_decoder_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:71412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71412)


<a id="method-capi_a68ef3d835bd314a"></a>
## `lodepng_decompress_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGDecompressSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_decompress_settings_init ( LodePNGDecompressSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_decompress_settings_init`](../image.lm2#L71425):**

```lm2
image\lodepng\lodepng_decompress_settings_init(input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2340)

Источник: [lodepng.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:71421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71421) · [lodepng.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:71421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71421)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:342 (lodepng: lodepng_decompress_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:71421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71421)


<a id="method-capi_b7e11434f67873aa"></a>
## `lodepng_deflate`

Сжать buffer алгоритмом deflate. См. RFC 1951. Выходной buffer необходимо освободить после использования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const: @uchar` | Исходные байты для сжатия. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `const: @LodePNGCompressSettings` | Параметры сжатия и необязательные пользовательские функции компрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_deflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_deflate`](../image.lm2#L71022):**

```lm2
image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2101)

Источник: [lodepng.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1159) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008) · [lodepng.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1160) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008) · [lodepng.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1160) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1160 (lodepng: lodepng_deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1160) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008)


<a id="method-capi_ed4873d25120d1e5"></a>
## `lodepng_encode`

Эта function выделяет выходной buffer с помощью стандартного malloc и сохраняет размер в *outsize.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGState * state )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
LodePNGState state;

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_encode(&png, &pngsize, image, width, height, &state);
if(!error) lodepng_save_file(png, pngsize, filename);

/*if there's an error, display it*/
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

lodepng_state_cleanup(&state);
free(png);
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_encode`](../image.lm2#L71140):**

```lm2
image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:6510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6510)

Источник: [lodepng.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1014) · [Адаптер LMX: image.lm2:71125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71125) · [lodepng.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:71125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71125) · [example_encode.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=ru#line-81) · [lodepng.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:71125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71125)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1015 (lodepng: lodepng_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:71125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71125)


<a id="method-capi_0c064af48e4e2820"></a>
## `lodepng_encode24`

То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 24-bit RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode24 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode24`](../image.lm2#L71085):**

```lm2
image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:6881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6881)

Источник: [lodepng.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072) · [lodepng.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072) · [lodepng.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:217 (lodepng: lodepng_encode24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072)


<a id="method-capi_408cd4b16bc67690"></a>
## `lodepng_encode24_file`

То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 24-bit RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode24_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode24_file`](../image.lm2#L70729):**

```lm2
image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6900)

Источник: [lodepng.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-240) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718) · [lodepng.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718) · [lodepng.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:244 (lodepng: lodepng_encode24_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718)


<a id="method-capi_15df76dd4fba9072"></a>
## `lodepng_encode32`

То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 32-bit RGBA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode32 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
*/
void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  unsigned char* png;
  size_t pngsize;

  unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
}
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_encode32`](../image.lm2#L71095):**

```lm2
image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6877)

Источник: [lodepng.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-212) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072) · [lodepng.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072) · [example_encode.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=ru#line-58) · [lodepng.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:213 (lodepng: lodepng_encode32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:71072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71072)

<a id="scenario-png-rgba-roundtrip"></a>
**Сохранить цвет и прозрачность в PNG**

Создадим изображение 2×2 из четырёх RGBA-пикселей: у каждого по три цветовых канала и канал прозрачности. Сохраним PNG в память и прочитаем его обратно.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"

PngRgbaRoundtrip:
    return: int
    run:
        []uchar: pixels := [255 0 0 255 0 255 0 255 0 0 255 128 255 255 255 255]
        @uchar:
            png := 0
            restored := 0
        size_t: size := 0
        uint:
            width := 0
            height := 0
            error := image\lodepng_encode32(@png @size @pixels[0] 2 2)
        if: error != 0
            Standard\free(png)
            return: 1
        error := image\lodepng_decode32(@restored @width @height png size)
        Standard\free(png)
        if: error != 0
            Standard\free(restored)
            return: 1
        int: ok := width = 2 && height = 2 && Standard\memcmp(restored @pixels[0] 16) = 0
        Standard\free(restored)
        if: ok = 0
            return: 1
        Standard\puts("png-rgba-roundtrip: ok")
        return: 0
```

Восстанавливаются размеры 2×2 и все 16 байтов, включая полупрозрачный пиксель. Оба буфера, выделенные LodePNG, освобождаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_83cc33ae18519da7"></a>
## `lodepng_encode32_file`

То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 32-bit RGBA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode32_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
Encode from raw pixels to disk with a single function call
The image argument has width * height RGBA pixels or width * height * 4 bytes
*/
void encodeOneStep(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  /*Encode the image*/
  unsigned error = lodepng_encode32_file(filename, image, width, height);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));
}

/*
Example 2
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_encode32_file`](../image.lm2#L70738):**

```lm2
image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:6896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6896)

Источник: [lodepng.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-233) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718) · [lodepng.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-237) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718) · [example_encode.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=ru#line-43) · [lodepng.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-237) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:237 (lodepng: lodepng_encode32_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-237) · [Адаптер LMX: image.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70718)


<a id="method-capi_da57b44af1e26f1d"></a>
## `lodepng_encode_file`

Преобразует необработанные данные пикселей в файл PNG на диске. То же, что и другие function кодирования, но вместо этого в качестве вывода принимает имя файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const: @uchar` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode_file`](../image.lm2#L70759):**

```lm2
image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. При этом существующие файлы перезаписываются без предупреждения!

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:6886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6886)

Источник: [lodepng.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-221) · [Адаптер LMX: image.lm2:70743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70743) · [lodepng.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:70743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70743) · [lodepng.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:70743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70743)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:229 (lodepng: lodepng_encode_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:70743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70743)


<a id="method-capi_91bd9cc5e98c4bfb"></a>
## `lodepng_encode_memory`

Преобразует необработанные данные пикселей в изображение PNG в memory. Тип цвета и разрядность выходного изображения PNG выбрать нельзя, они автоматически определяются типом цвета, разрядностью и содержанием входных пиксельных данных. Примечание. Для 16-bit на цвет канала необходим format с прямым порядком byte, как это делает PNG. Должен быть освобожден после использования с free(*out). w * h * (byte на пиксель), количество byte на пиксель зависит от типа цвета и битовой глубины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной parameter. pointer на buffer, который будет содержать данные изображения PNG. |
| `outsize` | `@size_t` | Выходной parameter. pointer на размер выходного buffer в byte. |
| `image` | `const: @uchar` | Необработанные данные пикселей для кодирования. Размер этого buffer должен быть |
| `w` | `uint` | ширина необработанных пиксельных данных в пикселях. |
| `h` | `uint` | высота необработанных данных пикселей в пикселях. |
| `colortype` | `LodePNGColorType` | type цвета исходного входного изображения. См. объяснение цветовых type PNG. |
| `bitdepth` | `uint` | разрядность исходного входного изображения. См. объяснение цветовых type PNG. |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode_memory ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

**Результат:** error code LodePNG (0 означает отсутствие ошибки).

**Форма вызова [`lodepng_encode_memory`](../image.lm2#L71120):**

```lm2
image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:6863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6863)

Источник: [lodepng.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:71100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71100) · [lodepng.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:71100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:208 (lodepng: lodepng_encode_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:71100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71100)

<a id="scenario-png-gray-to-rgba"></a>
**Прочитать серый PNG как RGBA**

Сохраним четыре уровня серого: 0, 85, 170 и 255. Сначала прочитаем только размеры PNG из заголовка, затем запросим полное изображение RGBA.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"
include: "../bindings/extensions/lodepng.lm2"

PngGrayToRgba:
    return: int
    run:
        []uchar: gray := [0 85 170 255]
        @uchar:
            png := 0
            rgba := 0
        size_t: size := 0
        uint:
            width := 0
            height := 0
            error := image\lodepng_encode_memory(@png @size @gray[0] 4 1 LodepngNative\LCT_GREY() 8)
        if: error != 0
            Standard\free(png)
            return: 1
        image\lodepng\LodePNGState: state
        image\lodepng_state_init(@state)
        error := image\lodepng_inspect(@width @height @state png size)
        image\lodepng_state_cleanup(@state)
        if: error != 0 || width != 4 || height != 1
            Standard\free(png)
            return: 1
        error := image\lodepng_decode32(@rgba @width @height png size)
        Standard\free(png)
        if: error != 0
            Standard\free(rgba)
            return: 1
        int: ok := width = 4 && height = 1
        uint: i := 0
        while: i < 4
            if: rgba[4 * i] != gray[i] || rgba[4 * i + 1] != gray[i] || rgba[4 * i + 2] != gray[i] || rgba[4 * i + 3] != 255
                ok := 0
            i += 1
        Standard\free(rgba)
        if: ok = 0
            return: 1
        Standard\puts("png-gray-to-rgba: ok")
        return: 0
```

Размер равен 4×1. Каждый серый уровень повторяется в красном, зелёном и синем каналах; добавленный альфа-канал равен 255.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_088c0b6c09bb3563"></a>
## `lodepng_encoder_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGEncoderSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_encoder_settings_init ( LodePNGEncoderSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_encoder_settings_init`](../image.lm2#L71434):**

```lm2
image\lodepng\lodepng_encoder_settings_init(input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:6905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6905)

Источник: [lodepng.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:71430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71430) · [lodepng.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:71430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:943 (lodepng: lodepng_encoder_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:71430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71430)


<a id="method-capi_239ae9440e2ecd14"></a>
## `lodepng_error_text`

Возвращает английское описание числового error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `uint` | Код ошибки LodePNG, для которого нужно описание. † |

**Тип результата LMX:** `const: @char`.

```c
const char * lodepng_error_text ( unsigned code )
```

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c
  unsigned error;
  unsigned char* image = 0;
  unsigned width, height;

  error = lodepng_decode32_file(&image, &width, &height, filename);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  /*use image here*/

  free(image);
}

/*
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_error_text`](../image.lm2#L71587):**

```lm2
image\lodepng\lodepng_error_text(input_code)
```

<a id="worked-capi_239ae9440e2ecd14"></a>
**Пример на LMX · `lodepng_error_text`**

Сохраним адрес, возвращённый `lodepng_error_text`, и проверим его перед обращением к данным.

```lm2
const: @char: address := image\lodepng\lodepng_error_text(code)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C в исходном .cpp:** [lodepng.cpp:6926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6926)

Источник: [lodepng.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:71581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71581) · [lodepng.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:71581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71581) · [example_decode.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-45) · [lodepng.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:71581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71581)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:308 (lodepng: lodepng_error_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:71581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71581)


<a id="method-capi_40c443e47b01356f"></a>
## `lodepng_get_bpp`

получить общее количество bit на пиксель на основе типа цвета и глубины цвета в структуре

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_get_bpp ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_get_bpp`](../image.lm2#L71510):**

```lm2
image\lodepng\lodepng_get_bpp(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3051)

Источник: [lodepng.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-439) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:440 (lodepng: lodepng_get_bpp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_37cb345e892fbf98"></a>
## `lodepng_get_channels`

получить количество используемых цветовых каналов на основе типа цвета в структуре. Если используется палитра, она считается каналом 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_get_channels ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_get_channels`](../image.lm2#L71517):**

```lm2
image\lodepng\lodepng_get_channels(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3055)

Источник: [lodepng.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-441) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:443 (lodepng: lodepng_get_channels)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_0038fb10a1c85897"></a>
## `lodepng_get_raw_size`

Возвращает размер в byte buffer необработанного изображения с заданной шириной, высотой и цветовым режимом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `color` | `const: @LodePNGColorMode` | Цветовой режим для расчёта размера памяти исходных пикселей. † |

**Тип результата LMX:** `size_t`.

```c
size_t lodepng_get_raw_size ( unsigned w , unsigned h , const LodePNGColorMode * color )
```

**Нативный результат:** `size_t`.

**Форма вызова [`lodepng_get_raw_size`](../image.lm2#L71369):**

```lm2
image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3091)

Источник: [lodepng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:71360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71360) · [lodepng.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:71360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71360) · [lodepng.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:71360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:462 (lodepng: lodepng_get_raw_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:71360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71360)


<a id="method-capi_6e0d2b2b7b32df77"></a>
## `lodepng_has_palette_alpha`

возвращает true только в том случае, если существует палитра и в палитре есть значение с альфа < 255. Просматривает палитру, чтобы проверить это.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_has_palette_alpha ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_has_palette_alpha`](../image.lm2#L71524):**

```lm2
image\lodepng\lodepng_has_palette_alpha(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3071)

Источник: [lodepng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:452 (lodepng: lodepng_has_palette_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_2b3eeeea8f4cc6d0"></a>
## `lodepng_huffman_code_lengths`

Найдите ограниченный по длине код Хаффмана для заданных частот. Эта function присутствует в общедоступном интерфейсе только для тестов, она используется внутри lodepng_deflate.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lengths` | `@uint` | Выходной массив длин кодов Хаффмана для каждого символа. † |
| `frequencies` | `const: @uint` | Частоты появления входных символов. † |
| `numcodes` | `size_t` | Количество символов и элементов массивов частот и длин. † |
| `maxbitlen` | `uint` | Максимально допустимая длина кода Хаффмана в битах. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_huffman_code_lengths ( unsigned * lengths , const unsigned * frequencies , size_t numcodes , unsigned maxbitlen )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_huffman_code_lengths`](../image.lm2#L71336):**

```lm2
image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
```

<a id="worked-capi_2b3eeeea8f4cc6d0"></a>
**Пример на LMX · `lodepng_huffman_code_lengths`**

Для четырёх символов с известными частотами подберём коды Хаффмана длиной не более трёх битов. В `lengths` отведено четыре места.

```lm2
size_t: symbols := 4
uint:
    bitLimit := 3
    status := image\lodepng\lodepng_huffman_code_lengths(lengths frequencies symbols bitLimit)
int: ready := status = 0
```

Если `ready` равно 1, теперь каждому символу соответствует длина кода в `lengths`. Для построения кода используем эти длины.

**Реализация C в исходном .cpp:** [lodepng.cpp:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-934)

Источник: [lodepng.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1152) · [Адаптер LMX: image.lm2:71323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71323) · [lodepng.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:71323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71323) · [lodepng.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:71323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71323)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1156 (lodepng: lodepng_huffman_code_lengths)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:71323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71323)


<a id="method-capi_68eb03b9f9913253"></a>
## `lodepng_inflate`

Раздуть buffer. Накачивание — это этап декомпрессии сдувания. После использования buffer должен быть освобожден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `const: @LodePNGDecompressSettings` | Параметры распаковки и необязательные пользовательские функции декомпрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inflate`](../image.lm2#L71054):**

```lm2
image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-1399)

Источник: [lodepng.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1124) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039) · [lodepng.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1125) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039) · [lodepng.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1125) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1125 (lodepng: lodepng_inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1125) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039)


<a id="method-capi_ca76d96009c1d12e"></a>
## `lodepng_info_cleanup`

разрушает LodePNGInfo и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_info_cleanup ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_info_cleanup`](../image.lm2#L71468):**

```lm2
image\lodepng\lodepng_info_cleanup(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3404)

Источник: [lodepng.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-774) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:775 (lodepng: lodepng_info_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_bac932605d2c4710"></a>
## `lodepng_info_copy`

return value — это error code (0 означает отсутствие ошибки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGInfo` | Целевое хранилище результата операции. † |
| `source` | `const: @LodePNGInfo` | Исходные данные операции. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_info_copy ( LodePNGInfo * dest , const LodePNGInfo * source )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_info_copy`](../image.lm2#L70938):**

```lm2
image\lodepng\lodepng_info_copy(input_dest input_source)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3417)

Источник: [lodepng.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-776) · [Адаптер LMX: image.lm2:70930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70930) · [lodepng.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-777) · [Адаптер LMX: image.lm2:70930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70930)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:777 (lodepng: lodepng_info_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-777) · [Адаптер LMX: image.lm2:70930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70930)


<a id="method-capi_ba40e23a73f71ee1"></a>
## `lodepng_info_init`

function инициализации, очистки и копирования для использования с этой структурой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_info_init ( LodePNGInfo * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_info_init`](../image.lm2#L71474):**

```lm2
image\lodepng\lodepng_info_init(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3357)

Источник: [lodepng.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-772) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439) · [lodepng.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:773 (lodepng: lodepng_info_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [Адаптер LMX: image.lm2:71439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71439)


<a id="method-capi_3b6e607ec23b22e4"></a>
## `lodepng_inspect`

Прочтите заголовок PNG, но не сами данные. Это возвращает только ту информацию, которая находится в фрагменте IHDR PNG, например ширину, высоту и type цвета. Информация помещается в field info_png LodePNGState.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inspect ( unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inspect`](../image.lm2#L71355):**

```lm2
image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:4403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4403)

Источник: [lodepng.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-988) · [Адаптер LMX: image.lm2:71341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71341) · [lodepng.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:71341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71341) · [lodepng.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:71341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71341)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:993 (lodepng: lodepng_inspect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:71341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71341)


<a id="method-capi_948828f91e37bfec"></a>
## `lodepng_inspect_chunk`

Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `pos` | `size_t` | Смещение в байтах до проверяемого блока во входных данных PNG. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inspect_chunk ( LodePNGState * state , size_t pos , const unsigned char * in , size_t insize )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inspect_chunk`](../image.lm2#L70970):**

```lm2
image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

Поддерживает большинство фрагментов метаданных из стандарта PNG (gAMA, bKGD, tEXt, ...).  игнорирует неподдерживаемые, неизвестные, неметаданные или фрагменты IHDR (без ошибок). Требования: &in[pos] должен указывать на начало фрагмента, сначала необходимо использовать обычный lodepng_inspect, поскольку format большинства других фрагментов зависит от IHDR, и если есть чанк PLTE, его необходимо проверить перед tRNS или bKGD.

</details>

**Реализация C в исходном .cpp:** [lodepng.cpp:5252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5252)

Источник: [lodepng.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-998) · [Адаптер LMX: image.lm2:70956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70956) · [lodepng.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:70956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70956) · [lodepng.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:70956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70956)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1010 (lodepng: lodepng_inspect_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:70956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70956)


<a id="method-capi_30f6ba5737c95875"></a>
## `lodepng_is_alpha_type`

у него есть альфа-канал? (только цветотип 2 или 6)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_alpha_type ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_alpha_type`](../image.lm2#L71530):**

```lm2
image\lodepng\lodepng_is_alpha_type(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3063)

Источник: [lodepng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:447 (lodepng: lodepng_is_alpha_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_d1be6f62220fd214"></a>
## `lodepng_is_greyscale_type`

это type оттенков серого? (только цветотип 0 или 4)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_greyscale_type ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_greyscale_type`](../image.lm2#L71536):**

```lm2
image\lodepng\lodepng_is_greyscale_type(input_info)
```

<a id="worked-capi_d1be6f62220fd214"></a>
**Пример на LMX · `lodepng_is_greyscale_type`**

Сохраним ответ `lodepng_is_greyscale_type` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
uint: flag := image\lodepng\lodepng_is_greyscale_type(info)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C в исходном .cpp:** [lodepng.cpp:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3059)

Источник: [lodepng.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:445 (lodepng: lodepng_is_greyscale_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_e83b982bac299758"></a>
## `lodepng_is_palette_type`

у него есть палитра? (только цветотип 3)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_palette_type ( const LodePNGColorMode * info )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_palette_type`](../image.lm2#L71542):**

```lm2
image\lodepng\lodepng_is_palette_type(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3067)

Источник: [lodepng.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495) · [lodepng.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:449 (lodepng: lodepng_is_palette_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:71495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71495)


<a id="method-capi_849b11263f6983ce"></a>
## `lodepng_load_file`

Загрузите файл с диска в buffer. function выделяет выходной buffer, и после использования его следует освободить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | выходной parameter, содержит pointer на загруженный buffer. |
| `outsize` | `@size_t` | выходной parameter, размер выделенного выходного buffer |
| `filename` | `const: @char` | путь к файлу для загрузки |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_load_file ( unsigned char * * out , size_t * outsize , const char * filename )
```

**Результат:** error code (0 означает «ОК»)

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

**Фрагмент исходного примера:**

```c
unsigned char* image = 0;
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/

```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_load_file`](../image.lm2#L70987):**

```lm2
image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-377)

Источник: [lodepng.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1168) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975) · [lodepng.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975) · [example_decode.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-63)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1179 (lodepng: lodepng_load_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)


<a id="method-capi_88412c455afefd04"></a>
## `lodepng_palette_add`

добавить цвет 1 в палитру

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |
| `r` | `uchar` | Красная компонента записи палитры. † |
| `g` | `uchar` | Зелёная компонента записи палитры. † |
| `b` | `uchar` | Синяя компонента записи палитры. † |
| `a` | `uchar` | Альфа- компонента записи палитры. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_palette_add ( LodePNGColorMode * info , unsigned char r , unsigned char g , unsigned char b , unsigned char a )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_palette_add`](../image.lm2#L70844):**

```lm2
image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3033)

Источник: [lodepng.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-435) · [Адаптер LMX: image.lm2:70833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70833) · [lodepng.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:70833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70833) · [lodepng.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:70833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70833)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:436 (lodepng: lodepng_palette_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:70833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70833)


<a id="method-capi_ac0d0dc6a5142870"></a>
## `lodepng_palette_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_palette_clear ( LodePNGColorMode * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_palette_clear`](../image.lm2#L71389):**

```lm2
image\lodepng\lodepng_palette_clear(input_info)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3027)

Источник: [lodepng.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374) · [lodepng.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:434 (lodepng: lodepng_palette_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:71374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71374)


<a id="method-capi_cb9fea4228524dbd"></a>
## `lodepng_save_file`

Сохраните файл из buffer на диск. Внимание, если он существует, эта function перезаписывает файл без предупреждения!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @uchar` | buffer для записи |
| `buffersize` | `size_t` | размер buffer для записи |
| `filename` | `const: @char` | путь к файлу для сохранения |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_save_file ( const unsigned char * buffer , size_t buffersize , const char * filename )
```

**Результат:** error code (0 означает «ОК»)

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

**Фрагмент исходного примера:**

```c
void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  unsigned char* png;
  size_t pngsize;

  unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
}

```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_save_file`](../image.lm2#L70815):**

```lm2
image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-387)

Источник: [lodepng.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1181) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803) · [lodepng.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1192) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803) · [example_encode.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=ru#line-59)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1192 (lodepng: lodepng_save_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1192) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)


<a id="method-capi_a0534406bb2d535b"></a>
## `lodepng_set_exif`

заменяет, если существует

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `exif` | `const: @uchar` | Байты метаданных Exif для сохранения в информационной структуре PNG. † |
| `exif_size` | `uint` | Длина или размер данных, на которые ссылается `exif`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_set_exif ( LodePNGInfo * info , const unsigned char * exif , unsigned exif_size )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_set_exif`](../image.lm2#L70925):**

```lm2
image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3332)

Источник: [lodepng.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-791) · [Адаптер LMX: image.lm2:70915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70915) · [lodepng.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [Адаптер LMX: image.lm2:70915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70915) · [lodepng.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [Адаптер LMX: image.lm2:70915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70915)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:792 (lodepng: lodepng_set_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [Адаптер LMX: image.lm2:70915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70915)


<a id="method-capi_a2bd5d6cc416f4a3"></a>
## `lodepng_set_icc`

заменяет, если существует

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `name` | `const: @char` | Имя встроенного цветового профиля ICC. † |
| `profile` | `const: @uchar` | Байты сохраняемого цветового профиля ICC. † |
| `profile_size` | `uint` | Длина или размер данных, на которые ссылается `profile`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_set_icc ( LodePNGInfo * info , const char * name , const unsigned char * profile , unsigned profile_size )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_set_icc`](../image.lm2#L70910):**

```lm2
image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3298)

Источник: [lodepng.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-787) · [Адаптер LMX: image.lm2:70898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70898) · [lodepng.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [Адаптер LMX: image.lm2:70898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70898) · [lodepng.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [Адаптер LMX: image.lm2:70898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70898)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:788 (lodepng: lodepng_set_icc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [Адаптер LMX: image.lm2:70898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70898)


<a id="method-capi_6d79e94d0697cc07"></a>
## `lodepng_state_cleanup`

разрушает LodePNGState и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

```c
void lodepng_state_cleanup ( LodePNGState * state )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  free(png);

  /*use image here*/
  /*state contains extra information about the PNG such as text chunks, ...*/

  lodepng_state_cleanup(&state);
  free(image);
}

int main(int argc, char *argv[]) {
  const char* filename = argc > 1 ? argv[1] : "test.png";

  decodeOneStep(filename);
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_state_cleanup`](../image.lm2#L71484):**

```lm2
image\lodepng\lodepng_state_cleanup(input_state)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5656)

Источник: [lodepng.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-973) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479) · [lodepng.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479) · [example_decode.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-98)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:974 (lodepng: lodepng_state_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479)


<a id="method-capi_75c730d77e3b3d6b"></a>
## `lodepng_state_copy`

return value — это error code (0 означает отсутствие ошибки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `source` | `const: @LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_state_copy ( LodePNGState * dest , const LodePNGState * source )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_state_copy`](../image.lm2#L70951):**

```lm2
image\lodepng\lodepng_state_copy(input_dest input_source)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5661)

Источник: [lodepng.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-975) · [Адаптер LMX: image.lm2:70943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70943) · [lodepng.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-976) · [Адаптер LMX: image.lm2:70943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:976 (lodepng: lodepng_state_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-976) · [Адаптер LMX: image.lm2:70943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70943)


<a id="method-capi_30e20f4112017807"></a>
## `lodepng_state_init`

function инициализации, очистки и копирования для использования с этой структурой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

```c
void lodepng_state_init ( LodePNGState * state )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;
LodePNGState state;

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);
```

Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

**Форма вызова [`lodepng_state_init`](../image.lm2#L71490):**

```lm2
image\lodepng\lodepng_state_init(input_state)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:5644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5644)

Источник: [lodepng.h:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-971) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479) · [lodepng.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479) · [example_decode.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=ru#line-86)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:972 (lodepng: lodepng_state_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:71479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71479)


<a id="method-capi_1deed667362136f4"></a>
## `lodepng_zlib_compress`

Сжимает данные с помощью Zlib. Перераспределяет выходной buffer и добавляет данные. Zlib добавляет небольшой заголовок и трейлер вокруг данных выкачивания. Данные выводятся в format спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const: @uchar` | Исходные байты для сжатия. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `const: @LodePNGCompressSettings` | Параметры сжатия и необязательные пользовательские функции компрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_zlib_compress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_zlib_compress`](../image.lm2#L71034):**

```lm2
image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2241)

Источник: [lodepng.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1141) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008) · [lodepng.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008) · [lodepng.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1148 (lodepng: lodepng_zlib_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:71008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71008)


<a id="method-capi_f23d619238289cc6"></a>
## `lodepng_zlib_decompress`

Распаковывает данные Zlib. Перераспределяет выходной buffer и добавляет данные. Данные должны соответствовать спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const: @uchar` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `const: @LodePNGDecompressSettings` | Параметры распаковки и необязательные пользовательские функции декомпрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_zlib_decompress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_zlib_decompress`](../image.lm2#L71067):**

```lm2
image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
```

**Реализация C в исходном .cpp:** [lodepng.cpp:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2202)

Источник: [lodepng.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1129) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039) · [lodepng.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039) · [lodepng.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1135 (lodepng: lodepng_zlib_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:71039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71039)
