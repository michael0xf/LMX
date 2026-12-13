# bundles_extra:cute_aseprite — справка по методам

Закреплённая версия исходников: `1.04`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `cute_aseprite_load_from_file`

Откроем отсутствующий файл `absent.aseprite`. Передадим имя строкой C и пустой указатель на контекст, чтобы использовать обычное выделение памяти.

```lm2
OpenMissingSprite:
    const: @char: filename
    @: allocator
    return: @image\sprite\cute_aseprite\ase_t
    run:
        return: image\sprite\cute_aseprite\cute_aseprite_load_from_file(filename allocator)
```

Загрузчик возвращает пустой указатель. Прежде чем обращаться к кадрам, нужно проверить, удалось ли открыть документ.

[`cute_aseprite_load_from_file`](#method-capi_b2567857a78fadec)

## Практические примеры

- [Прочитать слой и пиксель Aseprite](#scenario-more_systems_aseprite_pixel)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aseprite` | `@ase_t` | Загруженный документ Aseprite, владеющий кадрами, слоями, ячейками изображения и метаданными анимации. † |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_aseprite_free`](../image.lm2#L75403):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
```

**Реализация в заголовке:** [cute_aseprite.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-1294) · [Адаптер LMX: image.lm2:75399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75399)

Источник: [cute_aseprite.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:75399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75399)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика Aseprite. † |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_file`](../image.lm2#L75380):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
```

**Реализация в заголовке:** [cute_aseprite.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:75373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75373)

Источник: [cute_aseprite.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:75373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75373)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const: @` | Закодированные байты файла Aseprite для разбора из памяти. † |
| `size` | `int` | Число входных закодированных байтов Aseprite. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика Aseprite. † |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_memory`](../image.lm2#L75394):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
```

**Реализация в заголовке:** [cute_aseprite.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-938) · [Адаптер LMX: image.lm2:75385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75385)

Источник: [cute_aseprite.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:75385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75385)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_aseprite_pixel"></a>
**Прочитать слой и пиксель Aseprite**

Дадим загрузчику небольшой файл Aseprite с одним кадром и одним слоем. Кадр длится 100 мс и содержит единственный пиксель RGBA.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsAsepritePixel:
    return: int
    run:
        @image\sprite\cute_aseprite\ase_t: sprite := image\sprite\cute_aseprite\cute_aseprite_load_from_memory(@SystemsFixtures\aseprite[0] length(SystemsFixtures\aseprite) 0)
        Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
        Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
        Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
        Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
        Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
        image\sprite\cute_aseprite\cute_aseprite_free(sprite)
        Standard\puts("Aseprite: 1 frame, 100 ms, RGBA (23,67,101,255)")
        return: 0
```

Размеры равны 1 × 1, а цвет — (23, 67, 101, 255). Освобождение объекта также освобождает его кадры и слои.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=ru&ref=main#line-1)
