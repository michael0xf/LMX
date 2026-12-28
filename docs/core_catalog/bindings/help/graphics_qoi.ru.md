# graphics:qoi — справка по методам

Закреплённая версия исходников: `ffb2d2cb74a1`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `qoi_decode`

Передадим декодеру QOI 22 нулевых байта, место под описание изображения и запросим вывод с четырьмя каналами.

```lm2
DecodeInvalidHeader:
    const: data :@
    descriptor :@image.qoi\qoi_desc
    return: @
    run:
        int:
            size := 22, channels := 4
        return: image.qoi\qoi_decode(data size descriptor channels)
```

Без сигнатуры QOI декодер возвращает пустой указатель. После такого отказа размеры из `descriptor` использовать нельзя.

[`qoi_decode`](#method-capi_3d56ff4bdb00c6eb)

## Практические примеры

- [Сохранить прозрачные пиксели в QOI](#scenario-more_systems_qoi_pixels)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_3d56ff4bdb00c6eb"></a>
## `qoi_decode`

Декодируйте изображение QOI из memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Поток байтов QOI для декодирования. † |
| `size` | `int` | Размер закодированных входных данных QOI в байтах. † |
| `desc` | `@qoi_desc` | Структура результата для описания изображения из заголовка QOI. † |
| `channels` | `int` | Количество каналов аудио или изображения, используемых операцией. † |

**Тип результата LMX:** `@`.

```c
void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )
```

**Нативный результат:** `void *`.

**Форма вызова [`qoi_decode`](../image.lm2#L70623):**

```lm2
image.qoi\qoi_decode(input_data input_size input_desc input_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc заполняется описанием из заголовка файла.

После использования возвращаемые данные пикселей должны иметь вид free()d.

</details>

**Реализация в заголовке:** [qoi.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-488) · [LMX adapter: image.lm2:70611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70611)

Источник: [qoi.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-281) · [LMX adapter: image.lm2:70611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70611) · [qoi.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-289) · [LMX adapter: image.lm2:70611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70611) · [qoi.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-289) · [LMX adapter: image.lm2:70611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70611)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_de18374fa8b80584"></a>
## `qoi_encode`

Закодируйте необработанные пиксели RGB или RGBA в изображение QOI в memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Исходные пиксели RGB или RGBA для кодирования в QOI. † |
| `desc` | `const: @qoi_desc` | Описание исходного изображения: размеры, число каналов и цветовое пространство. † |
| `out_len` | `@int` | Место возврата количества байтов закодированного QOI. † |

**Тип результата LMX:** `@`.

```c
void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )
```

**Нативный результат:** `void *`.

**Форма вызова [`qoi_encode`](../image.lm2#L70638):**

```lm2
image.qoi\qoi_encode(input_data input_desc input_out_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на закодированные данные в случае успеха. В случае успеха out_len устанавливается на размер закодированных данных в byte.

После использования возвращаемые данные qoi должны иметь вид free()d.

</details>

**Реализация в заголовке:** [qoi.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-356) · [LMX adapter: image.lm2:70628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70628)

Источник: [qoi.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-270) · [LMX adapter: image.lm2:70628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70628) · [qoi.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-278) · [LMX adapter: image.lm2:70628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70628) · [qoi.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-278) · [LMX adapter: image.lm2:70628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70628)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="scenario-more_systems_qoi_pixels"></a>
**Сохранить прозрачные пиксели в QOI**

Закодируем три пикселя RGBA в памяти. RGBA хранит красный, зелёный, синий каналы и прозрачность отдельными байтами.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_qoi.lm2"

MoreSystemsQoiPixels:
    return: int
    run:
        pixels :[]uchar [255 0 0 255 0 255 0 128 0 0 255 0]
        image.qoi\qoi_desc: format restored
        format\width := 3
        format\height := 1
        format\channels := 4
        format\colorspace := graphics_qoi.QOI_SRGB()
        size :int 0
        encoded :@ image.qoi\qoi_encode(@pixels[0] @format @size)
        standard.assert(encoded != 0 && size > 0)
        decoded :@ image.qoi\qoi_decode(encoded size @restored 4)
        standard.assert(decoded != 0 && restored\width = 3 && restored\height = 1 && restored\channels = 4)
        standard.assert(standard.memcmp(decoded @pixels[0] 12) = 0)
        standard.free(decoded)
        standard.free(encoded)
        standard.puts("QOI: 3 RGBA pixels preserved")
        return: 0
```

После декодирования размеры, число каналов и все 12 байтов совпадают. Освободим оба выделенных библиотекой буфера.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0f9e4e5c78e5c435"></a>
## `qoi_read`

Считайте и декодируйте образ QOI из файловой системы. Если каналы — 0, используется количество каналов из заголовка файла. Если каналы 3 или 4, выходной format будет принудительно соответствовать этому количеству каналов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `desc` | `@qoi_desc` | Структура результата для описания изображения из заголовка QOI. † |
| `channels` | `int` | Количество каналов аудио или изображения, используемых операцией. † |

**Тип результата LMX:** `@`.

```c
void * qoi_read ( const char * filename , qoi_desc * desc , int channels )
```

**Нативный результат:** `void *`.

**Фрагмент исходного примера:**

```c

	pixels = (void *)stbi_load(argv[1], &w, &h, NULL, channels);
}
else if (STR_ENDS_WITH(argv[1], ".qoi")) {
	qoi_desc desc;
	pixels = qoi_read(argv[1], &desc, 0);
	channels = desc.channels;
	w = desc.width;
	h = desc.height;
}

if (pixels == NULL) {
	printf("Couldn't load/decode %s\n", argv[1]);
```

Укажите входной файл PNG или QOI и имя результата с расширением .png или .qoi. Лицензия примера — MIT.

**Форма вызова [`qoi_read`](../image.lm2#L70606):**

```lm2
image.qoi\qoi_read(input_filename input_desc input_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function либо возвращает NULL в случае сбоя (неверные данные, сбой malloc или fopen), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc будет заполнена описанием из заголовка файла.

После использования возвращаемые данные пикселей должны иметь вид free()d.

</details>

**Реализация в заголовке:** [qoi.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-619) · [LMX adapter: image.lm2:70595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70595)

Источник: [qoi.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-255) · [LMX adapter: image.lm2:70595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70595) · [qoi.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-265) · [LMX adapter: image.lm2:70595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70595) · [qoiconv.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqoi%2Fqoiconv.c&lang=ru#line-60) · [qoi.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-265) · [LMX adapter: image.lm2:70595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70595)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_fcd773a6b86139d2"></a>
## `qoi_write`

Закодируйте необработанные пиксели RGB или RGBA в изображение QOI и запишите его в файловую систему. Структура qoi_desc должна быть заполнена шириной, высотой изображения, количеством каналов (3 = RGB, 4 = RGBA)  и цветовым пространством.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `data` | `const: @` | Исходные пиксели RGB или RGBA для кодирования в QOI. † |
| `desc` | `const: @qoi_desc` | Описание исходного изображения: размеры, число каналов и цветовое пространство. † |

**Тип результата LMX:** `int`.

```c
int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
int encoded = 0;
if (STR_ENDS_WITH(argv[2], ".png")) {
	encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
}
else if (STR_ENDS_WITH(argv[2], ".qoi")) {
	encoded = qoi_write(argv[2], pixels, &(qoi_desc){
		.width = w,
		.height = h,
		.channels = channels,
		.colorspace = QOI_SRGB
	});
}

```

Укажите входной файл PNG или QOI и имя результата с расширением .png или .qoi. Лицензия примера — MIT.

**Форма вызова [`qoi_write`](../image.lm2#L70590):**

```lm2
image.qoi\qoi_write(input_filename input_data input_desc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function возвращает 0 в случае сбоя (неверные parameter, сбой fopen или malloc) или количество byte, записанных в случае успеха.

</details>

**Реализация в заголовке:** [qoi.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-595) · [LMX adapter: image.lm2:70579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70579)

Источник: [qoi.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-245) · [LMX adapter: image.lm2:70579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70579) · [qoi.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-252) · [LMX adapter: image.lm2:70579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70579) · [qoiconv.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqoi%2Fqoiconv.c&lang=ru#line-76) · [qoi.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-252) · [LMX adapter: image.lm2:70579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70579)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)
