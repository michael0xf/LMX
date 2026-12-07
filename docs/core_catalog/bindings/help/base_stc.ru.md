# base:stc — справка по методам

Закреплённая версия исходников: `5.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_9130f56d572409ce"></a>
## `GetSystemTimeAsFileTime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `struct _FILETIME *` | Параметр исходного C-объявления. |

```c
_c_LINKC void GetSystemTimeAsFileTime ( struct _FILETIME * )
```

**Native result:** `_c_LINKC void`.

**Форма вызова:**

```lm2
seq\stc\GetSystemTimeAsFileTime(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_814d56ceb7aedb7d"></a>
## `Sleep`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `unsigned long` | Параметр исходного C-объявления. |

```c
_c_LINKC void Sleep ( unsigned long )
```

**Native result:** `_c_LINKC void`.

**Форма вызова:**

```lm2
seq\stc\Sleep(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38783cc945abaa7f"></a>
## `c_basehash_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const void *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE size_t c_basehash_n ( const void * key , isize len )
```

Общие function

**Native result:** `STC_INLINE size_t`.

**Форма вызова:**

```lm2
seq\stc\c_basehash_n(key := input_key; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.h:238](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L238) · [common.h:240](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L240)


<a id="method-capi_51fdf6d81b52c5ca"></a>
## `c_hash_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const void *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE size_t c_hash_n ( const void * key , isize len )
```

**Native result:** `STC_INLINE size_t`.

**Форма вызова:**

```lm2
seq\stc\c_hash_n(key := input_key; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.h:254](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df58763885a12638"></a>
## `c_hash_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE size_t c_hash_str ( const char * str )
```

**Native result:** `STC_INLINE size_t`.

**Форма вызова:**

```lm2
seq\stc\c_hash_str(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.h:263](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0053192868758f75"></a>
## `c_next_pow2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE isize c_next_pow2 ( isize n )
```

получить следующую степень двойки

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\c_next_pow2(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)


<a id="method-capi_661e888bfe3d7e20"></a>
## `c_popcount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `uintptr_t` | Параметр исходного C-объявления. |

```c
STC_INLINE int c_popcount ( uintptr_t x )
```

Аналогично boost::dynamic_bitset / std::bitset

#include <stdio.h>
#include "cbits.h"

int main(void) { cbits bset = cbits_with_size(23, true); cbits_reset(&bset, 9);
cbits_resize(&bset, 43, ложь);

printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); puts("");
cbits_set(&bset, 28);
cbits_resize(&bset, 77, правда); cbits_resize(&bset, 93, ложь); cbits_resize(&bset, 102, правда); cbits_set_value(&bset, 99, ложь);

printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); ставит("");

cbits_drop(&bset); }

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\c_popcount(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)


<a id="method-capi_1551b2ca9031f033"></a>
## `c_strnstrn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `slen` | `isize` | Параметр исходного C-объявления. |
| `needle` | `const char *` | Параметр исходного C-объявления. |
| `nlen` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE char * c_strnstrn ( const char * str , isize slen , const char * needle , isize nlen )
```

**Native result:** `STC_INLINE char *`.

**Форма вызова:**

```lm2
seq\stc\c_strnstrn(str := input_str; slen := input_slen; needle := input_needle; nlen := input_nlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7675553e296f0df"></a>
## `cbits_clone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `other` | `cbits` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits cbits_clone ( cbits other )
```

**Native result:** `STC_INLINE cbits`.

**Форма вызова:**

```lm2
seq\stc\cbits_clone(other := input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ae857ae22428f05"></a>
## `cbits_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |
| `other` | `const cbits *` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits * cbits_copy ( cbits * self , const cbits * other )
```

**Native result:** `STC_INLINE cbits *`.

**Форма вызова:**

```lm2
seq\stc\cbits_copy(self := input_self; other := input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44a79a73547eb73d"></a>
## `cbits_drop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |

```c
STC_INLINE void cbits_drop ( cbits * self )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\cbits_drop(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f95f33144e9950e9"></a>
## `cbits_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits cbits_move ( cbits * self )
```

**Native result:** `STC_INLINE cbits`.

**Форма вызова:**

```lm2
seq\stc\cbits_move(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_689b62b5f0aafd67"></a>
## `cbits_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |
| `size` | `const isize` | Параметр исходного C-объявления. |
| `value` | `const bool` | Параметр исходного C-объявления. |

```c
STC_INLINE bool cbits_resize ( cbits * self , const isize size , const bool value )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\cbits_resize(self := input_self; size := input_size; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fdef4e120a886653"></a>
## `cbits_set_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |
| `value` | `const bool` | Параметр исходного C-объявления. |

```c
STC_INLINE void cbits_set_all ( cbits * self , const bool value )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\cbits_set_all(self := input_self; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:200](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15f6c44e5086d162"></a>
## `cbits_set_pattern`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |
| `pattern` | `const uintptr_t` | Параметр исходного C-объявления. |

```c
STC_INLINE void cbits_set_pattern ( cbits * self , const uintptr_t pattern )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\cbits_set_pattern(self := input_self; pattern := input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:201](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19dd638b323e7de6"></a>
## `cbits_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const cbits *` | Параметр исходного C-объявления. |

```c
STC_INLINE isize cbits_size ( const cbits * self )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\cbits_size(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_114a3aa02750057c"></a>
## `cbits_take`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `cbits *` | Параметр исходного C-объявления. |
| `other` | `cbits` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits * cbits_take ( cbits * self , cbits other )
```

**Native result:** `STC_INLINE cbits *`.

**Форма вызова:**

```lm2
seq\stc\cbits_take(self := input_self; other := input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35d64d94bfc95728"></a>
## `cbits_with_pattern`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `const isize` | Параметр исходного C-объявления. |
| `pattern` | `const uintptr_t` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits cbits_with_pattern ( const isize size , const uintptr_t pattern )
```

**Native result:** `STC_INLINE cbits`.

**Форма вызова:**

```lm2
seq\stc\cbits_with_pattern(size := input_size; pattern := input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea60dd8195a9ff88"></a>
## `cbits_with_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `const isize` | Параметр исходного C-объявления. |
| `value` | `const bool` | Параметр исходного C-объявления. |

```c
STC_INLINE cbits cbits_with_size ( const isize size , const bool value )
```

**Native result:** `STC_INLINE cbits`.

**Форма вызова:**

```lm2
seq\stc\cbits_with_size(size := input_size; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea927c0bef9072f1"></a>
## `cco_make_timer_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sec` | `double` | Параметр исходного C-объявления. |

```c
static inline cco_timer cco_make_timer_sec ( double sec )
```

**Native result:** `cco_timer`.

**Форма вызова:**

```lm2
seq\stc\cco_make_timer_sec(sec := input_sec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:405](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf8202c195d3cbf8"></a>
## `cco_restart_timer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `cco_timer *` | Параметр исходного C-объявления. |

```c
static inline void cco_restart_timer ( cco_timer * tm )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stc\cco_restart_timer(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3d1291644c6a3f8"></a>
## `cco_sleep_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sec` | `double` | Параметр исходного C-объявления. |

```c
static inline void cco_sleep_sec ( double sec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stc\cco_sleep_sec(sec := input_sec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36502cebfb22ad23"></a>
## `cco_start_timer_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `cco_timer *` | Параметр исходного C-объявления. |
| `sec` | `double` | Параметр исходного C-объявления. |

```c
static inline void cco_start_timer_sec ( cco_timer * tm , double sec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stc\cco_start_timer_sec(tm := input_tm; sec := input_sec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74261830af78f0a6"></a>
## `cco_taskrunner`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `co` | `struct cco_taskrunner *` | Параметр исходного C-объявления. |

```c
extern int cco_taskrunner ( struct cco_taskrunner * co )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
seq\stc\cco_taskrunner(co := input_co)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5dce750745df44fd"></a>
## `cco_time`

### Аргументы

Без аргументов.

```c
static inline double cco_time ( void )
```

64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

**Native result:** `double`.

**Форма вызова:**

```lm2
seq\stc\cco_time()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378) · [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)


<a id="method-capi_283d1f997ad006b6"></a>
## `cco_timer_elapsed_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `cco_timer *` | Параметр исходного C-объявления. |

```c
static inline double cco_timer_elapsed_sec ( cco_timer * tm )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
seq\stc\cco_timer_elapsed_sec(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9849480239cc5025"></a>
## `cco_timer_expired`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `cco_timer *` | Параметр исходного C-объявления. |

```c
static inline bool cco_timer_expired ( cco_timer * tm )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
seq\stc\cco_timer_expired(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c101cba45f4f8ac1"></a>
## `cco_timer_remaining_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tm` | `cco_timer *` | Параметр исходного C-объявления. |

```c
static inline double cco_timer_remaining_sec ( cco_timer * tm )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
seq\stc\cco_timer_remaining_sec(tm := input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e923c076bc8143ea"></a>
## `coption_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opt` | `coption *` | выход; должен быть инициализирован coption_init() при первом вызове |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `char * [ ]` | Параметр исходного C-объявления. |
| `shortopts` | `const char *` | Параметр исходного C-объявления. |
| `longopts` | `const coption_long *` | Параметр исходного C-объявления. |

```c
static int coption_get ( coption * opt , int argc , char * argv [ ] , const char * shortopts , const coption_long * longopts )
```

**Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

**Форма вызова:**

```lm2
seq\stc\coption_get(opt := input_opt; argc := input_argc; argv := input_argv; shortopts := input_shortopts; longopts := input_longopts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)


<a id="method-capi_f228e61d8d6ee2da"></a>
## `coption_init`

### Аргументы

Без аргументов.

```c
static inline coption coption_init ( void )
```

**Native result:** `coption`.

**Форма вызова:**

```lm2
seq\stc\coption_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f805820a4f496ba2"></a>
## `coption_permute_`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `argv` | `char * [ ]` | Параметр исходного C-объявления. |
| `j` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void coption_permute_ ( char * argv [ ] , int j , int n )
```

переместить argv[j] на n элементов влево

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stc\coption_permute_(argv := input_argv; j := input_j; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)


<a id="method-capi_588cc6a864b59ec6"></a>
## `crand32_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `uint32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE crand32 crand32_from ( uint32_t seed )
```

**Native result:** `STC_INLINE crand32`.

**Форма вызова:**

```lm2
seq\stc\crand32_from(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:185](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba45c3005f8eb2ca"></a>
## `crand32_make_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `low` | `int32_t` | Параметр исходного C-объявления. |
| `high` | `int32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE crand32_uniform_dist crand32_make_uniform ( int32_t low , int32_t high )
```

**Native result:** `STC_INLINE crand32_uniform_dist`.

**Форма вызова:**

```lm2
seq\stc\crand32_make_uniform(low := input_low; high := input_high)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:202](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69c44d1a57682945"></a>
## `crand32_real`

### Аргументы

Без аргументов.

```c
STC_INLINE double crand32_real ( void )
```

**Native result:** `STC_INLINE double`.

**Форма вызова:**

```lm2
seq\stc\crand32_real()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [random.h:191](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1d020e6e48bc2c1"></a>
## `crand32_real_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand32 *` | Параметр исходного C-объявления. |
| `stream` | `uint32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE double crand32_real_r ( crand32 * rng , uint32_t stream )
```

**Native result:** `STC_INLINE double`.

**Форма вызова:**

```lm2
seq\stc\crand32_real_r(rng := input_rng; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:174](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a502f5810dcd5c8a"></a>
## `crand32_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `uint32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE void crand32_seed ( uint32_t seed )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\crand32_seed(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:182](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2db2a89c1ea677e6"></a>
## `crand32_seed_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand32 *` | Параметр исходного C-объявления. |
| `seed` | `uint32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE void crand32_seed_r ( crand32 * rng , uint32_t seed )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\crand32_seed_r(rng := input_rng; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dada9cb43f6a0463"></a>
## `crand32_uint`

### Аргументы

Без аргументов.

```c
STC_INLINE uint32_t crand32_uint ( void )
```

**Native result:** `STC_INLINE uint32_t`.

**Форма вызова:**

```lm2
seq\stc\crand32_uint()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [random.h:188](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_077602592beeda33"></a>
## `crand32_uint_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand32 *` | Параметр исходного C-объявления. |
| `stream` | `uint32_t` | Параметр исходного C-объявления. |

```c
STC_INLINE uint32_t crand32_uint_r ( crand32 * rng , uint32_t stream )
```

Минимальная длина периода 2^32 для каждого stream. 2^31 stream (только нечетные числа)

**Native result:** `STC_INLINE uint32_t`.

**Форма вызова:**

```lm2
seq\stc\crand32_uint_r(rng := input_rng; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L164) · [random.h:165](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)


<a id="method-capi_434330eb371ca80d"></a>
## `crand32_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `crand32_uniform_dist *` | Параметр исходного C-объявления. |

```c
STC_INLINE int64_t crand32_uniform ( crand32_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Форма вызова:**

```lm2
seq\stc\crand32_uniform(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:217](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0ff6eab63085cf2"></a>
## `crand32_uniform_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand32 *` | Параметр исходного C-объявления. |
| `stream` | `uint32_t` | Параметр исходного C-объявления. |
| `d` | `crand32_uniform_dist *` | Параметр исходного C-объявления. |

```c
STC_INLINE int32_t crand32_uniform_r ( crand32 * rng , uint32_t stream , crand32_uniform_dist * d )
```

**Native result:** `STC_INLINE int32_t`.

**Форма вызова:**

```lm2
seq\stc\crand32_uniform_r(rng := input_rng; stream := input_stream; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baf3789147a850db"></a>
## `crand64_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `uint64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE crand64 crand64_from ( uint64_t seed )
```

**Native result:** `STC_INLINE crand64`.

**Форма вызова:**

```lm2
seq\stc\crand64_from(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97f2b1aa7b0b2db4"></a>
## `crand64_make_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `low` | `int64_t` | Параметр исходного C-объявления. |
| `high` | `int64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE crand64_uniform_dist crand64_make_uniform ( int64_t low , int64_t high )
```

**Native result:** `STC_INLINE crand64_uniform_dist`.

**Форма вызова:**

```lm2
seq\stc\crand64_make_uniform(low := input_low; high := input_high)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:119](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79bc13c6d1ef2fbe"></a>
## `crand64_normal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `crand64_normal_dist *` | Параметр исходного C-объявления. |

```c
STC_API double crand64_normal ( crand64_normal_dist * d )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
seq\stc\crand64_normal(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dd2972a7f0ae055"></a>
## `crand64_normal_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand64 *` | Параметр исходного C-объявления. |
| `stream` | `uint64_t` | Параметр исходного C-объявления. |
| `d` | `crand64_normal_dist *` | Параметр исходного C-объявления. |

```c
STC_API double crand64_normal_r ( crand64 * rng , uint64_t stream , crand64_normal_dist * d )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
seq\stc\crand64_normal_r(rng := input_rng; stream := input_stream; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7aff763c7397aa02"></a>
## `crand64_real`

### Аргументы

Без аргументов.

```c
STC_INLINE double crand64_real ( void )
```

**Native result:** `STC_INLINE double`.

**Форма вызова:**

```lm2
seq\stc\crand64_real()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [random.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94196b470a5677e0"></a>
## `crand64_real_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand64 *` | Параметр исходного C-объявления. |
| `stream` | `uint64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE double crand64_real_r ( crand64 * rng , uint64_t stream )
```

**Native result:** `STC_INLINE double`.

**Форма вызова:**

```lm2
seq\stc\crand64_real_r(rng := input_rng; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:91](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e08cc81b5c9709b"></a>
## `crand64_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `uint64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE void crand64_seed ( uint64_t seed )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\crand64_seed(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42d1258d700e3319"></a>
## `crand64_seed_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand64 *` | Параметр исходного C-объявления. |
| `seed` | `uint64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE void crand64_seed_r ( crand64 * rng , uint64_t seed )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\crand64_seed_r(rng := input_rng; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_705e426e5cdd70df"></a>
## `crand64_uint`

### Аргументы

Без аргументов.

```c
STC_INLINE uint64_t crand64_uint ( void )
```

**Native result:** `STC_INLINE uint64_t`.

**Форма вызова:**

```lm2
seq\stc\crand64_uint()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [random.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0453ddda334a88dd"></a>
## `crand64_uint_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand64 *` | Параметр исходного C-объявления. |
| `stream` | `uint64_t` | Параметр исходного C-объявления. |

```c
STC_INLINE uint64_t crand64_uint_r ( crand64 * rng , uint64_t stream )
```

Минимальная длина периода 2^64 для каждого stream. 2^63 stream (только нечетные числа)

**Native result:** `STC_INLINE uint64_t`.

**Форма вызова:**

```lm2
seq\stc\crand64_uint_r(rng := input_rng; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:81](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L81) · [random.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)


<a id="method-capi_011466c0fa53977e"></a>
## `crand64_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `crand64_uniform_dist *` | Параметр исходного C-объявления. |

```c
STC_INLINE int64_t crand64_uniform ( crand64_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Форма вызова:**

```lm2
seq\stc\crand64_uniform(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e00bcec216e13b67"></a>
## `crand64_uniform_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rng` | `crand64 *` | Параметр исходного C-объявления. |
| `stream` | `uint64_t` | Параметр исходного C-объявления. |
| `d` | `crand64_uniform_dist *` | Параметр исходного C-объявления. |

```c
STC_INLINE int64_t crand64_uniform_r ( crand64 * rng , uint64_t stream , crand64_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Форма вызова:**

```lm2
seq\stc\crand64_uniform_r(rng := input_rng; stream := input_stream; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [random.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db858b3d4647e394"></a>
## `cregex_captures`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |

```c
int cregex_captures ( const cregex * re )
```

количество групп захвата в шаблоне регулярного выражения, исключая захват полного совпадения (0)

**Native result:** `int`.

**Форма вызова:**

```lm2
seq\stc\cregex_captures(re := input_re)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L108) · [cregex.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L109)


<a id="method-capi_3ec8f060c162d032"></a>
## `cregex_compile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `cregex *` | Параметр исходного C-объявления. |
| `pattern` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE int cregex_compile ( cregex * re , const char * pattern )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\cregex_compile(re := input_re; pattern := input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d90cde3232737fe3"></a>
## `cregex_compile_pro`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `cregex *` | Параметр исходного C-объявления. |
| `pattern` | `const char *` | Параметр исходного C-объявления. |
| `cflags` | `int` | Параметр исходного C-объявления. |

```c
int cregex_compile_pro ( cregex * re , const char * pattern , int cflags )
```

скомпилировать регулярное выражение по шаблону. в случае сбоя верните CREG_OK или отрицательный error code.

-------------------------------------------------------------- API function

**Native result:** `int`.

**Форма вызова:**

```lm2
seq\stc\cregex_compile_pro(re := input_re; pattern := input_pattern; cflags := input_cflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex_prv.c:1271](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/priv/cregex_prv.c#L1271) · [cregex.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L92) · [cregex.h:93](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L93)


<a id="method-capi_2b33d15869e33f3d"></a>
## `cregex_drop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `cregex *` | Параметр исходного C-объявления. |

```c
void cregex_drop ( cregex * re )
```

уничтожить регулярное выражение

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\stc\cregex_drop(re := input_re)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:162](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L162) · [cregex.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L163)


<a id="method-capi_fe2b003e6a69ce59"></a>
## `cregex_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE cregex cregex_from ( const char * pattern )
```

**Native result:** `STC_INLINE cregex`.

**Форма вызова:**

```lm2
seq\stc\cregex_from(pattern := input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:104](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a445887439b85bbc"></a>
## `cregex_is_match`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool cregex_is_match ( const cregex * re , const char * input )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\cregex_is_match(re := input_re; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b5387cc6267165d"></a>
## `cregex_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const char *` | Параметр исходного C-объявления. |
| `cflags` | `int` | Параметр исходного C-объявления. |

```c
STC_INLINE cregex cregex_make ( const char * pattern , int cflags )
```

построить и вернуть регулярное выражение из шаблона. в случае сбоя верните CREG_OK или отрицательный error code.

**Native result:** `STC_INLINE cregex`.

**Форма вызова:**

```lm2
seq\stc\cregex_make(pattern := input_pattern; cflags := input_cflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:98](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L98) · [cregex.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L99)


<a id="method-capi_dd4c6120768043c4"></a>
## `cregex_match`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |

```c
STC_INLINE int cregex_match ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match(re := input_re; input := input_input; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:120](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a4e35cc19ed9451"></a>
## `cregex_match_aio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const char *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |

```c
int cregex_match_aio ( const char * pattern , const char * input , csview match [ ] )
```

сопоставить + скомпилировать шаблон RE

**Native result:** `int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match_aio(pattern := input_pattern; input := input_input; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:138](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L138) · [cregex.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L139)


<a id="method-capi_e29bd49cbf965bf6"></a>
## `cregex_match_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |

```c
STC_INLINE int cregex_match_next ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match_next(re := input_re; input := input_input; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:134](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c712bd4a776fdb20"></a>
## `cregex_match_next_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `csview` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |

```c
STC_INLINE int cregex_match_next_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match_next_sv(re := input_re; input := input_input; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30b65a9b776c12cd"></a>
## `cregex_match_pro`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |
| `mflags` | `int` | Параметр исходного C-объявления. |

```c
int cregex_match_pro ( const cregex * re , const char * input , csview match [ ] , int mflags )
```

верните CREG_OK, CREG_NOMATCH  или CREG_MATCHERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match_pro(re := input_re; input := input_input; match := input_match; mflags := input_mflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:112](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L112) · [cregex.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L113)


<a id="method-capi_6f699756a2a890e5"></a>
## `cregex_match_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `csview` | Параметр исходного C-объявления. |
| `match` | `csview [ ]` | Параметр исходного C-объявления. |

```c
STC_INLINE int cregex_match_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\cregex_match_sv(re := input_re; input := input_input; match := input_match)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:115](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfab0a381cc59115"></a>
## `cregex_replace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `replace` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE cstr cregex_replace ( const cregex * re , const char * input , const char * replace )
```

замените ввод const char* на замену, используя шаблон регулярного выражения

**Native result:** `STC_INLINE cstr`.

**Форма вызова:**

```lm2
seq\stc\cregex_replace(re := input_re; input := input_input; replace := input_replace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:146](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L146) · [cregex.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L147)


<a id="method-capi_47e226c366e5bcec"></a>
## `cregex_replace_aio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const char *` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `replace` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE cstr cregex_replace_aio ( const char * pattern , const char * input , const char * replace )
```

**Native result:** `STC_INLINE cstr`.

**Форма вызова:**

```lm2
seq\stc\cregex_replace_aio(pattern := input_pattern; input := input_input; replace := input_replace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8713da8435ae9b33"></a>
## `cregex_replace_aio_pro`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const char *` | Параметр исходного C-объявления. |
| `input` | `csview` | Параметр исходного C-объявления. |
| `replace` | `const char *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |
| `transform` | `bool ( * ) ( int group , csview match , cstr * result )` | Параметр исходного C-объявления. |
| `crflags` | `int` | Параметр исходного C-объявления. |

```c
cstr cregex_replace_aio_pro ( const char * pattern , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int crflags )
```

заменить + скомпилировать шаблон RE и дополнительные argument

**Native result:** `cstr`.

**Форма вызова:**

```lm2
seq\stc\cregex_replace_aio_pro(pattern := input_pattern; input := input_input; replace := input_replace; count := input_count; transform := input_transform; crflags := input_crflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L153) · [cregex.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L154)


<a id="method-capi_9bc40a34a2ded929"></a>
## `cregex_replace_pro`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `re` | `const cregex *` | Параметр исходного C-объявления. |
| `input` | `csview` | Параметр исходного C-объявления. |
| `replace` | `const char *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |
| `transform` | `bool ( * ) ( int group , csview match , cstr * result )` | Параметр исходного C-объявления. |
| `rflags` | `int` | Параметр исходного C-объявления. |

```c
cstr cregex_replace_pro ( const cregex * re , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int rflags )
```

заменить ввод csview на замену, используя шаблон регулярного выражения

**Native result:** `cstr`.

**Форма вызова:**

```lm2
seq\stc\cregex_replace_pro(re := input_re; input := input_input; replace := input_replace; count := input_count; transform := input_transform; rflags := input_rflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cregex.h:142](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L142) · [cregex.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L143)


<a id="method-capi_d73ba06d5a316230"></a>
## `csview_advance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `it` | `csview_iter` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |

```c
csview_iter csview_advance ( csview_iter it , isize u8pos )
```

csview — это строковое представление, не заканчивающееся нулем.

**Native result:** `csview_iter`.

**Форма вызова:**

```lm2
seq\stc\csview_advance(it := input_it; u8pos := input_u8pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L23) · [csview.h:36](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L36)


<a id="method-capi_3d136fae3eabdd3e"></a>
## `csview_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE csview_iter csview_begin ( const csview * self )
```

iterator utf8

**Native result:** `STC_INLINE csview_iter`.

**Форма вызова:**

```lm2
seq\stc\csview_begin(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L108) · [csview.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L109)


<a id="method-capi_01bb36a15bdac590"></a>
## `csview_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE void csview_clear ( csview * self )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\csview_clear(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:48](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b3d9d7666f1931d"></a>
## `csview_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const csview *` | Параметр исходного C-объявления. |
| `y` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE int csview_cmp ( const csview * x , const csview * y )
```

---- Вспомогательные function контейнера ----

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\csview_cmp(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L141) · [csview.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L143)


<a id="method-capi_d3f2372a5a2fcf13"></a>
## `csview_contains`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_contains ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_contains(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d64417bf3d54354"></a>
## `csview_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE csview_iter csview_end ( const csview * self )
```

**Native result:** `STC_INLINE csview_iter`.

**Форма вызова:**

```lm2
seq\stc\csview_end(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:114](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff9bba2b0e0578f8"></a>
## `csview_ends_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_ends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_ends_with(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:77](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15ed5985ac226be1"></a>
## `csview_eq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const csview *` | Параметр исходного C-объявления. |
| `y` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_eq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_eq(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04ddced93b6bd8e3"></a>
## `csview_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_equals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_equals(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:55](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24e075150bf3ea2e"></a>
## `csview_equals_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv1` | `csview` | Параметр исходного C-объявления. |
| `sv2` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_equals_sv ( csview sv1 , csview sv2 )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_equals_sv(sv1 := input_sv1; sv2 := input_sv2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:52](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20db4cab7d6d259c"></a>
## `csview_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE isize csview_find ( csview sv , const char * str )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\csview_find(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:66](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e7e1084a18d279c"></a>
## `csview_find_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `search` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE isize csview_find_sv ( csview sv , csview search )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\csview_find_sv(sv := input_sv; search := input_search)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:61](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d176f98dd5ad980"></a>
## `csview_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_from ( const char * str )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_from(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ca189933ffa8260"></a>
## `csview_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE size_t csview_hash ( const csview * self )
```

**Native result:** `STC_INLINE size_t`.

**Форма вызова:**

```lm2
seq\stc\csview_hash(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:58](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa601d4c0760af48"></a>
## `csview_icmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const csview *` | Параметр исходного C-объявления. |
| `y` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE int csview_icmp ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\csview_icmp(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc02524c840fca3a"></a>
## `csview_iends_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_iends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_iends_with(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:171](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9b68960329e4183"></a>
## `csview_ieq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const csview *` | Параметр исходного C-объявления. |
| `y` | `const csview *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_ieq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_ieq(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:160](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c8577a3577edfec"></a>
## `csview_iequals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_iequals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_iequals(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f771b71a4b7c883"></a>
## `csview_iequals_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv1` | `csview` | Параметр исходного C-объявления. |
| `sv2` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_iequals_sv ( csview sv1 , csview sv2 )
```

---- регистронезависимо ----

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_iequals_sv(sv1 := input_sv1; sv2 := input_sv2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:152](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L152) · [csview.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L154)


<a id="method-capi_b4c9b43d9ca46063"></a>
## `csview_is_empty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_is_empty ( csview sv )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_is_empty(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:50](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_657acf5241be31c7"></a>
## `csview_istarts_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_istarts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_istarts_with(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:166](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b872d8deb60c3d3c"></a>
## `csview_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `it` | `csview_iter *` | Параметр исходного C-объявления. |

```c
STC_INLINE void csview_next ( csview_iter * it )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\csview_next(it := input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:117](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b94c8d68fe07fb64"></a>
## `csview_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE isize csview_size ( csview sv )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\csview_size(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:49](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_387e1b17e88b626b"></a>
## `csview_slice`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `p1` | `isize` | Параметр исходного C-объявления. |
| `p2` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_slice ( csview sv , isize p1 , isize p2 )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_slice(sv := input_sv; p1 := input_p1; p2 := input_p2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_275877dc7eb8208f"></a>
## `csview_starts_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_starts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_starts_with(sv := input_sv; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:72](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_752c9c7fd337df97"></a>
## `csview_subview`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `pos` | `isize` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_subview ( csview sv , isize pos , isize len )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_subview(sv := input_sv; pos := input_pos; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_583fb1001eb866f5"></a>
## `csview_subview_pro`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `pos` | `isize` | Параметр исходного C-объявления. |
| `n` | `isize` | Параметр исходного C-объявления. |

```c
csview csview_subview_pro ( csview sv , isize pos , isize n )
```

**Native result:** `csview`.

**Форма вызова:**

```lm2
seq\stc\csview_subview_pro(sv := input_sv; pos := input_pos; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:37](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa7872e77a77c67f"></a>
## `csview_tail`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_tail ( csview sv , isize len )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_tail(sv := input_sv; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5fce2c51790b68de"></a>
## `csview_token`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `sep` | `const char *` | Параметр исходного C-объявления. |
| `pos` | `isize *` | Параметр исходного C-объявления. |

```c
csview csview_token ( csview sv , const char * sep , isize * pos )
```

**Native result:** `csview`.

**Форма вызова:**

```lm2
seq\stc\csview_token(sv := input_sv; sep := input_sep; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aec28bc82f1ddabd"></a>
## `csview_trim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_trim ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_trim(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_213874c493ba56e7"></a>
## `csview_trim_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_trim_end ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_trim_end(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c326b2858b44109e"></a>
## `csview_trim_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_trim_start ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_trim_start(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:96](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e643c6b67ea4204"></a>
## `csview_u8_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |

```c
csview_iter csview_u8_at ( csview sv , isize u8pos )
```

**Native result:** `csview_iter`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_at(sv := input_sv; u8pos := input_u8pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_745660c36cb4cebd"></a>
## `csview_u8_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |
| `u8len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_u8_from ( const char * str , isize u8pos , isize u8len )
```

utf8

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_from(str := input_str; u8pos := input_u8pos; u8len := input_u8len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L123) · [csview.h:124](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L124)


<a id="method-capi_4a7b1db97cc467fa"></a>
## `csview_u8_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE isize csview_u8_size ( csview sv )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_size(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:127](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_653e4eea2dc7f258"></a>
## `csview_u8_subview`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |
| `u8len` | `isize` | Параметр исходного C-объявления. |

```c
csview csview_u8_subview ( csview sv , isize u8pos , isize u8len )
```

**Native result:** `csview`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_subview(sv := input_sv; u8pos := input_u8pos; u8len := input_u8len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:39](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b3dbbcd329b9350"></a>
## `csview_u8_tail`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |
| `u8len` | `isize` | Параметр исходного C-объявления. |

```c
csview csview_u8_tail ( csview sv , isize u8len )
```

**Native result:** `csview`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_tail(sv := input_sv; u8len := input_u8len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cafc644f0651393"></a>
## `csview_u8_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sv` | `csview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool csview_u8_valid ( csview sv )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\csview_u8_valid(sv := input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:130](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e2d0ff770cd8847"></a>
## `csview_with_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `n` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview csview_with_n ( const char * str , isize n )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\csview_with_n(str := input_str; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [csview.h:45](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa707f0518b2dce5"></a>
## `zsview_advance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `it` | `zsview_iter` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview_iter zsview_advance ( zsview_iter it , isize u8pos )
```

**Native result:** `STC_INLINE zsview_iter`.

**Форма вызова:**

```lm2
seq\stc\zsview_advance(it := input_it; u8pos := input_u8pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:132](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bc26f6ed19700b1"></a>
## `zsview_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview_iter zsview_begin ( const zsview * self )
```

iterator utf8

**Native result:** `STC_INLINE zsview_iter`.

**Форма вызова:**

```lm2
seq\stc\zsview_begin(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:116](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L116) · [zsview.h:118](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L118)


<a id="method-capi_ae80b219be7f75b2"></a>
## `zsview_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE void zsview_clear ( zsview * self )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\zsview_clear(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_313a8960ccc33efe"></a>
## `zsview_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const zsview *` | Параметр исходного C-объявления. |
| `y` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE int zsview_cmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\zsview_cmp(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:144](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ddef91d1870be468"></a>
## `zsview_contains`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_contains ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_contains(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:56](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_189a69e58ea3202f"></a>
## `zsview_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview_iter zsview_end ( const zsview * self )
```

**Native result:** `STC_INLINE zsview_iter`.

**Форма вызова:**

```lm2
seq\stc\zsview_end(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:122](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a31a14c088f2437a"></a>
## `zsview_ends_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_ends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_ends_with(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:64](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de69d05c1d0a0a8b"></a>
## `zsview_eq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const zsview *` | Параметр исходного C-объявления. |
| `y` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_eq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_eq(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e8b8d2dc389e58d"></a>
## `zsview_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_equals ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_equals(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:46](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c22d142ffd86b50"></a>
## `zsview_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `search` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE isize zsview_find ( zsview zs , const char * search )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\zsview_find(zs := input_zs; search := input_search)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:51](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cc4a3f619bb1c22"></a>
## `zsview_from`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview zsview_from ( const char * str )
```

zsview — это строковое представление с нулевым завершением.

**Native result:** `STC_INLINE zsview`.

**Форма вызова:**

```lm2
seq\stc\zsview_from(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:24](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L24) · [zsview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L38)


<a id="method-capi_0997938dae921cc8"></a>
## `zsview_from_pos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `pos` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview zsview_from_pos ( zsview zs , isize pos )
```

**Native result:** `STC_INLINE zsview`.

**Форма вызова:**

```lm2
seq\stc\zsview_from_pos(zs := input_zs; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1eadc6a5e8253623"></a>
## `zsview_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `self` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE size_t zsview_hash ( const zsview * self )
```

---- Вспомогательные function контейнера ----

**Native result:** `STC_INLINE size_t`.

**Форма вызова:**

```lm2
seq\stc\zsview_hash(self := input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L139) · [zsview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)


<a id="method-capi_7dd94195be578dd7"></a>
## `zsview_icmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const zsview *` | Параметр исходного C-объявления. |
| `y` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE int zsview_icmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Форма вызова:**

```lm2
seq\stc\zsview_icmp(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:150](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a18c1cc8219d39cc"></a>
## `zsview_iends_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_iends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_iends_with(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42b2fbbd775bb905"></a>
## `zsview_ieq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `const zsview *` | Параметр исходного C-объявления. |
| `y` | `const zsview *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_ieq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_ieq(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1cafb48086e35fb"></a>
## `zsview_iequals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_iequals ( zsview zs , const char * str )
```

---- регистронезависимо ----

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_iequals(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L156) · [zsview.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L158)


<a id="method-capi_185bf56015495ce5"></a>
## `zsview_is_empty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_is_empty ( zsview zs )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_is_empty(zs := input_zs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e0d76d4cd08a870"></a>
## `zsview_istarts_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_istarts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_istarts_with(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_655c188e57b823e5"></a>
## `zsview_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `it` | `zsview_iter *` | Параметр исходного C-объявления. |

```c
STC_INLINE void zsview_next ( zsview_iter * it )
```

**Native result:** `STC_INLINE void`.

**Форма вызова:**

```lm2
seq\stc\zsview_next(it := input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8db705bcad6c6b45"></a>
## `zsview_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |

```c
STC_INLINE isize zsview_size ( zsview zs )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\zsview_size(zs := input_zs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abef0db42d236df5"></a>
## `zsview_starts_with`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_starts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_starts_with(zs := input_zs; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:59](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5fa3b3065e55844"></a>
## `zsview_subview`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `pos` | `isize` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview zsview_subview ( zsview zs , isize pos , isize len )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\zsview_subview(zs := input_zs; pos := input_pos; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:74](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f49e0e27f4ddd469"></a>
## `zsview_sv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |

```c
STC_INLINE csview zsview_sv ( zsview zs )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\zsview_sv(zs := input_zs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b8daca597e9fd9e"></a>
## `zsview_tail`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview zsview_tail ( zsview zs , isize len )
```

**Native result:** `STC_INLINE zsview`.

**Форма вызова:**

```lm2
seq\stc\zsview_tail(zs := input_zs; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:80](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8b997bdefb1b10c"></a>
## `zsview_u8_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview_iter zsview_u8_at ( zsview zs , isize u8pos )
```

**Native result:** `STC_INLINE zsview_iter`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_at(zs := input_zs; u8pos := input_u8pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a099be311f3148f"></a>
## `zsview_u8_from_pos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview zsview_u8_from_pos ( zsview zs , isize u8pos )
```

utf8

**Native result:** `STC_INLINE zsview`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_from_pos(zs := input_zs; u8pos := input_u8pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:87](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L87) · [zsview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L89)


<a id="method-capi_bc5903e309f36dba"></a>
## `zsview_u8_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |

```c
STC_INLINE isize zsview_u8_size ( zsview zs )
```

**Native result:** `STC_INLINE isize`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_size(zs := input_zs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:110](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0b7cdca53591efd"></a>
## `zsview_u8_subview`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `u8pos` | `isize` | Параметр исходного C-объявления. |
| `u8len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE csview zsview_u8_subview ( zsview zs , isize u8pos , isize u8len )
```

**Native result:** `STC_INLINE csview`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_subview(zs := input_zs; u8pos := input_u8pos; u8len := input_u8len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:100](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d2553e3a876bd47"></a>
## `zsview_u8_tail`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |
| `u8len` | `isize` | Параметр исходного C-объявления. |

```c
STC_INLINE zsview zsview_u8_tail ( zsview zs , isize u8len )
```

**Native result:** `STC_INLINE zsview`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_tail(zs := input_zs; u8len := input_u8len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73054bf93fa29d78"></a>
## `zsview_u8_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zs` | `zsview` | Параметр исходного C-объявления. |

```c
STC_INLINE bool zsview_u8_valid ( zsview zs )
```

**Native result:** `STC_INLINE bool`.

**Форма вызова:**

```lm2
seq\stc\zsview_u8_valid(zs := input_zs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zsview.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
