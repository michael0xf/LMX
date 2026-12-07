# numeric_extra:cminpack — справка по методам

Закреплённая версия исходников: `1.3.15 / 49a7ea4e6edf`. Лицензия: Разрешительная лицензия MINPACK (требуется указание University of Chicago).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `const double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `xp` | `double *` | Параметр исходного C-объявления. |
| `fvecp` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `err` | `double *` | Параметр исходного C-объявления. |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\chkder(m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xp := input_xp; fvecp := input_fvecp; mode := input_mode; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `ldr` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `const int *` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\covar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `fsumsq` | `double` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `ldr` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `const int *` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\covar1(m := input_m; n := input_n; fsumsq := input_fsumsq; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `const double *` | Параметр исходного C-объявления. |
| `lr` | `int` | Параметр исходного C-объявления. |
| `diag` | `const double *` | Параметр исходного C-объявления. |
| `qtb` | `const double *` | Параметр исходного C-объявления. |
| `delta` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\dogleg(n := input_n; r := input_r; lr := input_lr; diag := input_diag; qtb := input_qtb; delta := input_delta; x := input_x; wa1 := input_wa1; wa2 := input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `int` | Параметр исходного C-объявления. |

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\fit\cminpack\dpmpar(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `const double *` | Параметр исходного C-объявления. |

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\fit\cminpack\enorm(n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `const double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `ml` | `int` | Параметр исходного C-объявления. |
| `mu` | `int` | Параметр исходного C-объявления. |
| `epsfcn` | `double` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\fdjac1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; wa1 := input_wa1; wa2 := input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `const double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `epsfcn` | `double` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\fdjac2(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; epsfcn := input_epsfcn; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `xtol` | `double` | Параметр исходного C-объявления. |
| `maxfev` | `int` | Параметр исходного C-объявления. |
| `ml` | `int` | Параметр исходного C-объявления. |
| `mu` | `int` | Параметр исходного C-объявления. |
| `epsfcn` | `double` | Параметр исходного C-объявления. |
| `diag` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `factor` | `double` | Параметр исходного C-объявления. |
| `nprint` | `int` | Параметр исходного C-объявления. |
| `nfev` | `int *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `lr` | `int` | Параметр исходного C-объявления. |
| `qtf` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |
| `wa3` | `double *` | Параметр исходного C-объявления. |
| `wa4` | `double *` | Параметр исходного C-объявления. |

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\hybrd(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; xtol := input_xtol; maxfev := input_maxfev; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |
| `lwa` | `int` | Параметр исходного C-объявления. |

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\hybrd1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; wa := input_wa; lwa := input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `xtol` | `double` | Параметр исходного C-объявления. |
| `maxfev` | `int` | Параметр исходного C-объявления. |
| `diag` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `factor` | `double` | Параметр исходного C-объявления. |
| `nprint` | `int` | Параметр исходного C-объявления. |
| `nfev` | `int *` | Параметр исходного C-объявления. |
| `njev` | `int *` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `lr` | `int` | Параметр исходного C-объявления. |
| `qtf` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |
| `wa3` | `double *` | Параметр исходного C-объявления. |
| `wa4` | `double *` | Параметр исходного C-объявления. |

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\hybrj(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xtol := input_xtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |
| `lwa` | `int` | Параметр исходного C-объявления. |

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\hybrj1(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; wa := input_wa; lwa := input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `ftol` | `double` | Параметр исходного C-объявления. |
| `xtol` | `double` | Параметр исходного C-объявления. |
| `gtol` | `double` | Параметр исходного C-объявления. |
| `maxfev` | `int` | Параметр исходного C-объявления. |
| `diag` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `factor` | `double` | Параметр исходного C-объявления. |
| `nprint` | `int` | Параметр исходного C-объявления. |
| `nfev` | `int *` | Параметр исходного C-объявления. |
| `njev` | `int *` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `qtf` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |
| `wa3` | `double *` | Параметр исходного C-объявления. |
| `wa4` | `double *` | Параметр исходного C-объявления. |

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmder(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |
| `lwa` | `int` | Параметр исходного C-объявления. |

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmder1(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `ftol` | `double` | Параметр исходного C-объявления. |
| `xtol` | `double` | Параметр исходного C-объявления. |
| `gtol` | `double` | Параметр исходного C-объявления. |
| `maxfev` | `int` | Параметр исходного C-объявления. |
| `epsfcn` | `double` | Параметр исходного C-объявления. |
| `diag` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `factor` | `double` | Параметр исходного C-объявления. |
| `nprint` | `int` | Параметр исходного C-объявления. |
| `nfev` | `int *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `qtf` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |
| `wa3` | `double *` | Параметр исходного C-объявления. |
| `wa4` | `double *` | Параметр исходного C-объявления. |

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmdif(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `iwa` | `int *` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |
| `lwa` | `int` | Параметр исходного C-объявления. |

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmdif1(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; iwa := input_iwa; wa := input_wa; lwa := input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `ldr` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `const int *` | Параметр исходного C-объявления. |
| `diag` | `const double *` | Параметр исходного C-объявления. |
| `qtb` | `const double *` | Параметр исходного C-объявления. |
| `delta` | `double` | Параметр исходного C-объявления. |
| `par` | `double *` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `sdiag` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmpar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; delta := input_delta; par := input_par; x := input_x; sdiag := input_sdiag; wa1 := input_wa1; wa2 := input_wa2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `ftol` | `double` | Параметр исходного C-объявления. |
| `xtol` | `double` | Параметр исходного C-объявления. |
| `gtol` | `double` | Параметр исходного C-объявления. |
| `maxfev` | `int` | Параметр исходного C-объявления. |
| `diag` | `double *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |
| `factor` | `double` | Параметр исходного C-объявления. |
| `nprint` | `int` | Параметр исходного C-объявления. |
| `nfev` | `int *` | Параметр исходного C-объявления. |
| `njev` | `int *` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `qtf` | `double *` | Параметр исходного C-объявления. |
| `wa1` | `double *` | Параметр исходного C-объявления. |
| `wa2` | `double *` | Параметр исходного C-объявления. |
| `wa3` | `double *` | Параметр исходного C-объявления. |
| `wa4` | `double *` | Параметр исходного C-объявления. |

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmstr(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Параметр исходного C-объявления. |
| `p` | `void *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `fvec` | `double *` | Параметр исходного C-объявления. |
| `fjac` | `double *` | Параметр исходного C-объявления. |
| `ldfjac` | `int` | Параметр исходного C-объявления. |
| `tol` | `double` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |
| `lwa` | `int` | Параметр исходного C-объявления. |

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\fit\cminpack\lmstr1(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `q` | `double *` | Параметр исходного C-объявления. |
| `ldq` | `int` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\qform(m := input_m; n := input_n; q := input_q; ldq := input_ldq; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double *` | Параметр исходного C-объявления. |
| `lda` | `int` | Параметр исходного C-объявления. |
| `pivot` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `int *` | Параметр исходного C-объявления. |
| `lipvt` | `int` | Параметр исходного C-объявления. |
| `rdiag` | `double *` | Параметр исходного C-объявления. |
| `acnorm` | `double *` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\qrfac(m := input_m; n := input_n; a := input_a; lda := input_lda; pivot := input_pivot; ipvt := input_ipvt; lipvt := input_lipvt; rdiag := input_rdiag; acnorm := input_acnorm; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `ldr` | `int` | Параметр исходного C-объявления. |
| `ipvt` | `const int *` | Параметр исходного C-объявления. |
| `diag` | `const double *` | Параметр исходного C-объявления. |
| `qtb` | `const double *` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `sdiag` | `double *` | Параметр исходного C-объявления. |
| `wa` | `double *` | Параметр исходного C-объявления. |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\qrsolv(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; x := input_x; sdiag := input_sdiag; wa := input_wa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double *` | Параметр исходного C-объявления. |
| `lda` | `int` | Параметр исходного C-объявления. |
| `v` | `const double *` | Параметр исходного C-объявления. |
| `w` | `const double *` | Параметр исходного C-объявления. |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\r1mpyq(m := input_m; n := input_n; a := input_a; lda := input_lda; v := input_v; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `s` | `double *` | Параметр исходного C-объявления. |
| `ls` | `int` | Параметр исходного C-объявления. |
| `u` | `const double *` | Параметр исходного C-объявления. |
| `v` | `double *` | Параметр исходного C-объявления. |
| `w` | `double *` | Параметр исходного C-объявления. |
| `sing` | `int *` | Параметр исходного C-объявления. |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\r1updt(m := input_m; n := input_n; s := input_s; ls := input_ls; u := input_u; v := input_v; w := input_w; sing := input_sing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `ldr` | `int` | Параметр исходного C-объявления. |
| `w` | `const double *` | Параметр исходного C-объявления. |
| `b` | `double *` | Параметр исходного C-объявления. |
| `alpha` | `double *` | Параметр исходного C-объявления. |
| `cos` | `double *` | Параметр исходного C-объявления. |
| `sin` | `double *` | Параметр исходного C-объявления. |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\fit\cminpack\rwupdt(n := input_n; r := input_r; ldr := input_ldr; w := input_w; b := input_b; alpha := input_alpha; cos := input_cos; sin := input_sin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
