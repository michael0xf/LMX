# graphics:tpng — справка по методам

Закреплённая версия исходников: `v1.0`. Лицензия: MIT, включая уведомления tinfl.

<a id="example"></a>
## Пример на LMX · `tpng_get_rgba`

Вместо сигнатуры PNG передадим восемь нулевых байтов. В полях ширины и высоты заранее запишем 99.

```lm2
TryPng:
    const: @uint8_t: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size := 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

Декодер вернёт пустой указатель и обнулит оба поля. Так размеры предыдущего изображения не попадут в результат.

[`tpng_get_rgba`](#method-capi_fccffc9fb2add23b)

## Практические примеры

- [Прочитать прозрачность из PNG](#scenario-more_systems_tpng_rgba)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

Возвращает buffer необработанных данных, содержащий 32-битный buffer данных RGBA. Должно быть освобождено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rawData` | `const: @uint8_t` | Закодированные данные PNG для декодирования в пиксели RGBA. † |
| `rawSize` | `uint32_t` | Длина закодированных данных PNG в байтах. † |
| `w` | `@uint32_t` | Место возврата ширины декодированного изображения. † |
| `h` | `@uint32_t` | Место возврата высоты декодированного изображения. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

**Нативный результат:** `uint8_t *`.

**Форма вызова [`tpng_get_rgba`](../image.lm2#L82618):**

```lm2
image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
```

**Реализация C:** [tpng.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=ru#line-262)

Источник: [tpng.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82606) · [tpng.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82606) · [tpng.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82606)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: tpng.h:45 (tpng: tpng_get_rgba)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82606)

<a id="scenario-more_systems_tpng_rgba"></a>
**Прочитать прозрачность из PNG**

Передадим tPNG два пикселя PNG: непрозрачный красный и наполовину прозрачный зелёный. Буфер результата содержит RGBA независимо от способа хранения PNG.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsTpngRgba:
    return: int
    run:
        uint: width := 0
        uint: height := 0
        []uchar: expected := [255 0 0 255 0 255 0 128]
        @uchar: rgba := image\tpng\tpng_get_rgba(@SystemsFixtures\png[0] length(SystemsFixtures\png) @width @height)
        Standard\assert(rgba != 0 && width = 2 && height = 1)
        Standard\assert(Standard\memcmp(rgba @expected[0] 8) = 0)
        Standard\free(rgba)
        Standard\puts("PNG: opaque red and translucent green")
        return: 0
```

Размер равен 2 × 1, каналы красного пикселя — (255, 0, 0, 255), зелёного — (0, 255, 0, 128). Буфер освобождается приложением.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=ru&ref=main#line-1)
