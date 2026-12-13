# documents:fast_obj — справка по методам

Закреплённая версия исходников: `v1.3`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `fast_obj_read_with_callbacks`

Передадим путь `unused.obj` и пустые указатели на таблицу функций чтения и их контекст. Такой вызов позволяет проверить поведение загрузчика без доступа к файлу.

```lm2
MissingFileHandlers:
    const: @char: filename
    const: @image\scene\fast_obj\fastObjCallbacks: handlers
    @: context
    return: @image\scene\fast_obj\fastObjMesh
    run:
        return: image\scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
```

Загрузчик возвращает пустой указатель ещё до открытия файла. Для чтения модели нужна таблица функций.

[`fast_obj_read_with_callbacks`](#method-capi_5849ffce6b154bdf)

## Практические примеры

- [Прочитать треугольник Wavefront OBJ](#scenario-more_data_fast_obj_triangle)

## Примеры вызовов

[`fast_obj_read`](#worked-capi_41fe1c6e5be4d9fe)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9b483bfca972ec7c"></a>
## `fast_obj_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mesh` | `@fastObjMesh` | Загруженная сетка OBJ, владеющая массивами вершин, нормалей, текстурных координат, граней и материалов. † |

```c
void fast_obj_destroy ( fastObjMesh * mesh )
```

**Нативный результат:** `void`.

**Форма вызова [`fast_obj_destroy`](../image.lm2#L74187):**

```lm2
image\scene\fast_obj\fast_obj_destroy(input_mesh)
```

**Реализация в заголовке:** [fast_obj.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1378) · [Адаптер LMX: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74183)

Источник: [fast_obj.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74183)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:177 (fast_obj: fast_obj_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74183)


<a id="method-capi_41fe1c6e5be4d9fe"></a>
## `fast_obj_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read ( const char * path )
```

**Нативный результат:** `fastObjMesh *`.

**Форма вызова [`fast_obj_read`](../image.lm2#L74143):**

```lm2
image\scene\fast_obj\fast_obj_read(input_path)
```

<a id="worked-capi_41fe1c6e5be4d9fe"></a>
**Пример на LMX · `fast_obj_read`**

Сохраним адрес, возвращённый `fast_obj_read`, и проверим его перед обращением к данным.

```lm2
@image\scene\fast_obj\fastObjMesh: address := image\scene\fast_obj\fast_obj_read(path)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [fast_obj.h:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1411) · [Адаптер LMX: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74138)

Источник: [fast_obj.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74138)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:175 (fast_obj: fast_obj_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74138)

<a id="scenario-more_data_fast_obj_triangle"></a>
**Прочитать треугольник Wavefront OBJ**

Запишем маленький OBJ с тремя вершинами и одной гранью и прочитаем его fast_obj. Индексы вершин в этой модели начинаются с единицы; нулевой элемент зарезервирован.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

FastObjTriangle:
    return: int
    run:
        []char: obj := "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
        @Standard\File: file := Standard\fopen("triangle.obj", "wb")
        Standard\assert(file != 0)
        Standard\assert(Standard\fwrite(@obj[0], 1, Standard\strlen(@obj[0]), file) = Standard\strlen(@obj[0]))
        Standard\assert(Standard\fclose(file) = 0)
        @image\scene\fast_obj\fastObjMesh: mesh := image\scene\fast_obj_read("triangle.obj")
        Standard\assert(mesh != 0 && mesh\face_count = 1 && mesh\face_vertices[0] = 3)
        Standard\assert(mesh\indices[0]\p = 1 && mesh\indices[1]\p = 2 && mesh\indices[2]\p = 3)
        Standard\assert(mesh\positions[6] = 2 && mesh\positions[10] = 3)
        image\scene\fast_obj_destroy(mesh)
        Standard\assert(Standard\remove("triangle.obj") = 0)
        Standard\puts("triangle: 3 vertices, 1 face")
        return: 0
```

Проверим число углов грани, индексы 1, 2, 3 и координаты вершин. После проверки удалим модель и временный файл.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_5849ffce6b154bdf"></a>
## `fast_obj_read_with_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `callbacks` | `const: @fastObjCallbacks` | Пользовательские обработчики открытия, чтения, определения размера и закрытия входных файлов OBJ. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )
```

**Нативный результат:** `fastObjMesh *`.

**Форма вызова [`fast_obj_read_with_callbacks`](../image.lm2#L74178):**

```lm2
image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
```

**Реализация в заголовке:** [fast_obj.h:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1423) · [Адаптер LMX: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74168)

Источник: [fast_obj.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74168)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:176 (fast_obj: fast_obj_read_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74168)
