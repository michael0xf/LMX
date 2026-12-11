# graphics:nanojpeg — справка по методам

Закреплённая версия исходников: `1.3.6 (2026-11-03), SVN r21`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `njGetWidth`

После `njInit` успешно прочитаем JPEG размером 16 × 8. Найдём горизонтальную координату границы между половинами изображения.

```lm2
ImageCentre:
    return: int
    run:
        int: width image\nanojpeg\njGetWidth()
        return: width / 2
```

Декодер сообщает ширину 16. Правая половина начинается со столбца 8 при отсчёте от нуля.

[`njGetWidth`](#method-capi_ce856e10ad48ded1)

## Практические примеры

- [Декодировать серое изображение JPEG](#scenario-more_systems_jpeg_gray)

## Примеры вызовов

[`njGetHeight`](#worked-capi_37f50cffca86a3bb)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_1fe68c07d348c766"></a>
## `njDecode`

njDecode: декодировать изображение JPEG. Декодирует дамп memory файла JPEG во внутренние buffer. parameter: jpeg = pointer на дамп memory. размер = Размер файла JPEG.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jpeg` | `const_void_ptr` | Закодированные входные данные JPEG. † |
| `size` | `const_int` | Длина закодированных данных JPEG в байтах. † |

**Тип результата LMX:** `nj_result_t`.

```c
nj_result_t njDecode ( const void * jpeg , const int size )
```

**Результат:** error code в случае неудачи или NJ_OK (ноль) в случае успеха.

**Форма вызова [`njDecode`](../image.lm2#L73196):**

```lm2
image\nanojpeg\njDecode(input_jpeg input_size)
```

**Реализация C:** [nanojpeg.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-881)

Источник: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_7ebc52cc054eafed"></a>
## `njDone`

njDone: Деинициализировать NanoJPEG. Сбрасывает внутреннее состояние NanoJPEG и освобождает всю memory, выделенную NanoJPEG во время выполнения. После вызова njDone() все еще возможно декодировать другое изображение.

### Аргументы

Без аргументов.

```c
void njDone ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`njDone`](../image.lm2#L73259):**

```lm2
image\nanojpeg\njDone()
```

**Реализация C:** [nanojpeg.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-873)

Источник: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_37f50cffca86a3bb"></a>
## `njGetHeight`

njGetHeight: Возвращает высоту (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetHeight() не определен.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int njGetHeight ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`njGetHeight`](../image.lm2#L73217):**

```lm2
image\nanojpeg\njGetHeight()
```

<a id="worked-capi_37f50cffca86a3bb"></a>
**Пример на LMX · `njGetHeight`**

Сравним результат `njGetHeight` с порогом 16, включая саму границу.

```lm2
int: measured image\nanojpeg\njGetHeight()
int: atLeast16 measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [nanojpeg.c:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-912)

Источник: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_837502caa5cd4d3b"></a>
## `njGetImage`

njGetImage: возвращает декодированные данные изображения. Возвращает pointer на последнее изображение. Расположение memory побайтовое, сверху вниз, без каких-либо дополнений между строками. Пиксели цветных изображений будут храниться в виде трех последовательных byte для красного, зеленого и синего каналов. Таким образом, этот format данных совместим с format файлов PGM или PPM и texture format OpenGL GL_LUMINANCE8 или GL_RGB8. Если njDecode() завершился неудачно, результат njGetImage() не определен.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@uchar`.

```c
unsigned char * njGetImage ( void )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`njGetImage`](../image.lm2#L73250):**

```lm2
image\nanojpeg\njGetImage()
```

**Реализация C:** [nanojpeg.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-914)

Источник: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_6f2a7ce8bcc9359a"></a>
## `njGetImageSize`

njGetImageSize: Возвращает размер (в byte) данных изображения, возвращаемых функцией njGetImage(). Если njDecode() завершился неудачно, результат njGetImageSize() не определен.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int njGetImageSize ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`njGetImageSize`](../image.lm2#L73224):**

```lm2
image\nanojpeg\njGetImageSize()
```

**Реализация C:** [nanojpeg.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-915)

Источник: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_ce856e10ad48ded1"></a>
## `njGetWidth`

njGetWidth: Возвращает ширину (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int njGetWidth ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`njGetWidth`](../image.lm2#L73231):**

```lm2
image\nanojpeg\njGetWidth()
```

**Реализация C:** [nanojpeg.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-911)

Источник: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_c0e83c8c0708b7a8"></a>
## `njInit`

njInit: инициализировать NanoJPEG. По соображениям безопасности ее следует вызывать хотя бы один раз перед использованием любой другой function NanoJPEG.

### Аргументы

Без аргументов.

```c
void njInit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`njInit`](../image.lm2#L73266):**

```lm2
image\nanojpeg\njInit()
```

**Реализация C:** [nanojpeg.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-869)

Источник: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

<a id="scenario-more_systems_jpeg_gray"></a>
**Декодировать серое изображение JPEG**

Откроем из памяти JPEG размером 8 × 8 с постоянной яркостью 128. Для серого изображения декодер выдаёт один байт на пиксель.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_nanojpeg.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsJpegGray:
    return: int
    run:
        image\nanojpeg\njInit()
        Standard\assert(image\nanojpeg\njDecode(@SystemsFixtures\jpeg[0] length(SystemsFixtures\jpeg)) = NanojpegNative\NJ_OK())
        Standard\assert(image\nanojpeg\njGetWidth() = 8 && image\nanojpeg\njGetHeight() = 8 && image\nanojpeg\njIsColor() = 0)
        Standard\assert(image\nanojpeg\njGetImageSize() = 64)
        @uchar: pixels image\nanojpeg\njGetImage()
        Standard\assert(pixels != 0)
        int: i 0
        while: i < 64
            Standard\assert(pixels[i] = 128)
            i += 1
        image\nanojpeg\njDone()
        Standard\puts("JPEG: 8x8 grey, all pixels = 128")
        return: 0
```

Размер результата — 64 байта, каждый равен 128. Завершение работы освобождает внутреннее изображение декодера.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_782971db28315e2c"></a>
## `njIsColor`

njIsColor: Возвращает 1, если последнее декодированное изображение является цветным (RGB), или 0, если это изображение в оттенках серого. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int njIsColor ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`njIsColor`](../image.lm2#L73238):**

```lm2
image\nanojpeg\njIsColor()
```

**Реализация C:** [nanojpeg.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-913)

Источник: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)
