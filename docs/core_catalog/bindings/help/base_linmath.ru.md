# base:linmath — справка по методам

Закреплённая версия исходников: `snapshot 2022-06-19`. Лицензия: WTFPL-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_a91b25f97bef8e88"></a>
## `mat4x4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `b` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_add`](../math.lm2#L31732):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ccb6d15de0c0dc7"></a>
## `mat4x4_arcball`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `_a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `_b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `s` | `float` | — |

```c
static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_arcball`](../math.lm2#L31776):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09c54dc7816ec8e4"></a>
## `mat4x4_col`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `i` | `int` | — |

```c
static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_col`](../math.lm2#L32210):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8dea46093a5fda1a"></a>
## `mat4x4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `N` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_dup`](../math.lm2#L31693):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7548bf46b7a529f0"></a>
## `mat4x4_from_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `q` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |

```c
static inline void mat4x4_from_quat ( mat4x4 M , quat const q )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_from_quat`](../math.lm2#L31862):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:502](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b2da424afddb6fa"></a>
## `mat4x4_from_vec3_mul_outer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_from_vec3_mul_outer`](../math.lm2#L31875):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c977f362f4cc7b41"></a>
## `mat4x4_frustum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `l` | `float` | — |
| `r` | `float` | — |
| `b` | `float` | — |
| `t` | `float` | — |
| `n` | `float` | — |
| `f` | `float` | — |

```c
static inline void mat4x4_frustum ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_frustum`](../math.lm2#L31957):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8afa026c8a3953bb"></a>
## `mat4x4_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |

```c
static inline void mat4x4_identity ( mat4x4 M )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_identity`](../math.lm2#L31673):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd82e666a6bd6b54"></a>
## `mat4x4_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_invert`](../math.lm2#L31719):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ad1151670490ac7"></a>
## `mat4x4_look_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.mat4x4` | — |
| `eye` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `center` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `up` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_look_at`](../math.lm2#L31890):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7597625fb04e8871"></a>
## `mat4x4_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `b` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_mul`](../math.lm2#L31739):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b5a96bd2f0100e4"></a>
## `mat4x4_mul_vec4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `v` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_mul_vec4`](../math.lm2#L32197):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1084dc8db452964"></a>
## `mat4x4_ortho`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `l` | `float` | — |
| `r` | `float` | — |
| `b` | `float` | — |
| `t` | `float` | — |
| `n` | `float` | — |
| `f` | `float` | — |

```c
static inline void mat4x4_ortho ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_ortho`](../math.lm2#L31968):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d4d0c7a2a64debd"></a>
## `mat4x4_orthonormalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_orthonormalize`](../math.lm2#L31709):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3faf16e0c33c8372"></a>
## `mat4x4_perspective`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `c.mat4x4` | — |
| `y_fov` | `float` | — |
| `aspect` | `float` | — |
| `n` | `float` | — |
| `f` | `float` | — |

```c
static inline void mat4x4_perspective ( mat4x4 m , float y_fov , float aspect , float n , float f )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_perspective`](../math.lm2#L31936):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a590700f113d9380"></a>
## `mat4x4_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `x` | `float` | — |
| `y` | `float` | — |
| `z` | `float` | — |
| `angle` | `float` | — |

```c
static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_rotate`](../math.lm2#L31851):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a778bbc83299b418"></a>
## `mat4x4_rotate_X`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `angle` | `float` | — |

```c
static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_rotate_X`](../math.lm2#L31801):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f9f4d15de279a44"></a>
## `mat4x4_rotate_Y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `angle` | `float` | — |

```c
static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_rotate_Y`](../math.lm2#L31808):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e789b9cc963d2cd5"></a>
## `mat4x4_rotate_Z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `angle` | `float` | — |

```c
static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_rotate_Z`](../math.lm2#L31815):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a297bc79c9925f4"></a>
## `mat4x4_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `i` | `int` | — |

```c
static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_row`](../math.lm2#L32217):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e83854fb6389a433"></a>
## `mat4x4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `k` | `float` | — |

```c
static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_scale`](../math.lm2#L31789):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dbff20d15e52dc9"></a>
## `mat4x4_scale_aniso`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `x` | `float` | — |
| `y` | `float` | — |
| `z` | `float` | — |

```c
static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_scale_aniso`](../math.lm2#L31832):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73a57e9e7bcc3072"></a>
## `mat4x4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `a` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `b` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_sub`](../math.lm2#L31746):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fad30afe3ef34b2"></a>
## `mat4x4_translate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.mat4x4` | — |
| `x` | `float` | — |
| `y` | `float` | — |
| `z` | `float` | — |

```c
static inline void mat4x4_translate ( mat4x4 T , float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_translate`](../math.lm2#L31919):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb22c9b9f7de5934"></a>
## `mat4x4_translate_in_place`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `x` | `float` | — |
| `y` | `float` | — |
| `z` | `float` | — |

```c
static inline void mat4x4_translate_in_place ( mat4x4 M , float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_translate_in_place`](../math.lm2#L31905):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8468552a2a3fa44b"></a>
## `mat4x4_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `c.mat4x4` | — |
| `N` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Форма вызова [`mat4x4_transpose`](../math.lm2#L31699):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb29e7bbed411826"></a>
## `mat4x4o_mul_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `c.mat4x4` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |
| `q` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |

```c
static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )
```

**Native result:** `void`.

**Форма вызова [`mat4x4o_mul_quat`](../math.lm2#L31759):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:532](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c6ed2899402f2dd"></a>
## `quat_conj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.quat` | — |
| `q` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |

```c
static inline void quat_conj ( quat r , quat const q )
```

**Native result:** `void`.

**Форма вызова [`quat_conj`](../math.lm2#L31990):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:467](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ac1e07691cec9fe"></a>
## `quat_from_mat4x4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.quat` | — |
| `M` | `c.lmx_base_linmath_mat4x4_const_c270044a97` | — |

```c
static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )
```

**Native result:** `void`.

**Форма вызова [`quat_from_mat4x4`](../math.lm2#L31979):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:546](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bcc1fee37f014fc"></a>
## `quat_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `c.quat` | — |

```c
static inline void quat_identity ( quat q )
```

**Native result:** `void`.

**Форма вызова [`quat_identity`](../math.lm2#L31682):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:449](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_820f9701500fc647"></a>
## `quat_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.quat` | — |
| `p` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |
| `q` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |

```c
static inline void quat_mul ( quat r , quat const p , quat const q )
```

**Native result:** `void`.

**Форма вызова [`quat_mul`](../math.lm2#L32003):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:454](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2dbf83450b655fa5"></a>
## `quat_mul_vec3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `q` | `c.lmx_base_linmath_quat_const_34dc5da195` | — |
| `v` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )
```

**Native result:** `void`.

**Форма вызова [`quat_mul_vec3`](../math.lm2#L32097):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:482](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ddda6f6d81b91bc"></a>
## `quat_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.quat` | — |
| `angle` | `float` | — |
| `axis` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void quat_rotate ( quat r , float angle , vec3 const axis )
```

**Native result:** `void`.

**Форма вызова [`quat_rotate`](../math.lm2#L32016):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:474](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c57a17e3e2a4640"></a>
## `vec2_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Форма вызова [`vec2_add`](../math.lm2#L32063):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_816ed4ecb7343a99"></a>
## `vec2_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `src` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_dup ( vec2 r , vec2 const src )
```

**Native result:** `void`.

**Форма вызова [`vec2_dup`](../math.lm2#L32027):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c0df10b87cda4a9"></a>
## `vec2_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline float vec2_len ( vec2 const v )
```

**Native result:** `float`.

**Форма вызова [`vec2_len`](../math.lm2#L31622):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fe99029c7aadc88"></a>
## `vec2_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Форма вызова [`vec2_max`](../math.lm2#L32070):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4526a73f6e67a342"></a>
## `vec2_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Форма вызова [`vec2_min`](../math.lm2#L32077):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bef171615258660d"></a>
## `vec2_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline float vec2_mul_inner ( vec2 const a , vec2 const b )
```

**Native result:** `float`.

**Форма вызова [`vec2_mul_inner`](../math.lm2#L31613):**

```lm2
math\linear\linmath\vec2_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36efb80671c9a764"></a>
## `vec2_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `v` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_norm ( vec2 r , vec2 const v )
```

**Native result:** `void`.

**Форма вызова [`vec2_norm`](../math.lm2#L32037):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39048a8e9f420dac"></a>
## `vec2_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `v` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `s` | `c.lmx_base_linmath_float_const_7b1604574b` | — |

```c
static inline void vec2_scale ( vec2 r , vec2 const v , float const s )
```

**Native result:** `void`.

**Форма вызова [`vec2_scale`](../math.lm2#L32050):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb351ab02faf5012"></a>
## `vec2_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec2` | — |
| `a` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |
| `b` | `c.lmx_base_linmath_vec2_const_ccf9ce96d0` | — |

```c
static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Форма вызова [`vec2_sub`](../math.lm2#L32084):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8837e9f7a560dfec"></a>
## `vec3_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`vec3_add`](../math.lm2#L32131):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a86acfcb885e9437"></a>
## `vec3_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `src` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_dup ( vec3 r , vec3 const src )
```

**Native result:** `void`.

**Форма вызова [`vec3_dup`](../math.lm2#L32108):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42d5cad74d4b3777"></a>
## `vec3_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline float vec3_len ( vec3 const v )
```

**Native result:** `float`.

**Форма вызова [`vec3_len`](../math.lm2#L31643):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_125370c9e087d9bb"></a>
## `vec3_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`vec3_max`](../math.lm2#L32138):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc37153428952ed4"></a>
## `vec3_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`vec3_min`](../math.lm2#L32145):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2c0d25870ffffef"></a>
## `vec3_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`vec3_mul_cross`](../math.lm2#L32152):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:74](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02d076ab6e28e8e5"></a>
## `vec3_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline float vec3_mul_inner ( vec3 const a , vec3 const b )
```

**Native result:** `float`.

**Форма вызова [`vec3_mul_inner`](../math.lm2#L31634):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d08e79c165afb3f4"></a>
## `vec3_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `v` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_norm ( vec3 r , vec3 const v )
```

**Native result:** `void`.

**Форма вызова [`vec3_norm`](../math.lm2#L32118):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_763aa2eac7af0f53"></a>
## `vec3_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `v` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `n` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )
```

**Native result:** `void`.

**Форма вызова [`vec3_reflect`](../math.lm2#L32171):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:81](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47a40462dc5b626b"></a>
## `vec3_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `v` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `s` | `c.lmx_base_linmath_float_const_7b1604574b` | — |

```c
static inline void vec3_scale ( vec3 r , vec3 const v , float const s )
```

**Native result:** `void`.

**Форма вызова [`vec3_scale`](../math.lm2#L32184):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70258d73d1786e94"></a>
## `vec3_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec3` | — |
| `a` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |
| `b` | `c.lmx_base_linmath_vec3_const_bef78eeb67` | — |

```c
static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Форма вызова [`vec3_sub`](../math.lm2#L32159):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1054cdafabdcde67"></a>
## `vec4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Форма вызова [`vec4_add`](../math.lm2#L32251):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_592e2f3698f98abf"></a>
## `vec4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `src` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_dup ( vec4 r , vec4 const src )
```

**Native result:** `void`.

**Форма вызова [`vec4_dup`](../math.lm2#L32228):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb32102f2f826c46"></a>
## `vec4_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline float vec4_len ( vec4 const v )
```

**Native result:** `float`.

**Форма вызова [`vec4_len`](../math.lm2#L31664):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2577f0dc927051e"></a>
## `vec4_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Форма вызова [`vec4_max`](../math.lm2#L32258):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_390b861e222afb84"></a>
## `vec4_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Форма вызова [`vec4_min`](../math.lm2#L32265):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e7fc4260d3a971f"></a>
## `vec4_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Форма вызова [`vec4_mul_cross`](../math.lm2#L32272):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:89](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b1fb88d351e0ac6"></a>
## `vec4_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline float vec4_mul_inner ( vec4 const a , vec4 const b )
```

**Native result:** `float`.

**Форма вызова [`vec4_mul_inner`](../math.lm2#L31655):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9208b0b639fad5d1"></a>
## `vec4_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `v` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_norm ( vec4 r , vec4 const v )
```

**Native result:** `void`.

**Форма вызова [`vec4_norm`](../math.lm2#L32238):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_842a6b2a5bc01aa4"></a>
## `vec4_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `v` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `n` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )
```

**Native result:** `void`.

**Форма вызова [`vec4_reflect`](../math.lm2#L32291):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:97](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ad0cbf141e70f42"></a>
## `vec4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `v` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `s` | `c.lmx_base_linmath_float_const_7b1604574b` | — |

```c
static inline void vec4_scale ( vec4 r , vec4 const v , float const s )
```

**Native result:** `void`.

**Форма вызова [`vec4_scale`](../math.lm2#L32304):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8633c19e00659e77"></a>
## `vec4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c.vec4` | — |
| `a` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |
| `b` | `c.lmx_base_linmath_vec4_const_ce8a67bb80` | — |

```c
static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Форма вызова [`vec4_sub`](../math.lm2#L32279):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
