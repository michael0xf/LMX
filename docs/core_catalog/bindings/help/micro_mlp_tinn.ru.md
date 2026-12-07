# micro_mlp:tinn — справка по методам

Закреплённая версия исходников: `pinned snapshot 2020-11-27`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nips` | `int` | — |
| `nhid` | `int` | — |
| `nops` | `int` | — |

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Native result:** `Tinn`.

**Форма вызова [`xtbuild`](../ml.lm2#L6969):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.Tinn` | — |

```c
void xtfree ( Tinn )
```

**Native result:** `void`.

**Форма вызова [`xtfree`](../ml.lm2#L6945):**

```lm2
ml\tinn\xtfree(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_micro_mlp_tinn_readonly_char_a1e8ea21e9` | — |

```c
Tinn xtload ( const char * path )
```

**Native result:** `Tinn`.

**Форма вызова [`xtload`](../ml.lm2#L6955):**

```lm2
ml\tinn\xtload(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `in` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |

```c
float * xtpredict ( Tinn , const float * in )
```

**Native result:** `float *`.

**Форма вызова [`xtpredict`](../ml.lm2#L6992):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `size` | `c.lmx_micro_mlp_tinn_readonly_int_a177cf1c4d` | — |

```c
void xtprint ( const float * arr , const int size )
```

Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

**Native result:** `void`.

**Форма вызова [`xtprint`](../ml.lm2#L7020):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `path` | `c.lmx_micro_mlp_tinn_readonly_char_a1e8ea21e9` | — |

```c
void xtsave ( Tinn , const char * path )
```

**Native result:** `void`.

**Форма вызова [`xtsave`](../ml.lm2#L6980):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `in` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `tg` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `rate` | `float` | — |

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Native result:** `float`.

**Форма вызова [`xttrain`](../ml.lm2#L7008):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
