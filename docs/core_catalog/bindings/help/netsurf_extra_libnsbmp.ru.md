# netsurf_extra:libnsbmp — справка по методам

Закреплённая версия исходников: `0.1.7`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `ico_find`

Файл значков ICO содержит изображения 16 × 16 и 32 × 32. Выберем значок для области 32 × 32.

```lm2
SelectIcon:
    @image\libnsbmp\ico_collection: icons
    return: @image\libnsbmp\bmp_image
    run:
        uint16_t: width := 32
        uint16_t: height := 32
        return: image\libnsbmp\ico_find(icons width height)
```

Функция возвращает указатель на подходящее изображение внутри коллекции. Оставьте коллекцию и исходные байты доступными до конца работы со значком.

[`ico_find`](#method-capi_f7586062245cbde5)

## Практические примеры

- [Декодировать пиксель BMP в RGBA](#scenario-more_data_nsbmp_pixel)

## Примеры вызовов

[`bmp_analyse`](#worked-capi_8759baff11e227d5)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_8759baff11e227d5"></a>
## `bmp_analyse`

Проанализируйте BMP перед декодированием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для анализа. |
| `size` | `size_t` | Размер данных в cdata. |
| `data` | `@uint8_t` | Исходные данные растрового изображения. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_analyse ( bmp_image * bmp , size_t size , uint8_t * data )
```

**Результат:** BMP_OK в случае успеха или error code в случае сбоя.

**Форма вызова [`bmp_analyse`](../image.lm2#L66657):**

```lm2
image\libnsbmp\bmp_analyse(input_bmp input_size input_data)
```

<a id="worked-capi_8759baff11e227d5"></a>
**Пример на LMX · `bmp_analyse`**

Соберём входные данные для `bmp_analyse` в одном описании метода.

```lm2
ReadBmpAnalyse:
    @image\libnsbmp\bmp_image: bmp
    size_t: size
    @uint8_t: data
    return: image\libnsbmp\bmp_result
    run:
        return: image\libnsbmp\bmp_analyse(bmp size data)
```

При вызове `run` получим значение типа `bmp_result`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволит отсканировать предоставленные данные и выполнить проверку, чтобы убедиться, что данные являются допустимыми BMP, и подготовит structure растрового изображения, готовую к декодированию.

Эту function необходимо вызвать и вернуть BMP_OK перед bmp_decode(), поскольку она подготавливает внутреннее состояние bmp для процесса декодирования.

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1239)

Источник: [libnsbmp.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1238) · [libnsbmp.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66646) · [libnsbmp.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66646)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:175 (libnsbmp: bmp_analyse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66646)


<a id="method-capi_34ba4595c35d5d30"></a>
## `bmp_create`

Инициализирует растровое изображение, готовое к его анализу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | Растровое изображение для инициализации |
| `callbacks` | `@bmp_bitmap_callback_vt` | callback, которые библиотека будет вызывать при операциях. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_create ( bmp_image * bmp , bmp_bitmap_callback_vt * callbacks )
```

**Результат:** BMP_OK в случае успеха или соответствующий error code.

**Форма вызова [`bmp_create`](../image.lm2#L66641):**

```lm2
image\libnsbmp\bmp_create(input_bmp input_callbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1215)

Источник: [libnsbmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1213) · [libnsbmp.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-142) · [Адаптер LMX: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66632) · [libnsbmp.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66632)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:149 (libnsbmp: bmp_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66632)


<a id="method-capi_61e3e1c3a25bfd45"></a>
## `bmp_decode`

Раскодируйте BMP

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для декодирования |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_decode ( bmp_image * bmp )
```

**Результат:** BMP_OK об успехе

**Форма вызова [`bmp_decode`](../image.lm2#L66729):**

```lm2
image\libnsbmp\bmp_decode(input_bmp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function декодирует данные BMP так, что bmp->bitmap является допустимым изображением. Состояние bmp->decoded при выходе устанавливается на TRUE, так что можно легко определить, какие BMP находятся в полностью декодированном состоянии.

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1276)

Источник: [libnsbmp.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1275) · [libnsbmp.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66722) · [libnsbmp.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66722)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:202 (libnsbmp: bmp_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66722)

<a id="scenario-more_data_nsbmp_pixel"></a>
**Декодировать пиксель BMP в RGBA**

Прочитаем встроенный BMP размером один на один пиксель. Обработчики выделяют буфер изображения; библиотека преобразует файловый порядок цветовых каналов в RGBA.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libnsbmp.lm2"
include: "fixtures/more_data_nsbmp_pixel.lm3"

NsbmpPixel:
    return: int
    run:
        image\libnsbmp\bmp_bitmap_callback_vt: callbacks := NsBmpNative\bitmapCallbacks()
        image\libnsbmp\bmp_image: bitmapImage
        Standard\assert(image\bmp_create(@bitmapImage, @callbacks) = NsBmpNative\BMP_OK())
        Standard\assert(image\bmp_analyse(@bitmapImage, 58, @BmpPixelFixture\bytes[0]) = NsBmpNative\BMP_OK())
        Standard\assert(bitmapImage\width = 1 && bitmapImage\height = 1)
        Standard\assert(image\bmp_decode(@bitmapImage) = NsBmpNative\BMP_OK())
        @uint8_t: pixel := NsBmpNative\pixelBuffer(bitmapImage\bitmap)
        Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
        image\bmp_finalise(@bitmapImage)
        Standard\puts("BMP 1 x 1: RGBA 255, 0, 0, 255")
        return: 0
```

После анализа размеры равны 1×1, а декодированный пиксель — непрозрачный красный: 255, 0, 0, 255. Завершение декодера освобождает созданный буфер через обработчик destroy.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_a70ae5a64bd1bfb3"></a>
## `bmp_decode_trans`

Декодируйте BMP с помощью "limited transparency".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для декодирования |
| `transparent_colour` | `uint32_t` | Заменяющий фоновый цвет пикселей, совпадающих с индексом прозрачности первого пикселя, в режиме ограниченной прозрачности. † |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_decode_trans ( bmp_image * bmp , uint32_t transparent_colour )
```

**Результат:** BMP_OK об успехе

**Форма вызова [`bmp_decode_trans`](../image.lm2#L66672):**

```lm2
image\libnsbmp\bmp_decode_trans(input_bmp input_transparent_colour)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Растровые изображения не имеют встроенной поддержки прозрачности.  Однако существует "trick", который используется в некоторых случаях, когда первый пиксель растрового изображения становится "transparency index".  Приложение декодирования может заменить этот index любым цветом фона, который оно выберет, чтобы создать иллюзию прозрачности.

Когда использовать прозрачность, остается на усмотрение приложения декодирования.

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1343)

Источник: [libnsbmp.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1342) · [libnsbmp.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-204) · [Адаптер LMX: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662) · [libnsbmp.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662) · [libnsbmp.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1342) · [libnsbmp.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-204) · [Адаптер LMX: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:220 (libnsbmp: bmp_decode_trans)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662)


<a id="method-capi_ddb85dd0680666f7"></a>
## `bmp_finalise`

Завершите BMP перед уничтожением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для завершения. |

```c
void bmp_finalise ( bmp_image * bmp )
```

**Нативный результат:** `void`.

**Форма вызова [`bmp_finalise`](../image.lm2#L66738):**

```lm2
image\libnsbmp\bmp_finalise(input_bmp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1378)

Источник: [libnsbmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1377) · [libnsbmp.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-234) · [Адаптер LMX: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66733) · [libnsbmp.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-239) · [Адаптер LMX: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:239 (libnsbmp: bmp_finalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-239) · [Адаптер LMX: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66733)


<a id="method-capi_2baf7620b7ee73b3"></a>
## `ico_analyse`

Проанализируйте ICO перед декодированием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | изображение ICO для анализа |
| `size` | `size_t` | Размер данных в cdata. |
| `data` | `@uint8_t` | Исходные данные растрового изображения. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result ico_analyse ( ico_collection * ico , size_t size , uint8_t * data )
```

**Результат:** BMP_OK об успехе

**Форма вызова [`ico_analyse`](../image.lm2#L66702):**

```lm2
image\libnsbmp\ico_analyse(input_ico input_size input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function просканирует предоставленные данные и выполнит проверку, чтобы убедиться, что данные являются действительными ICO.

Эту function необходимо вызывать до ico_find().

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1261)

Источник: [libnsbmp.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1260) · [libnsbmp.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66691) · [libnsbmp.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-190) · [Адаптер LMX: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66691)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:190 (libnsbmp: ico_analyse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-190) · [Адаптер LMX: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66691)


<a id="method-capi_f46fc262fa2a4665"></a>
## `ico_collection_create`

Инициализирует значок, готовый к анализу значка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | Предоставленное вызывающей стороной состояние коллекции значков, инициализируемое обработчиками растра. † |
| `callbacks` | `@bmp_bitmap_callback_vt` | callback, которые библиотека будет вызывать при операциях. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result ico_collection_create ( ico_collection * ico , bmp_bitmap_callback_vt * callbacks )
```

**Результат:** BMP_OK в случае успеха или соответствующий error code.

**Форма вызова [`ico_collection_create`](../image.lm2#L66686):**

```lm2
image\libnsbmp\ico_collection_create(input_ico input_callbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1227)

Источник: [libnsbmp.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1225) · [libnsbmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677) · [libnsbmp.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677) · [libnsbmp.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1225) · [libnsbmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:158 (libnsbmp: ico_collection_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677)


<a id="method-capi_84657458d9a27d69"></a>
## `ico_finalise`

Завершите ICO перед уничтожением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | образ ICO для завершения, |

```c
void ico_finalise ( ico_collection * ico )
```

**Нативный результат:** `void`.

**Форма вызова [`ico_finalise`](../image.lm2#L66748):**

```lm2
image\libnsbmp\ico_finalise(input_ico)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1390)

Источник: [libnsbmp.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1389) · [libnsbmp.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-241) · [Адаптер LMX: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66743) · [libnsbmp.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-246) · [Адаптер LMX: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66743)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:246 (libnsbmp: ico_finalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-246) · [Адаптер LMX: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66743)


<a id="method-capi_f7586062245cbde5"></a>
## `ico_find`

Находит ближайший BMP в коллекции ICO.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | коллекция ICO для изучения |
| `width` | `uint16_t` | предпочтительная ширина (0 для использования ширины заголовка ICO) |
| `height` | `uint16_t` | предпочтительная высота (0 для использования высоты заголовка ICO) |

**Тип результата LMX:** `@bmp_image`.

```c
bmp_image * ico_find ( ico_collection * ico , uint16_t width , uint16_t height )
```

**Нативный результат:** `bmp_image *`.

**Форма вызова [`ico_find`](../image.lm2#L66717):**

```lm2
image\libnsbmp\ico_find(input_ico input_width input_height)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function находит BMP с размерами, максимально близкими к указанному набору, среди изображений в коллекции.

экспортированный интерфейс, описанный в libnsbmp.h

</details>

**Реализация C:** [libnsbmp.c:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1352)

Источник: [libnsbmp.c:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1351) · [libnsbmp.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66707) · [libnsbmp.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66707)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:232 (libnsbmp: ico_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66707)
