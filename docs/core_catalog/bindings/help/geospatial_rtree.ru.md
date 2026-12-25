# geospatial:rtree — справка по методам

Закреплённая версия исходников: `0.6.1`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `rtree_count`

В пространственный индекс внесены два непересекающихся прямоугольника, от (0, 0) до (1, 1) и от (2, 2) до (3, 3). Узнаем размер индекса.

```lm2
IndexedObjects:
    const: tree :@geo.rtree\struct_rtree
    return: size_t
    run:
        return: geo.rtree\rtree_count(tree)
```

Счётчик равен 2. Он учитывает оба объекта независимо от площади каждого.

[`rtree_count`](#method-capi_d9aef1298360f406)

## Практические примеры

- [Поиск объектов в прямоугольнике](#scenario-more_science_rectangle_search)

## Примеры вызовов

[`rtree_delete`](#worked-capi_7a3095ca44af00de)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e17f29fd21dfb122"></a>
## `rtree_clone`

rtree_clone мгновенно копирует btree.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |

**Тип результата LMX:** `@struct_rtree`.

```c
struct rtree * rtree_clone ( struct rtree * tr )
```

**Нативный результат:** `struct rtree *`.

**Форма вызова [`rtree_clone`](../geo.lm2#L4246):**

```lm2
geo.rtree\rtree_clone(input_tr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция использует затенение/копирование при записи.

</details>

**Реализация C:** [rtree.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-792)

Источник: [rtree.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-25) · [LMX adapter: geo.lm2:4240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4240) · [rtree.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-28) · [LMX adapter: geo.lm2:4240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4240)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

rtree_count возвращает количество элементов в дереве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `const: @struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |

**Тип результата LMX:** `size_t`.

```c
size_t rtree_count ( const struct rtree * tr )
```

**Нативный результат:** `size_t`.

**Форма вызова [`rtree_count`](../geo.lm2#L4235):**

```lm2
geo.rtree\rtree_count(input_tr)
```

**Реализация C:** [rtree.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-627)

Источник: [rtree.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-77) · [LMX adapter: geo.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4228) · [rtree.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-78) · [LMX adapter: geo.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4228)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

rtree_delete удаляет элемент из дерева.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const: @double` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const: @double` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const: @` | Объект приложения для определения удаляемой записи по равенству указателя либо переданному сравнению. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_delete`](../geo.lm2#L4162):**

```lm2
geo.rtree\rtree_delete(input_tr input_min input_max input_data)
```

<a id="worked-capi_7a3095ca44af00de"></a>
**Пример на LMX · `rtree_delete`**

Сохраним ответ `rtree_delete` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool geo.rtree\rtree_delete(tr min max data)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется двоичное сравнение его данных с предоставленными данными. Первый найденный элемент удаляется.

Возвращает false, если системе не хватает memory.

</details>

**Реализация C:** [rtree.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-778)

Источник: [rtree.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-80) · [LMX adapter: geo.lm2:4150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4150) · [rtree.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-87) · [LMX adapter: geo.lm2:4150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4150)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

rtree_delete_with_comparator удаляет элемент из дерева. При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется сравнение его данных с предоставленными данными с помощью function сравнения. Первый найденный элемент удаляется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const: @double` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const: @double` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const: @` | Объект приложения для определения удаляемой записи по равенству указателя либо переданному сравнению. † |
| `compare` | `rtree_delete_with_comparator_compare_callback` | Обработчик сравнения сохранённого кандидата с запрошенным для удаления объектом. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_delete_with_comparator`](../geo.lm2#L4145):**

```lm2
geo.rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает false, если системе не хватает memory.

</details>

**Реализация C:** [rtree.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-784)

Источник: [rtree.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-89) · [LMX adapter: geo.lm2:4126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4126) · [rtree.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-95) · [LMX adapter: geo.lm2:4126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4126)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_249f3d97d609fe05"></a>
## `rtree_free`

rtree_free освобождает rtree

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |

```c
void rtree_free ( struct rtree * tr )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_free`](../geo.lm2#L4255):**

```lm2
geo.rtree\rtree_free(input_tr)
```

**Реализация C:** [rtree.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-544)

Источник: [rtree.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-22) · [LMX adapter: geo.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4250) · [rtree.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-23) · [LMX adapter: geo.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4250)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

rtree_insert вставляет элемент в дерево.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const: @double` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const: @double` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const: @` | Указатель объекта приложения, связываемый со вставляемым ограничивающим прямоугольником. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_insert`](../geo.lm2#L4171):**

```lm2
geo.rtree\rtree_insert(input_tr input_min input_max input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция выполняет копию данных, на которые указывают второй и третий argument. R-дерево ожидает прямоугольник, который представляет собой два array двойных значений. Первые значения N соответствуют минимальному углу прямоугольника, а следующие значения N — максимальному углу прямоугольника, где N — количество измерений.

При вставке точек максимальные координаты не являются обязательными (устанавливаются на NULL).

Возвращает false, если системе не хватает memory.

</details>

**Реализация C:** [rtree.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-482)

Источник: [rtree.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-48) · [LMX adapter: geo.lm2:4150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4150) · [rtree.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-59) · [LMX adapter: geo.lm2:4150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4150)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_ccc9036738a89c4a"></a>
## `rtree_new`

rtree_new возвращает новое дерево.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_rtree`.

```c
struct rtree * rtree_new ( void )
```

**Нативный результат:** `struct rtree *`.

**Форма вызова [`rtree_new`](../geo.lm2#L4223):**

```lm2
geo.rtree\rtree_new()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-470)

Источник: [rtree.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-11) · [LMX adapter: geo.lm2:4217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4217) · [rtree.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-14) · [LMX adapter: geo.lm2:4217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4217)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_5fe0027fb179e342"></a>
## `rtree_new_with_allocator`

rtree_new возвращает новое дерево с использованием специального allocator.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc` | `allocator` | Обработчик выделения динамической памяти для дерева и его узлов. † |
| `free` | `rtree_new_with_allocator_free_callback` | Обработчик освобождения памяти, согласованный с обработчиком выделения памяти дерева. † |

**Тип результата LMX:** `@struct_rtree`.

```c
struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )
```

**Нативный результат:** `struct rtree *`.

**Форма вызова [`rtree_new_with_allocator`](../geo.lm2#L4086):**

```lm2
geo.rtree\rtree_new_with_allocator(input_malloc input_free)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-457)

Источник: [rtree.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-17) · [LMX adapter: geo.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4078) · [rtree.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-20) · [LMX adapter: geo.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4078)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_2a90151301899328"></a>
## `rtree_opt_relaxed_atomics`

устарел

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |

```c
void rtree_opt_relaxed_atomics ( struct rtree * tr )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_opt_relaxed_atomics`](../geo.lm2#L4261):**

```lm2
geo.rtree\rtree_opt_relaxed_atomics(input_tr)
```

**Реализация C:** [rtree.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-809)

Источник: [rtree.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-808) · [rtree.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-105) · [LMX adapter: geo.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4250) · [rtree.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-106) · [LMX adapter: geo.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4250)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_2c0a805aa5987e82"></a>
## `rtree_rect`

rtree_rect возвращает MBR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `@double` | Принимает минимальную координату по каждой оси общей ограничивающей области дерева. † |
| `max` | `@double` | Принимает максимальную координату по каждой оси общей ограничивающей области дерева. † |

```c
void rtree_rect ( struct rtree * tr , double * min , double * max )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_rect`](../geo.lm2#L4196):**

```lm2
geo.rtree\rtree_rect(input_tr input_min input_max)
```

**Реализация C:** [rtree.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-801)

Источник: [rtree.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-101) · [LMX adapter: geo.lm2:4188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4188) · [rtree.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-102) · [LMX adapter: geo.lm2:4188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4188)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

rtree_scan перебирает каждый элемент в дереве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `const: @struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `iter` | `rtree_scan_iter_callback` | Обработчик получения каждого выбранного прямоугольника и объекта; ложь прекращает обход. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_scan`](../geo.lm2#L4121):**

```lm2
geo.rtree\rtree_scan(input_tr input_iter input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возврат false из iter остановит сканирование.

</details>

**Реализация C:** [rtree.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-617)

Источник: [rtree.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-70) · [LMX adapter: geo.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4110) · [rtree.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-73) · [LMX adapter: geo.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4110)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

rtree_search выполняет поиск в дереве и перебирает каждый элемент, пересекающий предоставленный прямоугольник.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `const: @struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const: @double` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const: @double` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `iter` | `rtree_search_iter_callback` | Обработчик получения каждого выбранного прямоугольника и объекта; ложь прекращает обход. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_search`](../geo.lm2#L4105):**

```lm2
geo.rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возврат false из iter остановит поиск.

</details>

**Реализация C:** [rtree.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-578)

Источник: [rtree.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-62) · [LMX adapter: geo.lm2:4091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4091) · [rtree.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-66) · [LMX adapter: geo.lm2:4091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4091)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)

<a id="scenario-more_science_rectangle_search"></a>
**Поиск объектов в прямоугольнике**

Вставим в R-дерево два прямоугольника с идентификаторами 7 и 9. Запрос [0.5,0.5]–[1.5,1.5] пересекает только первый; обратный вызов считает совпадения и их идентификаторы.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_rtree.lm2"

RectangleSearch:
    return: int
    run:
        tree :@geo.rtree\struct_rtree geo.rtree_new()
        standard.assert(tree != 0)
        [2]double:
            amin := [0, 0]
            amax := [1, 1]
            bmin := [3, 3]
            bmax := [4, 4]
            qmin := [0.5, 0.5]
            qmax := [1.5, 1.5]
        int:
            first := 7
            second := 9
        result :[2]int [0, 0]
        standard.assert(geo.rtree_insert(tree @amin[0] @amax[0] @first))
        standard.assert(geo.rtree_insert(tree @bmin[0] @bmax[0] @second))
        standard.assert(geo.rtree_count(tree) = 2)
        geo.rtree_search(tree @qmin[0] @qmax[0] geospatial_rtree.collectMatchedIds() @result[0])
        standard.assert(result[0] = 1 && result[1] = 7)
        geo.rtree_free(tree)
        standard.puts("R-tree: 2 objects; query matched ID 7")
        return: 0
```

В дереве два объекта, запрос возвращает один объект с идентификатором 7. Дерево хранит указатели на данные, поэтому локальные идентификаторы живут до его освобождения.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_28d05c0f42570c11"></a>
## `rtree_set_item_callbacks`

rtree_set_item_callbacks устанавливает клон элемента и бесплатные callback, которые будут вызываться внутри rtree при вставке и удалении элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `clone` | `rtree_set_item_callbacks_clone_callback` | Обработчик копирования объекта в принадлежащее дереву хранилище с сообщением об успехе копирования. † |
| `free` | `rtree_set_item_callbacks_free_callback` | Обработчик освобождения объекта, когда дерево перестаёт его хранить. † |

```c
void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_set_item_callbacks`](../geo.lm2#L4213):**

```lm2
geo.rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эти callback не являются обязательными, но могут потребоваться программам, которым требуется поддержка копирования при записи с помощью function rtree_clone.

function клонирования должна возвращать true, если клонирование удалось, или false, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-474)

Источник: [rtree.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-30) · [LMX adapter: geo.lm2:4201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4201) · [rtree.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-38) · [LMX adapter: geo.lm2:4201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4201)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)


<a id="method-capi_12f5649112263d49"></a>
## `rtree_set_udata`

rtree_set_udata устанавливает пользовательские данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `udata` | `@` | Контекст приложения, сохраняемый для обработчиков копирования и освобождения объектов дерева. † |

```c
void rtree_set_udata ( struct rtree * tr , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_set_udata`](../geo.lm2#L4183):**

```lm2
geo.rtree\rtree_set_udata(input_tr input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать один раз после rtree_new() и использовать только для callback элементов, как определено в rtree_set_item_callbacks().

</details>

**Реализация C:** [rtree.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-131)

Источник: [rtree.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-42) · [LMX adapter: geo.lm2:4176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4176) · [rtree.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=ru#line-46) · [LMX adapter: geo.lm2:4176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-4176)

[По теме: Как spatial grids и R-trees находят близкие объекты](../../../../html/read.html?doc=html/reading/spatial-index.ru.md&lang=ru)
