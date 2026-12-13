# extras:quirc — справка по методам

Закреплённая версия исходников: `v1.2`. Лицензия: ISC.

<a id="example"></a>
## Пример на LMX · `quirc_count`

Заполним все пиксели изображения 32 × 32 значением белого 255 и завершим поиск вызовом `quirc_end`. Проверим, есть ли что расшифровывать.

```lm2
FoundQr:
    const: @image\code\quirc\struct_quirc: decoder
    return: int
    run:
        int: count := image\code\quirc\quirc_count(decoder)
        return: count > 0
```

На белом фоне библиотека находит 0 кодов. Извлекать элемент с индексом 0 в этом случае нельзя.

[`quirc_count`](#method-capi_ec93b02db9ed6c17)

## Практические примеры

- [Прочитать QR-код из изображения в памяти](#scenario-more_systems_quirc_read_code)

## Примеры вызовов

[`quirc_version`](#worked-capi_8f7438bdf0f21bf5)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_03f6ef7bc55621cb"></a>
## `quirc_begin`

Эти function используются для обработки изображений для распознавания QR-кода. Сначала необходимо вызвать quirc_begin(), чтобы получить доступ к buffer, в который должно быть помещено входное изображение. При желании можно вернуть текущую ширину и высоту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `w` | `@int` | Необязательное место для возврата текущей ширины входного изображения. † |
| `h` | `@int` | Необязательное место для возврата текущей высоты входного изображения. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * quirc_begin ( struct quirc * q , int * w , int * h )
```

**Нативный результат:** `uint8_t *`.

**Форма вызова [`quirc_begin`](../image.lm2#L2139):**

```lm2
image\code\quirc\quirc_begin(input_q input_w input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После заполнения buffer должна быть вызвана function quirc_end() для обработки изображения для распознавания QR-кода. Местоположение и содержимое каждого кода можно получить с помощью function доступа, описанных ниже.

</details>

**Реализация C:** [identify.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1090)

Источник: [quirc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-47) · [Адаптер LMX: image.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128) · [quirc.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128) · [quirc.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:56 (quirc: quirc_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128)


<a id="method-capi_ec93b02db9ed6c17"></a>
## `quirc_count`

Возвращает количество QR-кодов, идентифицированных в последнем обработанном изображении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

**Тип результата LMX:** `int`.

```c
int quirc_count ( const struct quirc * q )
```

**Нативный результат:** `int`.

**Форма вызова [`quirc_count`](../image.lm2#L2192):**

```lm2
image\code\quirc\quirc_count(input_q)
```

**Реализация C:** [quirc.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-143)

Источник: [quirc.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186) · [quirc.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186) · [quirc.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:161 (quirc: quirc_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186)


<a id="method-capi_e61edb7fe7deb593"></a>
## `quirc_decode`

Декодируйте код QR, возвращая payload.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `const: @struct_quirc_code` | Сетка обнаруженного QR-кода для декодирования. † |
| `data` | `@struct_quirc_data` | Структура результата для декодированных данных QR-кода и метаданных символа. † |

**Тип результата LMX:** `quirc_decode_error_t`.

```c
quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )
```

**Нативный результат:** `quirc_decode_error_t`.

**Форма вызова [`quirc_decode`](../image.lm2#L2095):**

```lm2
image\code\quirc\quirc_decode(input_code input_data)
```

**Реализация C:** [decode.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-883)

Источник: [quirc.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-167) · [Адаптер LMX: image.lm2:2087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087) · [quirc.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:2087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087) · [quirc.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:2087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:168 (quirc: quirc_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:2087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087)


<a id="method-capi_4138438764bdc40f"></a>
## `quirc_destroy`

Уничтожьте распознаватель кода QR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

```c
void quirc_destroy ( struct quirc * q )
```

**Нативный результат:** `void`.

**Форма вызова [`quirc_destroy`](../image.lm2#L2202):**

```lm2
image\code\quirc\quirc_destroy(input_q)
```

**Реализация C:** [quirc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-37)

Источник: [quirc.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-36) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197) · [quirc.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197) · [quirc.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:37 (quirc: quirc_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)


<a id="method-capi_8de134e55c0f39b8"></a>
## `quirc_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

```c
void quirc_end ( struct quirc * q )
```

**Нативный результат:** `void`.

**Форма вызова [`quirc_end`](../image.lm2#L2207):**

```lm2
image\code\quirc\quirc_end(input_q)
```

**Реализация C:** [identify.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1104)

Источник: [quirc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197) · [quirc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:57 (quirc: quirc_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)


<a id="method-capi_924cbcce0b44151b"></a>
## `quirc_extract`

Извлеките код QR, указанный по данному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `index` | `int` | Индекс обнаруженного QR-кода, который требуется извлечь. † |
| `code` | `@struct_quirc_code` | Структура результата для сетки обнаруженного QR-кода и координат его углов. † |

```c
void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )
```

**Нативный результат:** `void`.

**Форма вызова [`quirc_extract`](../image.lm2#L2109):**

```lm2
image\code\quirc\quirc_extract(input_q input_index input_code)
```

**Реализация C:** [identify.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1118)

Источник: [quirc.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100) · [quirc.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100) · [quirc.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:164 (quirc: quirc_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100)


<a id="method-capi_8965102ceee75c04"></a>
## `quirc_flip`

Переверните код QR в соответствии с дополнительной функцией зеркала ISO 18004:2015.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `@struct_quirc_code` | Сетка обнаруженного QR-кода для отражения на месте перед декодированием. † |

```c
void quirc_flip ( struct quirc_code * code )
```

**Нативный результат:** `void`.

**Форма вызова [`quirc_flip`](../image.lm2#L2217):**

```lm2
image\code\quirc\quirc_flip(input_code)
```

**Реализация C:** [decode.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-935)

Источник: [quirc.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212) · [quirc.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212) · [quirc.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:172 (quirc: quirc_flip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212)


<a id="method-capi_10f25b8a0ab13248"></a>
## `quirc_new`

Создайте новый распознаватель кода QR. Эта function вернет NULL, если не удалось выделить достаточно memory.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_quirc`.

```c
struct quirc * quirc_new ( void )
```

**Нативный результат:** `struct quirc *`.

**Форма вызова [`quirc_new`](../image.lm2#L2158):**

```lm2
image\code\quirc\quirc_new()
```

**Реализация C:** [quirc.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-26)

Источник: [quirc.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-31) · [Адаптер LMX: image.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152) · [quirc.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-34) · [Адаптер LMX: image.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:34 (quirc: quirc_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-34) · [Адаптер LMX: image.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152)

<a id="scenario-more_systems_quirc_read_code"></a>
**Прочитать QR-код из изображения в памяти**

Построим QR-код строки «LMX» и нарисуем его чёрными квадратами с белой рамкой. quirc получает обычное серое изображение, по одному байту на пиксель.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/extras_quirc.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

MoreSystemsQuircReadCode:
    return: int
    run:
        @image\code\quirc\struct_quirc: reader := image\code\quirc\quirc_new()
        Standard\assert(reader != 0)
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: temporary
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: qr
        Standard\assert(image\code\qrcodegen\qrcodegen_encodeText("LMX" @temporary[0] @qr[0] QrcodeNative\qrcodegen_Ecc_LOW() 1 1 QrcodeNative\qrcodegen_Mask_0() 0))
        int:
            modules := image\code\qrcodegen\qrcodegen_getSize(@qr[0])
            side := (modules + 8) * 4
        Standard\assert(image\code\quirc\quirc_resize(reader side side) = 0)
        int:
            width := 0
            height := 0
        @uchar: pixels := image\code\quirc\quirc_begin(reader @width @height)
        Standard\assert(pixels != 0 && width = side && height = side)
        Standard\memset(pixels 255 side * side)
        int: y := 0
        while: y < modules
            int: x := 0
            while: x < modules
                if: image\code\qrcodegen\qrcodegen_getModule(@qr[0] x y)
                    int: dy := 0
                    while: dy < 4
                        int: dx := 0
                        while: dx < 4
                            pixels[((y + 4) * 4 + dy) * side + (x + 4) * 4 + dx] := 0
                            dx += 1
                        dy += 1
                x += 1
            y += 1
        image\code\quirc\quirc_end(reader)
        Standard\assert(image\code\quirc\quirc_count(reader) = 1)
        image\code\quirc\struct_quirc_code: code
        image\code\quirc\struct_quirc_data: data
        image\code\quirc\quirc_extract(reader 0 @code)
        Standard\assert(image\code\quirc\quirc_decode(@code @data) = QuircNative\QUIRC_SUCCESS())
        Standard\assert(data\payload_len = 3 && Standard\memcmp(data\payload "LMX" 3) = 0)
        image\code\quirc\quirc_destroy(reader)
        Standard\puts("QR decoded text = LMX")
        return: 0
```

Детектор находит один QR-код; декодирование возвращает три исходных байта LMX. Масштаб 4 × 4 делает каждый модуль хорошо различимым.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_b1a990fe277e9878"></a>
## `quirc_resize`

Измените размер распознавателя кода QR. Размер изображения должен быть указан перед анализом кодов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `w` | `int` | Новая ширина входного изображения распознавателя. † |
| `h` | `int` | Новая высота входного изображения распознавателя. † |

**Тип результата LMX:** `int`.

```c
int quirc_resize ( struct quirc * q , int w , int h )
```

**Нативный результат:** `int`.

**Форма вызова [`quirc_resize`](../image.lm2#L2123):**

```lm2
image\code\quirc\quirc_resize(input_q input_w input_h)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function возвращает 0 в случае успеха или -1, если не удалось выделить достаточно memory.

</details>

**Реализация C:** [quirc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-48)

Источник: [quirc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-39) · [Адаптер LMX: image.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114) · [quirc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114) · [quirc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:45 (quirc: quirc_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114)


<a id="method-capi_b0acb2607813b0a1"></a>
## `quirc_strerror`

Возвращает строковое сообщение об ошибке для error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `quirc_decode_error_t` | Код ошибки декодирования QR-кода, для которого нужно описание. † |

**Тип результата LMX:** `const: @char`.

```c
const char * quirc_strerror ( quirc_decode_error_t err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`quirc_strerror`](../image.lm2#L2181):**

```lm2
image\code\quirc\quirc_strerror(input_err)
```

**Реализация C:** [quirc.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-159)

Источник: [quirc.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175) · [quirc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175) · [quirc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:78 (quirc: quirc_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175)


<a id="method-capi_8f7438bdf0f21bf5"></a>
## `quirc_version`

Получите string версии библиотеки.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * quirc_version ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`quirc_version`](../image.lm2#L2149):**

```lm2
image\code\quirc\quirc_version()
```

<a id="worked-capi_8f7438bdf0f21bf5"></a>
**Пример на LMX · `quirc_version`**

Сохраним адрес, возвращённый `quirc_version`, и проверим его перед обращением к данным.

```lm2
const: @char: address := image\code\quirc\quirc_version()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [quirc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-21)

Источник: [quirc.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-28) · [Адаптер LMX: image.lm2:2143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143) · [quirc.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-29) · [Адаптер LMX: image.lm2:2143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:29 (quirc: quirc_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-29) · [Адаптер LMX: image.lm2:2143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143)
