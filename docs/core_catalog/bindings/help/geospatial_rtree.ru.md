# geospatial:rtree — справка по методам

Закреплённая версия исходников: `0.6.1`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e17f29fd21dfb122"></a>
## `rtree_clone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |

```c
struct rtree * rtree_clone ( struct rtree * tr )
```

rtree_clone мгновенно копирует btree.

Эта операция использует затенение/копирование при записи.

**Native result:** `struct rtree *`.

**Форма вызова:**

```lm2
geo\rtree\rtree_clone(tr := input_tr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `const struct rtree *` | Параметр исходного C-объявления. |

```c
size_t rtree_count ( const struct rtree * tr )
```

rtree_count возвращает количество элементов в дереве.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
geo\rtree\rtree_count(tr := input_tr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `min` | `const double *` | Параметр исходного C-объявления. |
| `max` | `const double *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

rtree_delete удаляет элемент из дерева.

При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется двоичное сравнение его данных с предоставленными данными. Первый найденный элемент удаляется.

Возвращает false, если системе не хватает memory.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\rtree\rtree_delete(tr := input_tr; min := input_min; max := input_max; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `min` | `const double *` | Параметр исходного C-объявления. |
| `max` | `const double *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `compare` | `int ( * ) ( const void * a , const void * b , void * udata )` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

rtree_delete_with_comparator удаляет элемент из дерева. При этом в дереве выполняется поиск элемента, содержащегося в предоставленном прямоугольнике, и выполняется сравнение его данных с предоставленными данными с помощью function сравнения. Первый найденный элемент удаляется.

Возвращает false, если системе не хватает memory.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\rtree\rtree_delete_with_comparator(tr := input_tr; min := input_min; max := input_max; data := input_data; compare := input_compare; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)


<a id="method-capi_249f3d97d609fe05"></a>
## `rtree_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |

```c
void rtree_free ( struct rtree * tr )
```

rtree_free освобождает rtree

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_free(tr := input_tr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `min` | `const double *` | Параметр исходного C-объявления. |
| `max` | `const double *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |

```c
bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )
```

rtree_insert вставляет элемент в дерево.

Эта операция выполняет копию данных, на которые указывают второй и третий argument. R-дерево ожидает прямоугольник, который представляет собой два array двойных значений. Первые значения N соответствуют минимальному углу прямоугольника, а следующие значения N — максимальному углу прямоугольника, где N — количество измерений.

При вставке точек максимальные координаты не являются обязательными (устанавливаются на NULL).

Возвращает false, если системе не хватает memory.

**Native result:** `bool`.

**Форма вызова:**

```lm2
geo\rtree\rtree_insert(tr := input_tr; min := input_min; max := input_max; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)


<a id="method-capi_ccc9036738a89c4a"></a>
## `rtree_new`

### Аргументы

Без аргументов.

```c
struct rtree * rtree_new ( void )
```

rtree_new возвращает новое дерево.

Возвращает NULL, если в системе недостаточно memory.

**Native result:** `struct rtree *`.

**Форма вызова:**

```lm2
geo\rtree\rtree_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)


<a id="method-capi_5fe0027fb179e342"></a>
## `rtree_new_with_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `malloc` | `void * ( * ) ( size_t )` | Параметр исходного C-объявления. |
| `free` | `void ( * ) ( void * )` | Параметр исходного C-объявления. |

```c
struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )
```

rtree_new возвращает новое дерево с использованием специального allocator.

Возвращает NULL, если в системе недостаточно memory.

**Native result:** `struct rtree *`.

**Форма вызова:**

```lm2
geo\rtree\rtree_new_with_allocator(malloc := input_malloc; free := input_free)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)


<a id="method-capi_2a90151301899328"></a>
## `rtree_opt_relaxed_atomics`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |

```c
void rtree_opt_relaxed_atomics ( struct rtree * tr )
```

устарел

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_opt_relaxed_atomics(tr := input_tr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105) · [rtree.h:106](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)


<a id="method-capi_2c0a805aa5987e82"></a>
## `rtree_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `min` | `double *` | Параметр исходного C-объявления. |
| `max` | `double *` | Параметр исходного C-объявления. |

```c
void rtree_rect ( struct rtree * tr , double * min , double * max )
```

rtree_rect возвращает MBR.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_rect(tr := input_tr; min := input_min; max := input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `const struct rtree *` | Параметр исходного C-объявления. |
| `iter` | `bool ( * ) ( const double * min , const double * max , const void * data , void * udata )` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_scan перебирает каждый элемент в дереве.

Возврат false из iter остановит сканирование.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_scan(tr := input_tr; iter := input_iter; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `const struct rtree *` | Параметр исходного C-объявления. |
| `min` | `const double *` | Параметр исходного C-объявления. |
| `max` | `const double *` | Параметр исходного C-объявления. |
| `iter` | `bool ( * ) ( const double * min , const double * max , const void * data , void * udata )` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_search выполняет поиск в дереве и перебирает каждый элемент, пересекающий предоставленный прямоугольник.

Возврат false из iter остановит поиск.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_search(tr := input_tr; min := input_min; max := input_max; iter := input_iter; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)


<a id="method-capi_28d05c0f42570c11"></a>
## `rtree_set_item_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `clone` | `bool ( * ) ( const void * item , void * * into , void * udata )` | Параметр исходного C-объявления. |
| `free` | `void ( * ) ( const void * item , void * udata )` | Параметр исходного C-объявления. |

```c
void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )
```

rtree_set_item_callbacks устанавливает клон элемента и бесплатные callback, которые будут вызываться внутри rtree при вставке и удалении элементов.

Эти callback не являются обязательными, но могут потребоваться программам, которым требуется поддержка копирования при записи с помощью function rtree_clone.

function клонирования должна возвращать true, если клонирование удалось, или false, если в системе недостаточно memory.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_set_item_callbacks(tr := input_tr; clone := input_clone; free := input_free)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)


<a id="method-capi_12f5649112263d49"></a>
## `rtree_set_udata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tr` | `struct rtree *` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
void rtree_set_udata ( struct rtree * tr , void * udata )
```

rtree_set_udata устанавливает пользовательские данные.

Его следует вызывать один раз после rtree_new() и использовать только для callback элементов, как определено в rtree_set_item_callbacks().

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\rtree\rtree_set_udata(tr := input_tr; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)
