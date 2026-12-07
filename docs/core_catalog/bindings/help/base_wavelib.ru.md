# base:wavelib — справка по методам

Закреплённая версия исходников: `snapshot 2025-12-12`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `N` | `int` | Параметр исходного C-объявления. |
| `L` | `int` | Параметр исходного C-объявления. |

```c
conv_object conv_init ( int N , int L )
```

**Native result:** `conv_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\conv_init(N := input_N; L := input_L)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\cwt(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cwt_object` | Параметр исходного C-объявления. |

```c
void cwt_free ( cwt_object object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\cwt_free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wave` | `const char *` | Параметр исходного C-объявления. |
| `param` | `double` | Параметр исходного C-объявления. |
| `siglength` | `int` | Параметр исходного C-объявления. |
| `dt` | `double` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Native result:** `cwt_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\cwt_init(wave := input_wave; param := input_param; siglength := input_siglength; dt := input_dt; J := input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |

```c
void cwt_summary ( cwt_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\cwt_summary(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Параметр исходного C-объявления. |
| `signal` | `double *` | Параметр исходного C-объявления. |
| `denoised` | `double *` | Параметр исходного C-объявления. |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `denoise_object` | Параметр исходного C-объявления. |

```c
void denoise_free ( denoise_object object )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `length` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `wname` | `const char *` | Параметр исходного C-объявления. |

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Native result:** `denoise_object`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `A` | `double *` | Параметр исходного C-объявления. |
| `row` | `int` | Параметр исходного C-объявления. |
| `col` | `int` | Параметр исходного C-объявления. |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\dispWT2Coeffs(A := input_A; row := input_row; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\dwpt(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void dwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\dwt(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `inp` | `double *` | Параметр исходного C-объявления. |

```c
double * dwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\dwt2(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `N` | `int` | Параметр исходного C-объявления. |
| `sgn` | `int` | Параметр исходного C-объявления. |

```c
fft_object fft_init ( int N , int sgn )
```

hsfft.c

Создано: апрель 14, 2013
Автор: Рафат Хусейн

**Native result:** `fft_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\fft_init(N := input_N; sgn := input_sgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `N` | `int` | Параметр исходного C-объявления. |
| `sgn` | `int` | Параметр исходного C-объявления. |

```c
fft_real_object fft_real_init ( int N , int sgn )
```

реальный.с

Создано: апрель 20, 2013
Автор: Рафат Хусейн

**Native result:** `fft_real_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\fft_real_init(N := input_N; sgn := input_sgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `N` | `int` | Параметр исходного C-объявления. |

```c
int getCWTScaleLength ( int N )
```

**Native result:** `int`.

**Пример LMX:**

```lm2
math\transform\wavelib\getCWTScaleLength(8)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
math\transform\wavelib\getCWTScaleLength(N := input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `X` | `int` | Параметр исходного C-объявления. |
| `Y` | `int` | Параметр исходного C-объявления. |
| `coeffs` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\getDWPTCoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `X` | `int` | Параметр исходного C-объявления. |

```c
int getDWPTNodelength ( wpt_object wt , int X )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\transform\wavelib\getDWPTNodelength(wt := input_wt; X := input_X)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `coeff` | `double *` | Параметр исходного C-объявления. |
| `length` | `int *` | Параметр исходного C-объявления. |
| `ctype` | `const char *` | Параметр исходного C-объявления. |
| `ext` | `const char *` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `lpr` | `double *` | Параметр исходного C-объявления. |
| `hpr` | `double *` | Параметр исходного C-объявления. |
| `lf` | `int` | Параметр исходного C-объявления. |
| `siglength` | `int` | Параметр исходного C-объявления. |
| `reccoeff` | `double *` | Параметр исходного C-объявления. |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `wavecoeffs` | `double *` | Параметр исходного C-объявления. |

```c
double * getDWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\getDWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `wavecoeffs` | `double *` | Параметр исходного C-объявления. |

```c
double * getMODWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\getMODWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `wavecoeffs` | `double *` | Параметр исходного C-объявления. |

```c
double * getSWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\getSWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `wcoeffs` | `double *` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `type` | `char *` | Параметр исходного C-объявления. |
| `rows` | `int *` | Параметр исходного C-объявления. |
| `cols` | `int *` | Параметр исходного C-объявления. |

```c
double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\getWT2Coeffs(wt := input_wt; wcoeffs := input_wcoeffs; level := input_level; type := input_type; rows := input_rows; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Параметр исходного C-объявления. |
| `X` | `int` | Параметр исходного C-объявления. |
| `Y` | `int` | Параметр исходного C-объявления. |
| `coeffs` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\getWTREECoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Параметр исходного C-объявления. |
| `X` | `int` | Параметр исходного C-объявления. |

```c
int getWTREENodelength ( wtree_object wt , int X )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\transform\wavelib\getWTREENodelength(wt := input_wt; X := input_X)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |
| `cwtop` | `double *` | Параметр исходного C-объявления. |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\icwt(wt := input_wt; cwtop := input_cwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `dwtop` | `double *` | Параметр исходного C-объявления. |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\idwpt(wt := input_wt; dwtop := input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `dwtop` | `double *` | Параметр исходного C-объявления. |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\idwt(wt := input_wt; dwtop := input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `wavecoeff` | `double *` | Параметр исходного C-объявления. |
| `oup` | `double *` | Параметр исходного C-объявления. |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\idwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `dwtop` | `double *` | Параметр исходного C-объявления. |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\imodwt(wt := input_wt; dwtop := input_dwtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `wavecoeff` | `double *` | Параметр исходного C-объявления. |
| `oup` | `double *` | Параметр исходного C-объявления. |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\imodwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `swtop` | `double *` | Параметр исходного C-объявления. |

```c
void iswt ( wt_object wt , double * swtop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\iswt(wt := input_wt; swtop := input_swtop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `wavecoeffs` | `double *` | Параметр исходного C-объявления. |
| `oup` | `double *` | Параметр исходного C-объявления. |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\iswt2(wt := input_wt; wavecoeffs := input_wavecoeffs; oup := input_oup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |

```c
double mad ( double * x , int N )
```

**Native result:** `double`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void modwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\modwt(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `inp` | `double *` | Параметр исходного C-объявления. |

```c
double * modwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\modwt2(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signal` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `wname` | `const char *` | Параметр исходного C-объявления. |
| `cmethod` | `const char *` | Параметр исходного C-объявления. |
| `ext` | `const char *` | Параметр исходного C-объявления. |
| `thresh` | `const char *` | Параметр исходного C-объявления. |
| `denoised` | `double *` | Параметр исходного C-объявления. |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setCWTPadding(wt := input_wt; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |
| `scale` | `const double *` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `s0` | `double` | Параметр исходного C-объявления. |
| `dj` | `double` | Параметр исходного C-объявления. |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setCWTScaleVector(wt := input_wt; scale := input_scale; J := input_J; s0 := input_s0; dj := input_dj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `cwt_object` | Параметр исходного C-объявления. |
| `s0` | `double` | Параметр исходного C-объявления. |
| `dj` | `double` | Параметр исходного C-объявления. |
| `type` | `const char *` | Параметр исходного C-объявления. |
| `power` | `int` | Параметр исходного C-объявления. |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setCWTScales(wt := input_wt; s0 := input_s0; dj := input_dj; type := input_type; power := input_power)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `entropy` | `const char *` | Параметр исходного C-объявления. |
| `eparam` | `double` | Параметр исходного C-объявления. |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setDWPTEntropy(wt := input_wt; entropy := input_entropy; eparam := input_eparam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |
| `extension` | `const char *` | Параметр исходного C-объявления. |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setDWPTExtension(wt := input_wt; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `extension` | `const char *` | Параметр исходного C-объявления. |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setDWT2Extension(wt := input_wt; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `extension` | `const char *` | Параметр исходного C-объявления. |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setDWTExtension(wt := input_wt; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Параметр исходного C-объявления. |
| `dmethod` | `const char *` | Параметр исходного C-объявления. |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Параметр исходного C-объявления. |
| `thresh` | `const char *` | Параметр исходного C-объявления. |
| `level` | `const char *` | Параметр исходного C-объявления. |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Параметр исходного C-объявления. |
| `extension` | `const char *` | Параметр исходного C-объявления. |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `denoise_object` | Параметр исходного C-объявления. |
| `wmethod` | `const char *` | Параметр исходного C-объявления. |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `cmethod` | `const char *` | Параметр исходного C-объявления. |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setWTConv(wt := input_wt; cmethod := input_cmethod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Параметр исходного C-объявления. |
| `extension` | `const char *` | Параметр исходного C-объявления. |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\setWTREEExtension(wt := input_wt; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signal` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `wname` | `const char *` | Параметр исходного C-объявления. |
| `method` | `const char *` | Параметр исходного C-объявления. |
| `ext` | `const char *` | Параметр исходного C-объявления. |
| `thresh` | `const char *` | Параметр исходного C-объявления. |
| `level` | `const char *` | Параметр исходного C-объявления. |
| `denoised` | `double *` | Параметр исходного C-объявления. |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void swt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\swt(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |
| `inp` | `double *` | Параметр исходного C-объявления. |

```c
double * swt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\transform\wavelib\swt2(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `signal` | `double *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |
| `wname` | `const char *` | Параметр исходного C-объявления. |
| `method` | `const char *` | Параметр исходного C-объявления. |
| `ext` | `const char *` | Параметр исходного C-объявления. |
| `thresh` | `const char *` | Параметр исходного C-объявления. |
| `level` | `const char *` | Параметр исходного C-объявления. |
| `denoised` | `double *` | Параметр исходного C-объявления. |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `wave_object` | Параметр исходного C-объявления. |

```c
void wave_free ( wave_object object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wave_free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wname` | `const char *` | Параметр исходного C-объявления. |

```c
wave_object wave_init ( const char * wname )
```

**Native result:** `wave_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\wave_init(wname := input_wname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `wave_object` | Параметр исходного C-объявления. |

```c
void wave_summary ( wave_object obj )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wave_summary(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `wpt_object` | Параметр исходного C-объявления. |

```c
void wpt_free ( wpt_object object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wpt_free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wave` | `wave_object` | Параметр исходного C-объявления. |
| `siglength` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |

```c
wpt_object wpt_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wpt_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\wpt_init(wave := input_wave; siglength := input_siglength; J := input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wpt_object` | Параметр исходного C-объявления. |

```c
void wpt_summary ( wpt_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wpt_summary(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |

```c
void wt2_free ( wt2_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt2_free(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wave` | `wave_object` | Параметр исходного C-объявления. |
| `method` | `const char *` | Параметр исходного C-объявления. |
| `rows` | `int` | Параметр исходного C-объявления. |
| `cols` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Native result:** `wt2_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt2_init(wave := input_wave; method := input_method; rows := input_rows; cols := input_cols; J := input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt2_object` | Параметр исходного C-объявления. |

```c
void wt2_summary ( wt2_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt2_summary(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `wt_object` | Параметр исходного C-объявления. |

```c
void wt_free ( wt_object object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt_free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wave` | `wave_object` | Параметр исходного C-объявления. |
| `method` | `const char *` | Параметр исходного C-объявления. |
| `siglength` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Native result:** `wt_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt_init(wave := input_wave; method := input_method; siglength := input_siglength; J := input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wt_object` | Параметр исходного C-объявления. |

```c
void wt_summary ( wt_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wt_summary(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Параметр исходного C-объявления. |
| `inp` | `const double *` | Параметр исходного C-объявления. |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wtree(wt := input_wt; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `wtree_object` | Параметр исходного C-объявления. |

```c
void wtree_free ( wtree_object object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wtree_free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wave` | `wave_object` | Параметр исходного C-объявления. |
| `siglength` | `int` | Параметр исходного C-объявления. |
| `J` | `int` | Параметр исходного C-объявления. |

```c
wtree_object wtree_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wtree_object`.

**Форма вызова:**

```lm2
math\transform\wavelib\wtree_init(wave := input_wave; siglength := input_siglength; J := input_J)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `wt` | `wtree_object` | Параметр исходного C-объявления. |

```c
void wtree_summary ( wtree_object wt )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\transform\wavelib\wtree_summary(wt := input_wt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
