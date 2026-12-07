# bundles_extra:cute_c2 — справка по методам

Закреплённая версия исходников: `1.10`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_1f7619bffab42ace"></a>
## `c2AABBtoAABB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `c2AABB` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2AABBtoAABB ( c2AABB A , c2AABB B )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoAABB(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7c8f917aa244f58"></a>
## `c2AABBtoAABBManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `c2AABB` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2AABBtoAABBManifold ( c2AABB A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoAABBManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_caac0f126563c0df"></a>
## `c2AABBtoCapsule`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2AABBtoCapsule ( c2AABB A , c2Capsule B )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoCapsule(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2164ef3867deaa90"></a>
## `c2AABBtoCapsuleManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2AABBtoCapsuleManifold ( c2AABB A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e19f2804269d45a0"></a>
## `c2AABBtoPoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2AABBtoPoly ( c2AABB A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoPoly(A := input_A; B := input_B; bx := input_bx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05fcbf54452de098"></a>
## `c2AABBtoPolyManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2AABB` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2AABBtoPolyManifold ( c2AABB A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

Формирует c2Poly и использует c2PolytoPolyManifold.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2AABBtoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1931) · [cute_c2.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L318)


<a id="method-capi_b9a7de0b6dac141a"></a>
## `c2Absv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Absv ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Absv(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca799efe0a30c69f"></a>
## `c2Add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Add ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Add(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b7869f7eba89ded"></a>
## `c2BBVerts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `c2v *` | Параметр исходного C-объявления. |
| `bb` | `c2AABB *` | Параметр исходного C-объявления. |

```c
C2_INLINE void c2BBVerts ( c2v * out , c2AABB * bb )
```

**Native result:** `C2_INLINE void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2BBVerts(out := input_out; bb := input_bb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be2125befcecddff"></a>
## `c2CCW90`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2CCW90 ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CCW90(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L469)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52b77997513b0e97"></a>
## `c2CapsuletoCapsule`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CapsuletoCapsule ( c2Capsule A , c2Capsule B )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsule(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_576e713c2fcbef54"></a>
## `c2CapsuletoCapsuleManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CapsuletoCapsuleManifold ( c2Capsule A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b96a912e50f5a2c"></a>
## `c2CapsuletoPoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CapsuletoPoly ( c2Capsule A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CapsuletoPoly(A := input_A; B := input_B; bx := input_bx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e243a2dbb850e17d"></a>
## `c2CapsuletoPolyManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CapsuletoPolyManifold ( c2Capsule A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CapsuletoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_055bc5d59d206cf4"></a>
## `c2CastRay`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Ray` | Параметр исходного C-объявления. |
| `B` | `const void *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `typeB` | `C2_TYPE` | Параметр исходного C-объявления. |
| `out` | `c2Raycast *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CastRay ( c2Ray A , const void * B , const c2x * bx , C2_TYPE typeB , c2Raycast * out )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CastRay(A := input_A; B := input_B; bx := input_bx; typeB := input_typeB; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L429)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1894ad112fcaaf21"></a>
## `c2CircletoAABB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2AABB` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CircletoAABB ( c2Circle A , c2AABB B )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoAABB(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be428887cfa981cd"></a>
## `c2CircletoAABBManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2AABB` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CircletoAABBManifold ( c2Circle A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoAABBManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c819d89ca70b8a41"></a>
## `c2CircletoCapsule`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CircletoCapsule ( c2Circle A , c2Capsule B )
```

См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoCapsule(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1401) · [cute_c2.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L288)


<a id="method-capi_9906dc148100cb9c"></a>
## `c2CircletoCapsuleManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CircletoCapsuleManifold ( c2Circle A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7c06695b6a0cf60"></a>
## `c2CircletoCircle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2Circle` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CircletoCircle ( c2Circle A , c2Circle B )
```

boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoCircle(A := input_A; B := input_B)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L284) · [cute_c2.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L286)


<a id="method-capi_61ba49f01970b4b9"></a>
## `c2CircletoCircleManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `c2Circle` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CircletoCircleManifold ( c2Circle A , c2Circle B , c2Manifold * m )
```

создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoCircleManifold(A := input_A; B := input_B; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L306) · [cute_c2.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L311)


<a id="method-capi_7919335e68a0564b"></a>
## `c2CircletoPoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2CircletoPoly ( c2Circle A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoPoly(A := input_A; B := input_B; bx := input_bx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4448a7849196aca6"></a>
## `c2CircletoPolyManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Circle` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2CircletoPolyManifold ( c2Circle A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2CircletoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbeb0aef16e7b22b"></a>
## `c2Clampv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `lo` | `c2v` | Параметр исходного C-объявления. |
| `hi` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Clampv ( c2v a , c2v lo , c2v hi )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Clampv(a := input_a; lo := input_lo; hi := input_hi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d9fc477aaf8834d"></a>
## `c2Collide`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const void *` | Параметр исходного C-объявления. |
| `ax` | `const c2x *` | Параметр исходного C-объявления. |
| `typeA` | `C2_TYPE` | Параметр исходного C-объявления. |
| `B` | `const void *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `typeB` | `C2_TYPE` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2Collide ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB , c2Manifold * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Collide(A := input_A; ax := input_ax; typeA := input_typeA; B := input_B; bx := input_bx; typeB := input_typeB; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L428)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a2e753ef9aa55f9"></a>
## `c2Collided`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const void *` | Параметр исходного C-объявления. |
| `ax` | `const c2x *` | Параметр исходного C-объявления. |
| `typeA` | `C2_TYPE` | Параметр исходного C-объявления. |
| `B` | `const void *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `typeB` | `C2_TYPE` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2Collided ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB )
```

Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Collided(A := input_A; ax := input_ax; typeA := input_typeA; B := input_B; bx := input_bx; typeB := input_typeB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L423) · [cute_c2.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L427)


<a id="method-capi_7ac7997858a16472"></a>
## `c2Det2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Det2 ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Det2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12ddcb4e56d43fc9"></a>
## `c2Dist`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `c2h` | Параметр исходного C-объявления. |
| `p` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Dist ( c2h h , c2v p )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Dist(h := input_h; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L515)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c81faf46273d02a5"></a>
## `c2Div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Div ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Div(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88ea02d6ebf2df28"></a>
## `c2Dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Dot ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Dot(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L464)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ceb1872dc84d7b0"></a>
## `c2GJK`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const void *` | Параметр исходного C-объявления. |
| `typeA` | `C2_TYPE` | Параметр исходного C-объявления. |
| `ax_ptr` | `const c2x *` | Параметр исходного C-объявления. |
| `B` | `const void *` | Параметр исходного C-объявления. |
| `typeB` | `C2_TYPE` | Параметр исходного C-объявления. |
| `bx_ptr` | `const c2x *` | Параметр исходного C-объявления. |
| `outA` | `c2v *` | Параметр исходного C-объявления. |
| `outB` | `c2v *` | Параметр исходного C-объявления. |
| `use_radius` | `int` | Параметр исходного C-объявления. |
| `iterations` | `int *` | Параметр исходного C-объявления. |
| `cache` | `c2GJKCache *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API float c2GJK ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v * outA , c2v * outB , int use_radius , int * iterations , c2GJKCache * cache )
```

Это расширенная function, предназначенная для людей, которые знают, что делают.

Запускает алгоритм GJK для поиска ближайших точек, возвращает расстояние между ближайшими точками.
outA и outB могут быть NULL, в этом случае возвращается только расстояние. ax_ptr и bx_ptr могут быть NULL и представлять локальные преобразования мира для фигур A и B соответственно.
use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи). parameter cache
должен быть NULL, так как он предназначен только для расширенного использования (если вы не знаете, что делаете, используйте его). итерации — необязательный parameter.

важное замечание:
function GJK чувствительна к крупным фигурам, поскольку внутри нее вычисляются значения площади со знаком. `c2GJK` в cute c2 называется по-разному, поэтому постарайтесь убедиться, что все ваши формы столкновений не являются гигантскими. Например, постарайтесь, чтобы объем всех ваших фигур был меньше 100.0f. Если вам нужны большие формы, вам следует использовать крошечную геометрию столкновений для всех симпатичных function c2 и просто отображать геометрию на экране больше, увеличивая ее масштаб.

**Native result:** `float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2GJK(A := input_A; typeA := input_typeA; ax_ptr := input_ax_ptr; B := input_B; typeB := input_typeB; bx_ptr := input_bx_ptr; outA := input_outA; outB := input_outB; use_radius := input_use_radius; iterations := input_iterations; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L342) · [cute_c2.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L358)


<a id="method-capi_b2f7e81014b74b83"></a>
## `c2Hmax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Hmax ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Hmax(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6cde31c783ab631"></a>
## `c2Hmin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Hmin ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Hmin(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e522ed6e3d77237"></a>
## `c2Hull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `verts` | `c2v *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2Hull ( c2v * verts , int count )
```

Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Hull(verts := input_verts; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L415) · [cute_c2.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L417)


<a id="method-capi_eadfeede3e68a243"></a>
## `c2Inflate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `void *` | Параметр исходного C-объявления. |
| `type` | `C2_TYPE` | Параметр исходного C-объявления. |
| `skin_factor` | `float` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2Inflate ( void * shape , C2_TYPE type , float skin_factor )
```

Надувание формы.

Это полезно для численного увеличения или уменьшения многогранника. Например, при вызове function времени воздействия может быть полезно использовать фигуру немного меньшего размера. Затем, как только обе формы будут перемещены в момент удара, можно создать многообразие столкновений из немного больших (и теперь перекрывающихся) фигур.

Важное примечание. Раздувание фигуры с острыми углами может привести к резкому смещению этих углов.
Сдувание фигуры позволяет избежать этой проблемы, но сдувание очень маленькой фигуры может перевернуть ее.
плоскости и в результате получается нечто, что больше не является выпуклым. Обязательно выберите подходящий скин-фактор, например 1.0e-6f.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Inflate(shape := input_shape; type := input_type; skin_factor := input_skin_factor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L401) · [cute_c2.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L413)


<a id="method-capi_b021649bf645ab0c"></a>
## `c2Intersect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |
| `da` | `float` | Параметр исходного C-объявления. |
| `db` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Intersect ( c2v a , c2v b , float da , float db )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Intersect(a := input_a; b := input_b; da := input_da; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ba1c9535dcd7c18"></a>
## `c2Len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE float c2Len ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Len(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49359d19b3e9c8d1"></a>
## `c2Lerp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |
| `t` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Lerp ( c2v a , c2v b , float t )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Lerp(a := input_a; b := input_b; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L481)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0905d734027bce8c"></a>
## `c2MakePoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `c2Poly *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2MakePoly ( c2Poly * p )
```

запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MakePoly(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L420) · [cute_c2.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L421)


<a id="method-capi_870fb96f32e3cd08"></a>
## `c2Maxv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Maxv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Maxv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L472)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdc81af6b117d57a"></a>
## `c2Minv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Minv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Minv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L471)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0e6e39224bd9ad0"></a>
## `c2Mulmm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2m` | Параметр исходного C-объявления. |
| `b` | `c2m` | Параметр исходного C-объявления. |

```c
C2_INLINE c2m c2Mulmm ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulmm(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17a42b77ed2e75aa"></a>
## `c2MulmmT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2m` | Параметр исходного C-объявления. |
| `b` | `c2m` | Параметр исходного C-объявления. |

```c
C2_INLINE c2m c2MulmmT ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulmmT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L503)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_306c0ae98c8c896a"></a>
## `c2Mulmv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2m` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Mulmv ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulmv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc3917f65799ab84"></a>
## `c2MulmvT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2m` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2MulmvT ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulmvT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L501)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3bea752901c588eb"></a>
## `c2Mulrr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2r` | Параметр исходного C-объявления. |
| `b` | `c2r` | Параметр исходного C-объявления. |

```c
C2_INLINE c2r c2Mulrr ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulrr(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_641d7d6099c28a85"></a>
## `c2MulrrT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2r` | Параметр исходного C-объявления. |
| `b` | `c2r` | Параметр исходного C-объявления. |

```c
C2_INLINE c2r c2MulrrT ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulrrT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_316a29dcf84e3ee7"></a>
## `c2Mulrv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2r` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Mulrv ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulrv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L495)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eaeb4232e4f10c3"></a>
## `c2MulrvT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2r` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2MulrvT ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulrvT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_131a5aea0bf81ac8"></a>
## `c2Mulvs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Mulvs ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulvs(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L465)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ea98f9859ae4f14"></a>
## `c2Mulvv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Mulvv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulvv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f865084132de49d5"></a>
## `c2Mulxh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2h` | Параметр исходного C-объявления. |

```c
C2_INLINE c2h c2Mulxh ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulxh(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26270bc9116224df"></a>
## `c2MulxhT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2h` | Параметр исходного C-объявления. |

```c
C2_INLINE c2h c2MulxhT ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulxhT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L518)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be6ea5534d175035"></a>
## `c2Mulxv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Mulxv ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulxv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L507)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd7217af35070468"></a>
## `c2MulxvT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2MulxvT ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulxvT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3fdfcd919f841f5"></a>
## `c2Mulxx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2x` | Параметр исходного C-объявления. |

```c
C2_INLINE c2x c2Mulxx ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Mulxx(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b04858576c94dd6"></a>
## `c2MulxxT`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2x` | Параметр исходного C-объявления. |
| `b` | `c2x` | Параметр исходного C-объявления. |

```c
C2_INLINE c2x c2MulxxT ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2MulxxT(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3e4b43f5bf1ba24"></a>
## `c2Neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Neg ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Neg(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L480)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1179e64d6de84967"></a>
## `c2Norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Norm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Norm(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L478)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cca7066ae2f56b0"></a>
## `c2Norms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `verts` | `c2v *` | Параметр исходного C-объявления. |
| `norms` | `c2v *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2Norms ( c2v * verts , c2v * norms , int count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Norms(verts := input_verts; norms := input_norms; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L418)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d00b18f9f17d0a9"></a>
## `c2Origin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `c2h` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Origin ( c2h h )
```

полупространственные операции

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Origin(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L513) · [cute_c2.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L514)


<a id="method-capi_a050842712e1f701"></a>
## `c2Parallel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |
| `kTol` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE int c2Parallel ( c2v a , c2v b , float kTol )
```

**Native result:** `C2_INLINE int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Parallel(a := input_a; b := input_b; kTol := input_kTol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3a0c33938ca43e7"></a>
## `c2PolytoPoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const c2Poly *` | Параметр исходного C-объявления. |
| `ax` | `const c2x *` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2PolytoPoly ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2PolytoPoly(A := input_A; ax := input_ax; B := input_B; bx := input_bx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a31968e15b3df06d"></a>
## `c2PolytoPolyManifold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const c2Poly *` | Параметр исходного C-объявления. |
| `ax` | `const c2x *` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx` | `const c2x *` | Параметр исходного C-объявления. |
| `m` | `c2Manifold *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API void c2PolytoPolyManifold ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2PolytoPolyManifold(A := input_A; ax := input_ax; B := input_B; bx := input_bx; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:2187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L2187) · [cute_c2.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L320)


<a id="method-capi_6ae29fa33ad71b6d"></a>
## `c2Project`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `c2h` | Параметр исходного C-объявления. |
| `p` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Project ( c2h h , c2v p )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Project(h := input_h; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47d8caef8e09a0e3"></a>
## `c2RaytoAABB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Ray` | Параметр исходного C-объявления. |
| `B` | `c2AABB` | Параметр исходного C-объявления. |
| `out` | `c2Raycast *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2RaytoAABB ( c2Ray A , c2AABB B , c2Raycast * out )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RaytoAABB(A := input_A; B := input_B; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22e87aaee1258a76"></a>
## `c2RaytoCapsule`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Ray` | Параметр исходного C-объявления. |
| `B` | `c2Capsule` | Параметр исходного C-объявления. |
| `out` | `c2Raycast *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2RaytoCapsule ( c2Ray A , c2Capsule B , c2Raycast * out )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RaytoCapsule(A := input_A; B := input_B; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e06e5206151a291"></a>
## `c2RaytoCircle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Ray` | Параметр исходного C-объявления. |
| `B` | `c2Circle` | Параметр исходного C-объявления. |
| `out` | `c2Raycast *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2RaytoCircle ( c2Ray A , c2Circle B , c2Raycast * out )
```

Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RaytoCircle(A := input_A; B := input_B; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L297) · [cute_c2.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L301)


<a id="method-capi_734348796b887bfd"></a>
## `c2RaytoPoly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `c2Ray` | Параметр исходного C-объявления. |
| `B` | `const c2Poly *` | Параметр исходного C-объявления. |
| `bx_ptr` | `const c2x *` | Параметр исходного C-объявления. |
| `out` | `c2Raycast *` | Параметр исходного C-объявления. |

```c
CUTE_C2_API int c2RaytoPoly ( c2Ray A , const c2Poly * B , const c2x * bx_ptr , c2Raycast * out )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RaytoPoly(A := input_A; B := input_B; bx_ptr := input_bx_ptr; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L304)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8d948d0d4b2b826"></a>
## `c2Rot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radians` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2r c2Rot ( float radians )
```

ротация

**Native result:** `C2_INLINE c2r`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Rot(radians := input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L490) · [cute_c2.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L491)


<a id="method-capi_63e02f002374c80d"></a>
## `c2RotIdentity`

### Аргументы

Без аргументов.

```c
C2_INLINE c2r c2RotIdentity ( void )
```

**Native result:** `C2_INLINE c2r`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RotIdentity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cute_c2.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7e47d1318d6199b"></a>
## `c2RotX`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `c2r` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2RotX ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RotX(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffd0c710f631085c"></a>
## `c2RotY`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `c2r` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2RotY ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2RotY(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L494)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_521b2a5c55901219"></a>
## `c2SafeNorm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2SafeNorm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2SafeNorm(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_208a01a5937e2dae"></a>
## `c2SinCos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radians` | `float` | Параметр исходного C-объявления. |
| `s` | `float *` | Параметр исходного C-объявления. |
| `c` | `float *` | Параметр исходного C-объявления. |

```c
C2_INLINE void c2SinCos ( float radians , float * s , float * c )
```

**Native result:** `C2_INLINE void`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2SinCos(radians := input_radians; s := input_s; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L447)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca6aa26a754ed7ef"></a>
## `c2Skew`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Skew ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Skew(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L468)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b4562bc06015fea"></a>
## `c2Sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `c2v` | Параметр исходного C-объявления. |
| `b` | `c2v` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2Sub ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Sub(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L463)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4702357cd5335eb2"></a>
## `c2TOI`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `const void *` | Параметр исходного C-объявления. |
| `typeA` | `C2_TYPE` | Параметр исходного C-объявления. |
| `ax_ptr` | `const c2x *` | Параметр исходного C-объявления. |
| `vA` | `c2v` | Параметр исходного C-объявления. |
| `B` | `const void *` | Параметр исходного C-объявления. |
| `typeB` | `C2_TYPE` | Параметр исходного C-объявления. |
| `bx_ptr` | `const c2x *` | Параметр исходного C-объявления. |
| `vB` | `c2v` | Параметр исходного C-объявления. |
| `use_radius` | `int` | Параметр исходного C-объявления. |

```c
CUTE_C2_API c2TOIResult c2TOI ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , c2v vA , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v vB , int use_radius )
```

Это расширенная function, предназначенная для людей, которые знают, что делают.

Вычисляет время удара формы A и формы B. Скорость каждой формы определяется vA и vB соответственно. Фигурам *не* разрешено вращаться с течением времени. Предполагается, что скорость представляет собой изменение движения с момента времени 0 до времени 1, поэтому return value будет числом от 0 до 1. Чтобы переместить каждую фигуру в конфликтующую конфигурацию, умножьте vA и vB на return value. ax_ptr и bx_ptr являются дополнительными parameter для преобразования каждой фигуры и обычно используются для многоугольных фигур для преобразования из модели в мировое пространство. Установите для них значение NULL, чтобы представить преобразования идентичности. итерации — необязательный parameter. use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи).

важное замечание:
function c2TOI можно использовать для реализации "swept character controller", но сделать это может быть сложно. Допустим, мы вычисляем время удара с помощью `c2TOI`, перемещаем фигуры к моменту удара и корректируем скорость, обнуляя скорость вдоль нормали к поверхности.
Если мы затем снова вызовем `c2TOI`, это потерпит неудачу, поскольку будет считаться, что фигуры начинаются с конфликтующей конфигурации. Существует множество приемов, позволяющих обойти эту проблему, и
все они предполагают предоставление передышки следующему вызову `c2TOI`. Рекомендуется использовать некоторые варианты следующего алгоритма:

1. Позвоните в c2TOI.
2. Переместите фигуры в TOI.
3. . Слегка увеличьте размер одной или обеих фигур, чтобы они пересекались.
Цель состоит в том, чтобы сделать фигуры пересекающимися численно, но не визуально.
Другой вариант — вызвать c2TOI со слегка спущенными формами.
Дополнительную информацию см. в function `c2Inflate`.
4. Вычислите коллектор столкновений между завышенными фигурами (например, используйте c2PolytoPolyManifold).
5. Аккуратно раздвиньте фигуры. Это даст следующему вызову c2TOI некоторую передышку.

**Native result:** `c2TOIResult`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2TOI(A := input_A; typeA := input_typeA; ax_ptr := input_ax_ptr; vA := input_vA; B := input_B; typeB := input_typeB; bx_ptr := input_bx_ptr; vB := input_vB; use_radius := input_use_radius)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L370) · [cute_c2.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L399)


<a id="method-capi_a57e3a1f847aca53"></a>
## `c2Transform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `c2v` | Параметр исходного C-объявления. |
| `radians` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2x c2Transform ( c2v p , float radians )
```

**Native result:** `C2_INLINE c2x`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2Transform(p := input_p; radians := input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c53f564f8928f7a7"></a>
## `c2V`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |

```c
C2_INLINE c2v c2V ( float x , float y )
```

Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

function Mul используются для выполнения умножения. x означает преобразование, v означает вектор, s означает скаляр, r означает вращение, h означает полупространство, а T означает транспонирование. Например, c2MulxvT означает «умножить преобразование на вектор и транспонировать преобразование».

векторные операции

**Native result:** `C2_INLINE c2v`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2V(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_c2.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L450) · [cute_c2.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L461)


<a id="method-capi_114e3c20083ecd0c"></a>
## `c2xIdentity`

### Аргументы

Без аргументов.

```c
C2_INLINE c2x c2xIdentity ( void )
```

трансформировать операции

**Native result:** `C2_INLINE c2x`.

**Форма вызова:**

```lm2
geo\collision\cute_c2\c2xIdentity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cute_c2.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L505) · [cute_c2.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L506)
