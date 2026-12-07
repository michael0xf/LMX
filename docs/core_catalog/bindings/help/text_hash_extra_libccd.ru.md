# text_hash_extra:libccd — справка по методам

Закреплённая версия исходников: `2.0 in upstream CMake; pinned upstream commit`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_18caf5ebfbf9e9b5"></a>
## `ccdEq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ccd_real_t` | Параметр исходного C-объявления. |
| `b` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )
```

Возвращает true, если a и b равны. *

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdEq(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o1` | `const void *` | Параметр исходного C-объявления. |
| `o2` | `const void *` | Параметр исходного C-объявления. |
| `dir` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

Первое направление по умолчанию.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdFirstDirDefault(o1 := input_o1; o2 := input_o2; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj1` | `const void *` | Параметр исходного C-объявления. |
| `obj2` | `const void *` | Параметр исходного C-объявления. |
| `ccd` | `const ccd_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Возвращает true, если интересуют два заданных object.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdGJKIntersect(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj1` | `const void *` | Параметр исходного C-объявления. |
| `obj2` | `const void *` | Параметр исходного C-объявления. |
| `ccd` | `const ccd_t *` | Параметр исходного C-объявления. |
| `depth` | `ccd_real_t *` | Параметр исходного C-объявления. |
| `dir` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `pos` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

Используется CCD+EPA алгоритм.

Возвращает 0, если obj1 и obj2 пересекаются, а глубина, dir и pos заполняются, если заданы pointer, отличные от NULL.
Если obj1 и obj2 не пересекаются, возвращается -1.
Если memory allocation не удалось, возвращается -2.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdGJKPenetration(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; depth := input_depth; dir := input_dir; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj1` | `const void *` | Параметр исходного C-объявления. |
| `obj2` | `const void *` | Параметр исходного C-объявления. |
| `ccd` | `const ccd_t *` | Параметр исходного C-объявления. |
| `sep` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdGJKSeparate(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; sep := input_sep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)


<a id="method-capi_ffea12cdf4f1104c"></a>
## `ccdIsZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `val` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdIsZero ( ccd_real_t val )
```

Возвращает true, если val равно нулю. *

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdIsZero(val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj1` | `const void *` | Параметр исходного C-объявления. |
| `obj2` | `const void *` | Параметр исходного C-объявления. |
| `ccd` | `const ccd_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdMPRIntersect(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj1` | `const void *` | Параметр исходного C-объявления. |
| `obj2` | `const void *` | Параметр исходного C-объявления. |
| `ccd` | `const ccd_t *` | Параметр исходного C-объявления. |
| `depth` | `ccd_real_t *` | Параметр исходного C-объявления. |
| `dir` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `pos` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdMPRPenetration(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; depth := input_depth; dir := input_dir; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `src` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatCopy(dest := input_dest; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b9683dbd9ca0f47"></a>
## `ccdQuatInvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )
```

Инвертирует кватернион. В случае успеха возвращает 0.

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatInvert(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `src` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatInvert2(dest := input_dest; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatLen(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

* INLINES ***

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatLen2(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `q2` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

q = q * q2

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatMul(q := input_q; q2 := input_q2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `a` | `const ccd_quat_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

д = а * б

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatMul2(q := input_q; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)


<a id="method-capi_042eaebb961b52b5"></a>
## `ccdQuatNormalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdQuatNormalize ( ccd_quat_t * q )
```

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatNormalize(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `q` | `const ccd_quat_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

Поворот вектора v на кватернион q.

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatRotVec(v := input_v; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)


<a id="method-capi_ff68009124284565"></a>
## `ccdQuatScale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `k` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatScale ( ccd_quat_t * q , ccd_real_t k )
```

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatScale(q := input_q; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41007660bc3a0e29"></a>
## `ccdQuatSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `x` | `ccd_real_t` | Параметр исходного C-объявления. |
| `y` | `ccd_real_t` | Параметр исходного C-объявления. |
| `z` | `ccd_real_t` | Параметр исходного C-объявления. |
| `w` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatSet ( ccd_quat_t * q , ccd_real_t x , ccd_real_t y , ccd_real_t z , ccd_real_t w )
```

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatSet(q := input_q; x := input_x; y := input_y; z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `ccd_quat_t *` | Параметр исходного C-объявления. |
| `angle` | `ccd_real_t` | Параметр исходного C-объявления. |
| `axis` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(q := input_q; angle := input_angle; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c82d3cdedfa1202"></a>
## `ccdSign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `val` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdSign ( ccd_real_t val )
```

Возвращает знак значения.

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdSign(val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `w` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Добавляет координаты вектора w к вектору v. v = v + w

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Add(v := input_v; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `w` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

v = ш

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Copy(v := input_v; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Перекрестное произведение: d = a x b.

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Cross(d := input_d; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Возвращает расстояние между a и b.

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Dist2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Скалярное произведение двух векторов.

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Dot(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Возвращает true, если a и b равны.

**Native result:** `_ccd_inline int`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Eq(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

Возвращает квадрат длины вектора.

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Len2(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)


<a id="method-capi_37658ec0b8f4e19a"></a>
## `ccdVec3Normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )
```

Нормализует заданный вектор к единичной длине.

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Normalize(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `P` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `witness` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

**Native result:** `ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(P := input_P; a := input_a; b := input_b; witness := input_witness)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)


<a id="method-capi_ebb5b32ca7e38679"></a>
## `ccdVec3PointTriDist2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `P` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `a` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `b` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `c` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `witness` | `ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

**Native result:** `ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(P := input_P; a := input_a; b := input_b; c := input_c; witness := input_witness)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)


<a id="method-capi_01c6a315019a2b31"></a>
## `ccdVec3Scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `k` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )
```

д = д*к;

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Scale(d := input_d; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)


<a id="method-capi_114136701cd97310"></a>
## `ccdVec3Set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `x` | `ccd_real_t` | Параметр исходного C-объявления. |
| `y` | `ccd_real_t` | Параметр исходного C-объявления. |
| `z` | `ccd_real_t` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Set ( ccd_vec3_t * v , ccd_real_t x , ccd_real_t y , ccd_real_t z )
```

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Set(v := input_v; x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `w` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Вычитает координаты вектора w из вектора v. v = v - w

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Sub(v := input_v; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `ccd_vec3_t *` | Параметр исходного C-объявления. |
| `v` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |
| `w` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

д = v - ш

**Native result:** `_ccd_inline void`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Sub2(d := input_d; v := input_v; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3X(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Y(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Параметр исходного C-объявления. |

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Форма вызова:**

```lm2
geo\collision\libccd\ccdVec3Z(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
