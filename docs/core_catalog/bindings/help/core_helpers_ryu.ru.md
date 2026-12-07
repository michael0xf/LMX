# core_helpers:ryu — справка по методам

Закреплённая версия исходников: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_11025e2f6345f24a"></a>
## `d2exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |

```c
char * d2exp ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Форма вызова [`d2exp`](../text.lm2#L7065):**

```lm2
text\ryu\d2exp(input_d input_precision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77ce8f061c5aaffe"></a>
## `d2exp_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |
| `result` | `@char` | — |

```c
void d2exp_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Форма вызова [`d2exp_buffered`](../text.lm2#L7104):**

```lm2
text\ryu\d2exp_buffered(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdbcbe22a8a84fae"></a>
## `d2exp_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |
| `result` | `@char` | — |

```c
int d2exp_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Форма вызова [`d2exp_buffered_n`](../text.lm2#L7085):**

```lm2
text\ryu\d2exp_buffered_n(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5fb26a82ffe72f5"></a>
## `d2fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |

```c
char * d2fixed ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Форма вызова [`d2fixed`](../text.lm2#L7071):**

```lm2
text\ryu\d2fixed(input_d input_precision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72fc51554d93895d"></a>
## `d2fixed_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |
| `result` | `@char` | — |

```c
void d2fixed_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Форма вызова [`d2fixed_buffered`](../text.lm2#L7111):**

```lm2
text\ryu\d2fixed_buffered(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_186a896bcd88ac05"></a>
## `d2fixed_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | — |
| `precision` | `c.uint32_t` | — |
| `result` | `@char` | — |

```c
int d2fixed_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Форма вызова [`d2fixed_buffered_n`](../text.lm2#L7092):**

```lm2
text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd0a3185c5797f11"></a>
## `d2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | — |

```c
char * d2s ( double f )
```

**Native result:** `char *`.

**Форма вызова [`d2s`](../text.lm2#L7043):**

```lm2
text\ryu\d2s(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff5cc0f5708b61df"></a>
## `d2s_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | — |
| `result` | `@char` | — |

```c
void d2s_buffered ( double f , char * result )
```

**Native result:** `void`.

**Форма вызова [`d2s_buffered`](../text.lm2#L7133):**

```lm2
text\ryu\d2s_buffered(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03546f11cfae0158"></a>
## `d2s_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | — |
| `result` | `@char` | — |

```c
int d2s_buffered_n ( double f , char * result )
```

**Native result:** `int`.

**Форма вызова [`d2s_buffered_n`](../text.lm2#L7123):**

```lm2
text\ryu\d2s_buffered_n(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21c07d03e1e746aa"></a>
## `f2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | — |

```c
char * f2s ( float f )
```

**Native result:** `char *`.

**Форма вызова [`f2s`](../text.lm2#L7053):**

```lm2
text\ryu\f2s(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8caf7ed9e43a3908"></a>
## `f2s_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | — |
| `result` | `@char` | — |

```c
void f2s_buffered ( float f , char * result )
```

**Native result:** `void`.

**Форма вызова [`f2s_buffered`](../text.lm2#L7155):**

```lm2
text\ryu\f2s_buffered(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f03718d55ca214de"></a>
## `f2s_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | — |
| `result` | `@char` | — |

```c
int f2s_buffered_n ( float f , char * result )
```

**Native result:** `int`.

**Форма вызова [`f2s_buffered_n`](../text.lm2#L7145):**

```lm2
text\ryu\f2s_buffered_n(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
