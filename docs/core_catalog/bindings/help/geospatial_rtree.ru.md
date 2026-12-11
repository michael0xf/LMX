# geospatial:rtree — справка по методам

Закреплённая версия исходников: `0.6.1`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `rtree_count`

В пространственный индекс внесены два непересекающихся прямоугольника, от (0, 0) до (1, 1) и от (2, 2) до (3, 3). Узнаем размер индекса.

```lm2
IndexedObjects:
    @geo\rtree\const_struct_rtree: tree
    return: size_t
    run:
        return: geo\rtree\rtree_count(tree)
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

**Форма вызова [`rtree_clone`](../geo.lm2#L4335):**

```lm2
geo\rtree\rtree_clone(input_tr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция использует затенение/копирование при записи.

</details>

**Реализация C:** [rtree.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-792)

Источник: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_clone](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

rtree_count возвращает количество элементов в дереве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@const_struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |

**Тип результата LMX:** `size_t`.

```c
size_t rtree_count ( const struct rtree * tr )
```

**Нативный результат:** `size_t`.

**Форма вызова [`rtree_count`](../geo.lm2#L4324):**

```lm2
geo\rtree\rtree_count(input_tr)
```

**Реализация C:** [rtree.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-627)

Источник: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_count](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

rtree_delete удаляет элемент из дерева.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const_double_ptr` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const_double_ptr` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const_void_ptr` | Объект приложения для определения удаляемой записи по равенству указателя либо переданному сравнению. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_delete`](../geo.lm2#L4253):**

```lm2
geo\rtree\rtree_delete(input_tr input_min input_max input_data)
```

<a id="worked-capi_7a3095ca44af00de"></a>
**Пример на LMX · `rtree_delete`**

Сохраним ответ `rtree_delete` и отметим его в счётчике истинных ответов.

```lm2
int: matches 0
native_bool: flag geo\rtree\rtree_delete(tr min max data)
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

Источник: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_delete](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

rtree_delete_with_comparator удаляет элемент из дерева. При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется сравнение его данных с предоставленными данными с помощью function сравнения. Первый найденный элемент удаляется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const_double_ptr` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const_double_ptr` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const_void_ptr` | Объект приложения для определения удаляемой записи по равенству указателя либо переданному сравнению. † |
| `compare` | `rtree_delete_with_comparator_compare_callback` | Обработчик сравнения сохранённого кандидата с запрошенным для удаления объектом. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_delete_with_comparator`](../geo.lm2#L4236):**

```lm2
geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает false, если системе не хватает memory.

</details>

**Реализация C:** [rtree.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-784)

Источник: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_delete_with_comparator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)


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

**Форма вызова [`rtree_free`](../geo.lm2#L4344):**

```lm2
geo\rtree\rtree_free(input_tr)
```

**Реализация C:** [rtree.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-544)

Источник: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_free](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

rtree_insert вставляет элемент в дерево.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const_double_ptr` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const_double_ptr` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `data` | `const_void_ptr` | Указатель объекта приложения, связываемый со вставляемым ограничивающим прямоугольником. † |

**Тип результата LMX:** `native_bool`.

```c
bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Нативный результат:** `bool`.

**Форма вызова [`rtree_insert`](../geo.lm2#L4262):**

```lm2
geo\rtree\rtree_insert(input_tr input_min input_max input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция выполняет копию данных, на которые указывают второй и третий argument. R-дерево ожидает прямоугольник, который представляет собой два array двойных значений. Первые значения N соответствуют минимальному углу прямоугольника, а следующие значения N — максимальному углу прямоугольника, где N — количество измерений.

При вставке точек максимальные координаты не являются обязательными (устанавливаются на NULL).

Возвращает false, если системе не хватает memory.

</details>

**Реализация C:** [rtree.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-482)

Источник: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_insert](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)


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

**Форма вызова [`rtree_new`](../geo.lm2#L4313):**

```lm2
geo\rtree\rtree_new()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-470)

Источник: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_new](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)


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

**Форма вызова [`rtree_new_with_allocator`](../geo.lm2#L4181):**

```lm2
geo\rtree\rtree_new_with_allocator(input_malloc input_free)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-457)

Источник: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_new_with_allocator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)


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

**Форма вызова [`rtree_opt_relaxed_atomics`](../geo.lm2#L4350):**

```lm2
geo\rtree\rtree_opt_relaxed_atomics(input_tr)
```

**Реализация C:** [rtree.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-809)

Источник: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105) · [rtree.h:106](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_opt_relaxed_atomics](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)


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

**Форма вызова [`rtree_rect`](../geo.lm2#L4288):**

```lm2
geo\rtree\rtree_rect(input_tr input_min input_max)
```

**Реализация C:** [rtree.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-801)

Источник: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_rect](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

rtree_scan перебирает каждый элемент в дереве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@const_struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `iter` | `rtree_scan_iter_callback` | Обработчик получения каждого выбранного прямоугольника и объекта; ложь прекращает обход. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_scan`](../geo.lm2#L4213):**

```lm2
geo\rtree\rtree_scan(input_tr input_iter input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возврат false из iter остановит сканирование.

</details>

**Реализация C:** [rtree.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-617)

Источник: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_scan](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

rtree_search выполняет поиск в дереве и перебирает каждый элемент, пересекающий предоставленный прямоугольник.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tr` | `@const_struct_rtree` | Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения. † |
| `min` | `const_double_ptr` | Минимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `max` | `const_double_ptr` | Максимальная координата по каждой оси прямоугольника объекта либо поиска. † |
| `iter` | `rtree_search_iter_callback` | Обработчик получения каждого выбранного прямоугольника и объекта; ложь прекращает обход. † |
| `udata` | `@` | Контекст приложения, передаваемый обработчику обхода либо сравнения. † |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Нативный результат:** `void`.

**Форма вызова [`rtree_search`](../geo.lm2#L4199):**

```lm2
geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возврат false из iter остановит поиск.

</details>

**Реализация C:** [rtree.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-578)

Источник: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_search](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

<a id="scenario-more_science_rectangle_search"></a>
**Поиск объектов в прямоугольнике**

Вставим в R-дерево два прямоугольника с идентификаторами 7 и 9. Запрос [0.5,0.5]–[1.5,1.5] пересекает только первый; обратный вызов считает совпадения и их идентификаторы.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_rtree.lm2"

RectangleSearch:
    return: int
    run:
        @geo\rtree\struct_rtree: tree geo\rtree_new()
        Standard\assert(tree != 0)
        [2]double: amin [0, 0]
        [2]double: amax [1, 1]
        [2]double: bmin [3, 3]
        [2]double: bmax [4, 4]
        [2]double: qmin [0.5, 0.5]
        [2]double: qmax [1.5, 1.5]
        int: first 7
        int: second 9
        [2]int: result [0, 0]
        Standard\assert(geo\rtree_insert(tree @amin[0] @amax[0] @first))
        Standard\assert(geo\rtree_insert(tree @bmin[0] @bmax[0] @second))
        Standard\assert(geo\rtree_count(tree) = 2)
        geo\rtree_search(tree @qmin[0] @qmax[0] RtreeNative\collectMatchedIds() @result[0])
        Standard\assert(result[0] = 1 && result[1] = 7)
        geo\rtree_free(tree)
        Standard\puts("R-tree: 2 objects; query matched ID 7")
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

**Форма вызова [`rtree_set_item_callbacks`](../geo.lm2#L4303):**

```lm2
geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эти callback не являются обязательными, но могут потребоваться программам, которым требуется поддержка копирования при записи с помощью function rtree_clone.

function клонирования должна возвращать true, если клонирование удалось, или false, если в системе недостаточно memory.

</details>

**Реализация C:** [rtree.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-474)

Источник: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_set_item_callbacks](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)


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

**Форма вызова [`rtree_set_udata`](../geo.lm2#L4274):**

```lm2
geo\rtree\rtree_set_udata(input_tr input_udata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать один раз после rtree_new() и использовать только для callback элементов, как определено в rtree_set_item_callbacks().

</details>

**Реализация C:** [rtree.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=ru#line-131)

Источник: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: R-дерево (структура данных)](https://ru.wikipedia.org/wiki/R-%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE_%28%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: rtree: rtree_set_udata](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)
