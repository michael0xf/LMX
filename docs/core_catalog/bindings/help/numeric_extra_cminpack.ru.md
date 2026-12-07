# numeric_extra:cminpack — справка по методам

Закреплённая версия исходников: `1.3.15 / 49a7ea4e6edf`. Лицензия: Разрешительная лицензия MINPACK (требуется указание University of Chicago).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `xp` | `@double` | — |
| `fvecp` | `@double` | — |
| `mode` | `int` | — |
| `err` | `@double` | — |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Форма вызова [`chkder`](../math.lm2#L2388):**

```lm2
math\fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Форма вызова [`covar`](../math.lm2#L2596):**

```lm2
math\fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `fsumsq` | `double` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Форма вызова [`covar1`](../math.lm2#L2412):**

```lm2
math\fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `r` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `lr` | `int` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `delta` | `double` | — |
| `x` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Форма вызова [`dogleg`](../math.lm2#L2361):**

```lm2
math\fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | — |

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Форма вызова [`dpmpar`](../math.lm2#L1844):**

```lm2
math\fit\cminpack\dpmpar(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `x` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Форма вызова [`enorm`](../math.lm2#L2336):**

```lm2
math\fit\cminpack\enorm(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Native result:** `int`.

**Форма вызова [`fdjac1`](../math.lm2#L1988):**

```lm2
math\fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `epsfcn` | `double` | — |
| `wa` | `@double` | — |

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Форма вызова [`fdjac2`](../math.lm2#L1872):**

```lm2
math\fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `xtol` | `double` | — |
| `maxfev` | `int` | — |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова [`hybrd`](../math.lm2#L2044):**

```lm2
math\fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова [`hybrd1`](../math.lm2#L2068):**

```lm2
math\fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_nn` | `c.cminpack_funcder_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `xtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова [`hybrj`](../math.lm2#L2208):**

```lm2
math\fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_nn` | `c.cminpack_funcder_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова [`hybrj1`](../math.lm2#L2236):**

```lm2
math\fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_mn` | `c.cminpack_funcder_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова [`lmder`](../math.lm2#L2156):**

```lm2
math\fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnder_mn` | `c.cminpack_funcder_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `ipvt` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова [`lmder1`](../math.lm2#L2100):**

```lm2
math\fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `epsfcn` | `double` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова [`lmdif`](../math.lm2#L1928):**

```lm2
math\fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `tol` | `double` | — |
| `iwa` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова [`lmdif1`](../math.lm2#L1956):**

```lm2
math\fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `delta` | `double` | — |
| `par` | `@double` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Форма вызова [`lmpar`](../math.lm2#L2552):**

```lm2
math\fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnderstr_mn` | `c.cminpack_funcderstr_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова [`lmstr`](../math.lm2#L2292):**

```lm2
math\fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fcnderstr_mn` | `c.cminpack_funcderstr_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `ipvt` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова [`lmstr1`](../math.lm2#L2324):**

```lm2
math\fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `q` | `@double` | — |
| `ldq` | `int` | — |
| `wa` | `@double` | — |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Форма вызова [`qform`](../math.lm2#L2498):**

```lm2
math\fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `pivot` | `int` | — |
| `ipvt` | `@int` | — |
| `lipvt` | `int` | — |
| `rdiag` | `@double` | — |
| `acnorm` | `@double` | — |
| `wa` | `@double` | — |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Форма вызова [`qrfac`](../math.lm2#L2481):**

```lm2
math\fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa` | `@double` | — |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Форма вызова [`qrsolv`](../math.lm2#L2577):**

```lm2
math\fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `v` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `w` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Форма вызова [`r1mpyq`](../math.lm2#L2431):**

```lm2
math\fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `s` | `@double` | — |
| `ls` | `int` | — |
| `u` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `v` | `@double` | — |
| `w` | `@double` | — |
| `sing` | `@int` | — |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Форма вызова [`r1updt`](../math.lm2#L2454):**

```lm2
math\fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `w` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `b` | `@double` | — |
| `alpha` | `@double` | — |
| `cos` | `@double` | — |
| `sin` | `@double` | — |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Форма вызова [`rwupdt`](../math.lm2#L2521):**

```lm2
math\fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
