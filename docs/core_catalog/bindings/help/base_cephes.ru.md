# base:cephes — справка по методам

Закреплённая версия исходников: `Netlib Cephes double suite (release 2.8-era sources; primary archives verified 2026-11-25)`. Лицензия: LicenseRef-Cephes-Netlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_d0f76abc823ccaa5"></a>
## `lmx_cephes_acos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_acos ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\acos(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35a9f3429093c77c"></a>
## `lmx_cephes_acosh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_acosh ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\acosh(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4471672649e43562"></a>
## `lmx_cephes_airy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `ai` | `double *` | Параметр исходного C-объявления. |
| `aip` | `double *` | Параметр исходного C-объявления. |
| `bi` | `double *` | Параметр исходного C-объявления. |
| `bip` | `double *` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_airy ( double x , double * ai , double * aip , double * bi , double * bip )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\airy(x := input_x; ai := input_ai; aip := input_aip; bi := input_bi; bip := input_bip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23f162730a07fe23"></a>
## `lmx_cephes_asin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_asin ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\asin(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4145cc15c4127cb7"></a>
## `lmx_cephes_asinh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xx` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_asinh ( double xx )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\asinh(xx := input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a40fe436376db8ab"></a>
## `lmx_cephes_atan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_atan ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\atan(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24adec162d878b0d"></a>
## `lmx_cephes_atan2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `y` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_atan2 ( double y , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\atan2(y := input_y; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_978f960de1e59f21"></a>
## `lmx_cephes_atanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_atanh ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\atanh(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_944098d887a1b712"></a>
## `lmx_cephes_bdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_bdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\bdtr(k := input_k; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cade60fb8ada0294"></a>
## `lmx_cephes_bdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_bdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\bdtrc(k := input_k; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b89a6ce7ab3a785c"></a>
## `lmx_cephes_bdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_bdtri ( int k , int n , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\bdtri(k := input_k; n := input_n; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d4cb6851988156f"></a>
## `lmx_cephes_beta`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_beta ( double a , double b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\beta(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97ca91320d4524d0"></a>
## `lmx_cephes_btdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_btdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\btdtr(a := input_a; b := input_b; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c97bb84f7b8a882e"></a>
## `lmx_cephes_cabs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cabs ( lmx_cephes_complex * z )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cabs(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b1dc55e36f737b4"></a>
## `lmx_cephes_cacos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cacos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cacos(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_039f19eaace562ba"></a>
## `lmx_cephes_cacosh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cacosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cacosh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1891ff982e551417"></a>
## `lmx_cephes_cadd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `b` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `c` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cadd ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cadd(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4023a9b571e4acf"></a>
## `lmx_cephes_casin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_casin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\casin(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8db993ade65f90c8"></a>
## `lmx_cephes_casinh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_casinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\casinh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_780145de0f7f77a2"></a>
## `lmx_cephes_catan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_catan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\catan(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d6ff6c332ef7299"></a>
## `lmx_cephes_catanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_catanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\catanh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86d2aa733a3ead84"></a>
## `lmx_cephes_cbrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cbrt ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cbrt(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f23fa66d705619d"></a>
## `lmx_cephes_ccos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_ccos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\ccos(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4edcf6aa4e1abbb"></a>
## `lmx_cephes_ccosh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_ccosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\ccosh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21d837b2e725e75e"></a>
## `lmx_cephes_ccot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_ccot ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\ccot(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_849cbfc54ee1a1ad"></a>
## `lmx_cephes_cdiv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `b` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `c` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cdiv ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cdiv(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33f193c05b17ea37"></a>
## `lmx_cephes_ceil`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_ceil ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\ceil(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64ce623adcbb719c"></a>
## `lmx_cephes_cexp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cexp ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cexp(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_66074631b0733a60"></a>
## `lmx_cephes_chbevl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `array` | `double *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_chbevl ( double x , double * array , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\chbevl(x := input_x; array := input_array; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b624741c193ecc4"></a>
## `lmx_cephes_chdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `df` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_chdtr ( double df , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\chdtr(df := input_df; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bd4717bd33137aa"></a>
## `lmx_cephes_chdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `df` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_chdtrc ( double df , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\chdtrc(df := input_df; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_604d86165337f9ca"></a>
## `lmx_cephes_chdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `df` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_chdtri ( double df , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\chdtri(df := input_df; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bd2a7b9cb6cd14d"></a>
## `lmx_cephes_clog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_clog ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\clog(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0d7f99d1ecf9620"></a>
## `lmx_cephes_cmov`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `void *` | Параметр исходного C-объявления. |
| `b` | `void *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cmov ( void * a , void * b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cmov(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a7215282768c204"></a>
## `lmx_cephes_cmul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `b` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `c` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cmul ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cmul(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38193f032414c977"></a>
## `lmx_cephes_cneg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cneg ( lmx_cephes_complex * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cneg(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_103ea02e017b27e8"></a>
## `lmx_cephes_cos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cos ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cos(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b1a44b875dcf302"></a>
## `lmx_cephes_cosdg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cosdg ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cosdg(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_762e6f1f1531a4a1"></a>
## `lmx_cephes_cosh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cosh ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cosh(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_800edf20ab65f556"></a>
## `lmx_cephes_cosm1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cosm1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cosm1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20613088699937fa"></a>
## `lmx_cephes_cot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cot ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cot(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac1e6f999e920703"></a>
## `lmx_cephes_cotdg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_cotdg ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\cotdg(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cdb10261f5d1854"></a>
## `lmx_cephes_cpow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_cpow ( lmx_cephes_complex * a , lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\cpow(a := input_a; z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_27e9f2e9c2935760"></a>
## `lmx_cephes_csin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_csin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\csin(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87b33880182eb270"></a>
## `lmx_cephes_csinh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_csinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\csinh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa5883bd46bf232c"></a>
## `lmx_cephes_csqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_csqrt ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\csqrt(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_476aee6ffab92ca6"></a>
## `lmx_cephes_csub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `b` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `c` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_csub ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\csub(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0e696bf7526bb41"></a>
## `lmx_cephes_ctan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_ctan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\ctan(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d851703cf6a9eb23"></a>
## `lmx_cephes_ctanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |
| `w` | `lmx_cephes_complex *` | Параметр исходного C-объявления. |

```c
extern void lmx_cephes_ctanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\cephes\ctanh(z := input_z; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abc34594e0e81356"></a>
## `lmx_cephes_drand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double *` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_drand ( double * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\drand(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24f08cafb8396540"></a>
## `lmx_cephes_erf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_erf ( double x )
```

**Native result:** `double`.

**Пример LMX:**

```lm2
math\cephes\erf(0.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
math\cephes\erf(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2244a9b566f386bc"></a>
## `lmx_cephes_erfc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_erfc ( double a )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\erfc(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a27dd670e4aa6a9"></a>
## `lmx_cephes_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_exp ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\exp(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97202826a3bde671"></a>
## `lmx_cephes_exp10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_exp10 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\exp10(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c88e9af4ff5e26f6"></a>
## `lmx_cephes_exp2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_exp2 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\exp2(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_967acf6696dc27a8"></a>
## `lmx_cephes_expm1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_expm1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\expm1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bbde0c5eb7d50c6"></a>
## `lmx_cephes_expx2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `sign` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_expx2 ( double x , int sign )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\expx2(x := input_x; sign := input_sign)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2603c5b1ed9f2fc2"></a>
## `lmx_cephes_fabs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_fabs ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\fabs(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c453e31f54c0feda"></a>
## `lmx_cephes_fdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ia` | `int` | Параметр исходного C-объявления. |
| `ib` | `int` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_fdtr ( int ia , int ib , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\fdtr(ia := input_ia; ib := input_ib; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_996fbef5919c8956"></a>
## `lmx_cephes_fdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ia` | `int` | Параметр исходного C-объявления. |
| `ib` | `int` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_fdtrc ( int ia , int ib , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\fdtrc(ia := input_ia; ib := input_ib; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcae7805832092b5"></a>
## `lmx_cephes_fdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ia` | `int` | Параметр исходного C-объявления. |
| `ib` | `int` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_fdtri ( int ia , int ib , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\fdtri(ia := input_ia; ib := input_ib; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4865d2fab3cdfd57"></a>
## `lmx_cephes_floor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_floor ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\floor(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fe0ddce9b8a55e6"></a>
## `lmx_cephes_frexp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `pw2` | `int *` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_frexp ( double x , int * pw2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\frexp(x := input_x; pw2 := input_pw2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bf54a6c5d8fab87"></a>
## `lmx_cephes_gamma`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_gamma ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\gamma(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41ebe945bc9f9968"></a>
## `lmx_cephes_gdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_gdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\gdtr(a := input_a; b := input_b; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_566a23eb87d7595d"></a>
## `lmx_cephes_gdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_gdtrc ( double a , double b , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\gdtrc(a := input_a; b := input_b; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c15fae9fbbe95bd2"></a>
## `lmx_cephes_hyp2f0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `err` | `double *` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_hyp2f0 ( double a , double b , double x , int type , double * err )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\hyp2f0(a := input_a; b := input_b; x := input_x; type := input_type; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50287f84c7eb321c"></a>
## `lmx_cephes_hyp2f1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_hyp2f1 ( double a , double b , double c , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\hyp2f1(a := input_a; b := input_b; c := input_c; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ab82dd99bb7d232"></a>
## `lmx_cephes_hyperg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_hyperg ( double a , double b , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\hyperg(a := input_a; b := input_b; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20a89ab2d387434d"></a>
## `lmx_cephes_hypot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_hypot ( double x , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\hypot(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b69cf027ab912fc"></a>
## `lmx_cephes_i0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_i0 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\i0(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59ef14d2fa826279"></a>
## `lmx_cephes_i0e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_i0e ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\i0e(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b394033154b56874"></a>
## `lmx_cephes_i1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_i1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\i1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f40f329e00ddff66"></a>
## `lmx_cephes_i1e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_i1e ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\i1e(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed9f71827176b4eb"></a>
## `lmx_cephes_igam`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_igam ( double a , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\igam(a := input_a; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff5664c65ac90418"></a>
## `lmx_cephes_igamc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_igamc ( double a , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\igamc(a := input_a; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30214e8682b4a6d1"></a>
## `lmx_cephes_igami`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `y0` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_igami ( double a , double y0 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\igami(a := input_a; y0 := input_y0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be93f7badc87f7dd"></a>
## `lmx_cephes_incbet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aa` | `double` | Параметр исходного C-объявления. |
| `bb` | `double` | Параметр исходного C-объявления. |
| `xx` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_incbet ( double aa , double bb , double xx )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\incbet(aa := input_aa; bb := input_bb; xx := input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_58112c544d8114ce"></a>
## `lmx_cephes_incbi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aa` | `double` | Параметр исходного C-объявления. |
| `bb` | `double` | Параметр исходного C-объявления. |
| `yy0` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_incbi ( double aa , double bb , double yy0 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\incbi(aa := input_aa; bb := input_bb; yy0 := input_yy0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df723c3806466f09"></a>
## `lmx_cephes_isfinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_isfinite ( double x )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\isfinite(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb1d2f31c3d08586"></a>
## `lmx_cephes_isnan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_isnan ( double x )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\isnan(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c2d3f6dc47dd96f"></a>
## `lmx_cephes_iv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_iv ( double v , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\iv(v := input_v; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_616cc384f435c862"></a>
## `lmx_cephes_j0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_j0 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\j0(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fde57f70be327a65"></a>
## `lmx_cephes_j1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_j1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\j1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_017328047092df67"></a>
## `lmx_cephes_jn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_jn ( int n , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\jn(n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fbe34eb57b8fec77"></a>
## `lmx_cephes_jv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_jv ( double n , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\jv(n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a8f219dc59e0f23"></a>
## `lmx_cephes_k0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_k0 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\k0(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7783b2f99901ada6"></a>
## `lmx_cephes_k0e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_k0e ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\k0e(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_082329147ff27dab"></a>
## `lmx_cephes_k1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_k1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\k1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3606bfbf803200"></a>
## `lmx_cephes_k1e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_k1e ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\k1e(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f8627eb51453e62"></a>
## `lmx_cephes_kn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nn` | `int` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_kn ( int nn , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\kn(nn := input_nn; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d0c572c6f8a0a5f"></a>
## `lmx_cephes_kolmogi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_kolmogi ( double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\kolmogi(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_352d21b2df962a7b"></a>
## `lmx_cephes_kolmogorov`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_kolmogorov ( double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\kolmogorov(y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9fb036b4deff8fa"></a>
## `lmx_cephes_lbeta`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_lbeta ( double a , double b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\lbeta(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a478906bb005183"></a>
## `lmx_cephes_ldexp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `pw2` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_ldexp ( double x , int pw2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\ldexp(x := input_x; pw2 := input_pw2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80a79e8e9c782b07"></a>
## `lmx_cephes_lgam`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_lgam ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\lgam(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3a357fa97b30a34"></a>
## `lmx_cephes_log`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_log ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\log(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edf5bff2e4c2e8d0"></a>
## `lmx_cephes_log10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_log10 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\log10(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac06760dd65e0edb"></a>
## `lmx_cephes_log1p`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_log1p ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\log1p(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e816e1b7f7cfe00"></a>
## `lmx_cephes_log2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_log2 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\log2(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a187df77e099022"></a>
## `lmx_cephes_mtherr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `char *` | Параметр исходного C-объявления. |
| `code` | `int` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_mtherr ( char * name , int code )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\mtherr(name := input_name; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea507ad91d925964"></a>
## `lmx_cephes_nbdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_nbdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\nbdtr(k := input_k; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7807d590b7e6205e"></a>
## `lmx_cephes_nbdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_nbdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\nbdtrc(k := input_k; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b073c73baa3ee385"></a>
## `lmx_cephes_nbdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_nbdtri ( int k , int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\nbdtri(k := input_k; n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6c2d7ef91645c69"></a>
## `lmx_cephes_ndtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_ndtr ( double a )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\ndtr(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f95e398fdfa64a9a"></a>
## `lmx_cephes_ndtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `y0` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_ndtri ( double y0 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\ndtri(y0 := input_y0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3887f01ee3306290"></a>
## `lmx_cephes_onef2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `err` | `double *` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_onef2 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\onef2(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a055bd6490b30c33"></a>
## `lmx_cephes_p1evl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `coef` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_p1evl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\p1evl(x := input_x; coef := input_coef; N := input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16fdb4ea79d2f459"></a>
## `lmx_cephes_pdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `m` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_pdtr ( int k , double m )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\pdtr(k := input_k; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091c70c14424b659"></a>
## `lmx_cephes_pdtrc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `m` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_pdtrc ( int k , double m )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\pdtrc(k := input_k; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5ad1332305dd793"></a>
## `lmx_cephes_pdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_pdtri ( int k , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\pdtri(k := input_k; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36c7d9582c3b9667"></a>
## `lmx_cephes_polevl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `coef` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_polevl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\polevl(x := input_x; coef := input_coef; N := input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6847b79377ea5d9"></a>
## `lmx_cephes_pow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_pow ( double x , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\pow(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e15da4c096424a9"></a>
## `lmx_cephes_powi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `nn` | `int` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_powi ( double x , int nn )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\powi(x := input_x; nn := input_nn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c1524978f2145f9"></a>
## `lmx_cephes_psi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_psi ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\psi(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34f901217b6203d"></a>
## `lmx_cephes_radian`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `double` | Параметр исходного C-объявления. |
| `m` | `double` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_radian ( double d , double m , double s )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\radian(d := input_d; m := input_m; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3290dcc3350c1ec6"></a>
## `lmx_cephes_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_round ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\round(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48b8519ef3f82eda"></a>
## `lmx_cephes_signbit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern int lmx_cephes_signbit ( double x )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\cephes\signbit(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_094c01a96c8b3ba0"></a>
## `lmx_cephes_sin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_sin ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\sin(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5fb67267e74e3fb"></a>
## `lmx_cephes_sindg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_sindg ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\sindg(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e158425d03ad201f"></a>
## `lmx_cephes_sinh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_sinh ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\sinh(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a81ee6f87fe5c0a3"></a>
## `lmx_cephes_smirnov`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `e` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_smirnov ( int n , double e )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\smirnov(n := input_n; e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63f7fc0bed4fb38b"></a>
## `lmx_cephes_smirnovi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_smirnovi ( int n , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\smirnovi(n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea061486af6a4996"></a>
## `lmx_cephes_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_sqrt ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\sqrt(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf6f05ddc57f5e64"></a>
## `lmx_cephes_stdtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `t` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_stdtr ( int k , double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\stdtr(k := input_k; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e26c6f443f5d18d0"></a>
## `lmx_cephes_stdtri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `p` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_stdtri ( int k , double p )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\stdtri(k := input_k; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6aa6da07e327a33"></a>
## `lmx_cephes_struve`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_struve ( double v , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\struve(v := input_v; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ae68267f3453f3f"></a>
## `lmx_cephes_tan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_tan ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\tan(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7997c922227d0171"></a>
## `lmx_cephes_tandg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_tandg ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\tandg(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f7b99dcac384602"></a>
## `lmx_cephes_tanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_tanh ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\tanh(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b682b2a0c3c3a97c"></a>
## `lmx_cephes_threef0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `err` | `double *` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_threef0 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\threef0(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85e7ada6e657044e"></a>
## `lmx_cephes_y0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_y0 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\y0(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_978dd0d6fe5fa5f7"></a>
## `lmx_cephes_y1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_y1 ( double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\y1(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8eb03180ce9191b"></a>
## `lmx_cephes_yn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_yn ( int n , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\yn(n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c7bbe4f67ddc74f"></a>
## `lmx_cephes_yv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
extern double lmx_cephes_yv ( double v , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\cephes\yv(v := input_v; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_cephes.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
