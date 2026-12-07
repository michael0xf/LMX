# base:stroud_rule — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_dd7e63da60204428"></a>
## `lmx_stroud_ball_f1_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `center` | `double [ ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_f1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(func := input_func; n := input_n; center := input_center; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98a0cbc63989ff6b"></a>
## `lmx_stroud_ball_f3_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `center` | `double [ ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_f3_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(func := input_func; n := input_n; center := input_center; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d3dd27267a1c095"></a>
## `lmx_stroud_ball_monomial_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `int [ ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_monomial_nd ( int n , int p [ ] , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(n := input_n; p := input_p; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa293bef8e8da13c"></a>
## `lmx_stroud_ball_unit_07_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b973aabd259539f"></a>
## `lmx_stroud_ball_unit_14_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9504484a69cb4842"></a>
## `lmx_stroud_ball_unit_15_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ecd70706460ff447"></a>
## `lmx_stroud_ball_unit_f1_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_f1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6fb7da4f2653517"></a>
## `lmx_stroud_ball_unit_f3_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_f3_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b4c9c5c84be171a"></a>
## `lmx_stroud_ball_unit_volume_3d`

### Аргументы

Без аргументов.

```c
double lmx_stroud_ball_unit_volume_3d ( void )
```

**Native result:** `double`.

**Пример LMX:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4.1887902047863905. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50f15f82b50d24fb"></a>
## `lmx_stroud_ball_unit_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf2e9df10c3e64ab"></a>
## `lmx_stroud_ball_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_volume_3d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72f369207abfc050"></a>
## `lmx_stroud_ball_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ball_volume_nd ( int n , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(n := input_n; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d30265383ff5ca27"></a>
## `lmx_stroud_c1_geg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `double` | Параметр исходного C-объявления. |
| `expon` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_c1_geg_monomial_integral ( double alpha , int expon )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(alpha := input_alpha; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bdab8dbd676df1f"></a>
## `lmx_stroud_c1_jac_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |
| `expon` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_c1_jac_monomial_integral ( double alpha , double beta , int expon )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(alpha := input_alpha; beta := input_beta; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf09a54c2f25b567"></a>
## `lmx_stroud_c1_leg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `expon` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_c1_leg_monomial_integral ( int expon )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d12d70a31307ab8"></a>
## `lmx_stroud_circle_annulus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `radius1` | `double` | Параметр исходного C-объявления. |
| `radius2` | `double` | Параметр исходного C-объявления. |
| `nr` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_annulus ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , int nr )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus(func := input_func; center := input_center; radius1 := input_radius1; radius2 := input_radius2; nr := input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2f66fb8690d7d00"></a>
## `lmx_stroud_circle_annulus_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radius1` | `double` | Параметр исходного C-объявления. |
| `radius2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_annulus_area_2d ( double radius1 , double radius2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(radius1 := input_radius1; radius2 := input_radius2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f97c252d46251905"></a>
## `lmx_stroud_circle_annulus_sector`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `radius1` | `double` | Параметр исходного C-объявления. |
| `radius2` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |
| `nr` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_annulus_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , double theta1 , double theta2 , int nr )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(func := input_func; center := input_center; radius1 := input_radius1; radius2 := input_radius2; theta1 := input_theta1; theta2 := input_theta2; nr := input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38cf4392d684cba6"></a>
## `lmx_stroud_circle_annulus_sector_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radius1` | `double` | Параметр исходного C-объявления. |
| `radius2` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_annulus_sector_area_2d ( double radius1 , double radius2 , double theta1 , double theta2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(radius1 := input_radius1; radius2 := input_radius2; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3dc068ea23ecc18"></a>
## `lmx_stroud_circle_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_area_2d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_area_2d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44d81b678a05c09b"></a>
## `lmx_stroud_circle_cap_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_cap_area_2d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22716804c9d869b6"></a>
## `lmx_stroud_circle_cum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `radius` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_cum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int order )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cum(func := input_func; center := input_center; radius := input_radius; order := input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2a82be6f69e6472"></a>
## `lmx_stroud_circle_rt_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `nr` | `int` | Параметр исходного C-объявления. |
| `nt` | `int` | Параметр исходного C-объявления. |
| `nc` | `int` | Параметр исходного C-объявления. |
| `ra` | `double [ ]` | Параметр исходного C-объявления. |
| `rw` | `double [ ]` | Параметр исходного C-объявления. |
| `ta` | `double [ ]` | Параметр исходного C-объявления. |
| `tw` | `double [ ]` | Параметр исходного C-объявления. |
| `cw` | `double *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_circle_rt_set ( int rule , int nr , int nt , int nc , double ra [ ] , double rw [ ] , double ta [ ] , double tw [ ] , double * cw )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_set(rule := input_rule; nr := input_nr; nt := input_nt; nc := input_nc; ra := input_ra; rw := input_rw; ta := input_ta; tw := input_tw; cw := input_cw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f7d3d83a39965f4"></a>
## `lmx_stroud_circle_rt_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `nr` | `int *` | Параметр исходного C-объявления. |
| `nt` | `int *` | Параметр исходного C-объявления. |
| `nc` | `int *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_circle_rt_size ( int rule , int * nr , int * nt , int * nc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_size(rule := input_rule; nr := input_nr; nt := input_nt; nc := input_nc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe4463ccaba2852f"></a>
## `lmx_stroud_circle_rt_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `radius` | `double` | Параметр исходного C-объявления. |
| `nr` | `int` | Параметр исходного C-объявления. |
| `ra` | `double [ ]` | Параметр исходного C-объявления. |
| `rw` | `double [ ]` | Параметр исходного C-объявления. |
| `nt` | `int` | Параметр исходного C-объявления. |
| `ta` | `double [ ]` | Параметр исходного C-объявления. |
| `tw` | `double [ ]` | Параметр исходного C-объявления. |
| `zw` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_rt_sum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int nr , double ra [ ] , double rw [ ] , int nt , double ta [ ] , double tw [ ] , double zw )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(func := input_func; center := input_center; radius := input_radius; nr := input_nr; ra := input_ra; rw := input_rw; nt := input_nt; ta := input_ta; tw := input_tw; zw := input_zw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23aced4951d3a3e5"></a>
## `lmx_stroud_circle_sector`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `radius` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |
| `nr` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius , double theta1 , double theta2 , int nr )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector(func := input_func; center := input_center; radius := input_radius; theta1 := input_theta1; theta2 := input_theta2; nr := input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc2bf4584b255c2b"></a>
## `lmx_stroud_circle_sector_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_sector_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5434ef19de85a68"></a>
## `lmx_stroud_circle_triangle_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_triangle_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_609bf4e9a98107e9"></a>
## `lmx_stroud_circle_xy_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_circle_xy_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2cf54c765dbd05c"></a>
## `lmx_stroud_circle_xy_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_circle_xy_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b6cf91ad3eba4fc"></a>
## `lmx_stroud_circle_xy_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_circle_xy_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e69f21b031d76d1d"></a>
## `lmx_stroud_cn_geg_00_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_geg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14b5bd5cc7148e3e"></a>
## `lmx_stroud_cn_geg_00_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_geg_00_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_792c48473feaf000"></a>
## `lmx_stroud_cn_geg_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_geg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f26c435625cf9050"></a>
## `lmx_stroud_cn_geg_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_geg_01_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71c7da98339021d0"></a>
## `lmx_stroud_cn_geg_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_geg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6098b458c3e91061"></a>
## `lmx_stroud_cn_geg_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_geg_02_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f96b3e082d5727d6"></a>
## `lmx_stroud_cn_geg_03_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_geg_03_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61c8765f2641491f"></a>
## `lmx_stroud_cn_geg_03_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_geg_03_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea9c2af2fcfcb492"></a>
## `lmx_stroud_cn_geg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cn_geg_monomial_integral ( int n , double alpha , int expon [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(n := input_n; alpha := input_alpha; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3b9239df41014be"></a>
## `lmx_stroud_cn_jac_00_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_jac_00_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_058f59116bd7ae10"></a>
## `lmx_stroud_cn_jac_00_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_jac_00_1_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(n := input_n; alpha := input_alpha; beta := input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1e6f8e1b55e5e1c"></a>
## `lmx_stroud_cn_jac_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_jac_01_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0440c5b309b2d4ef"></a>
## `lmx_stroud_cn_jac_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_jac_01_1_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(n := input_n; alpha := input_alpha; beta := input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e68e2b611bd16758"></a>
## `lmx_stroud_cn_jac_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_jac_02_xiu ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(n := input_n; alpha := input_alpha; beta := input_beta; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89f2f4dee6a03815"></a>
## `lmx_stroud_cn_jac_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_jac_02_xiu_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(n := input_n; alpha := input_alpha; beta := input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49f70a3a7bfc106c"></a>
## `lmx_stroud_cn_jac_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `beta` | `double` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cn_jac_monomial_integral ( int n , double alpha , double beta , int expon [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(n := input_n; alpha := input_alpha; beta := input_beta; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b776effc8a3c2eeb"></a>
## `lmx_stroud_cn_leg_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bb91a01010280b8"></a>
## `lmx_stroud_cn_leg_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_01_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cbe61848e0d74b3f"></a>
## `lmx_stroud_cn_leg_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4362c8c29e61711"></a>
## `lmx_stroud_cn_leg_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_02_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d2b38adde2fa606"></a>
## `lmx_stroud_cn_leg_03_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ab55009c97ace03"></a>
## `lmx_stroud_cn_leg_03_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_03_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cad0adb909f1205"></a>
## `lmx_stroud_cn_leg_03_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f91b7a26995db3a1"></a>
## `lmx_stroud_cn_leg_03_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_03_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9557d07e5b3d1a1"></a>
## `lmx_stroud_cn_leg_05_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_773ea8b4868cba1b"></a>
## `lmx_stroud_cn_leg_05_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_05_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ef9a454ae21c815"></a>
## `lmx_stroud_cn_leg_05_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cn_leg_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ba8b64fe66829fa"></a>
## `lmx_stroud_cn_leg_05_2_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_cn_leg_05_2_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47f8576b21f5750a"></a>
## `lmx_stroud_cn_leg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cn_leg_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(n := input_n; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb8d50ab928dedf6"></a>
## `lmx_stroud_cone_unit_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cone_unit_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_572cf84ee3cf5792"></a>
## `lmx_stroud_cone_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cone_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db7fddc183a5a1aa"></a>
## `lmx_stroud_cube_shell_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cube_shell_nd ( double func ( int n , double x [ ] ) , int n , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(func := input_func; n := input_n; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ad2d3904aa03331"></a>
## `lmx_stroud_cube_shell_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cube_shell_volume_nd ( int n , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(n := input_n; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8c34e0e241c1059"></a>
## `lmx_stroud_cube_unit_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cube_unit_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_908f661e789c0d11"></a>
## `lmx_stroud_cube_unit_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `qa` | `double [ ]` | Параметр исходного C-объявления. |
| `qb` | `double [ ]` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |

```c
void lmx_stroud_cube_unit_nd ( double func ( int n , double x [ ] ) , double qa [ ] , double qb [ ] , int n , int k )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(func := input_func; qa := input_qa; qb := input_qb; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a050f42cffbcd016"></a>
## `lmx_stroud_cube_unit_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_cube_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6d5faaaa754c9b1"></a>
## `lmx_stroud_ellipse_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ellipse_area_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d7a5a3499cf6da3"></a>
## `lmx_stroud_ellipse_circumference_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ellipse_circumference_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98e3616312addd46"></a>
## `lmx_stroud_ellipse_eccentricity_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ellipse_eccentricity_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f2da83b17aa628c"></a>
## `lmx_stroud_ellipsoid_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |
| `r3` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ellipsoid_volume_3d ( double r1 , double r2 , double r3 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(r1 := input_r1; r2 := input_r2; r3 := input_r3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17888aa5a879320f"></a>
## `lmx_stroud_en_r2_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69e6e1d6ee7836de"></a>
## `lmx_stroud_en_r2_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_01_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c567f3e65d243d98"></a>
## `lmx_stroud_en_r2_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_66643105b2f99693"></a>
## `lmx_stroud_en_r2_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_02_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98a32c2f5121d91a"></a>
## `lmx_stroud_en_r2_03_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c64c3f7c9569ad5d"></a>
## `lmx_stroud_en_r2_03_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_03_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52647cba0eabab94"></a>
## `lmx_stroud_en_r2_03_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_03_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3624c52ef1c6345f"></a>
## `lmx_stroud_en_r2_03_2_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_03_2_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6f5e2bc311479f6"></a>
## `lmx_stroud_en_r2_03_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63f3037f3b547b7c"></a>
## `lmx_stroud_en_r2_03_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_03_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ccec4fb63a43774"></a>
## `lmx_stroud_en_r2_05_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_638308d5b8f5843a"></a>
## `lmx_stroud_en_r2_05_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_148bc8672ed345c8"></a>
## `lmx_stroud_en_r2_05_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c8d0718769b0286"></a>
## `lmx_stroud_en_r2_05_2_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_2_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24535b1adbda406e"></a>
## `lmx_stroud_en_r2_05_3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_3 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7af75b64601b26aa"></a>
## `lmx_stroud_en_r2_05_3_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_3_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8afeefe2beb54ab2"></a>
## `lmx_stroud_en_r2_05_4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_4 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c9b47f9bce50b38"></a>
## `lmx_stroud_en_r2_05_4_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_4_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d92c734d6d36a58"></a>
## `lmx_stroud_en_r2_05_5`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_5 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_711539856ebe7055"></a>
## `lmx_stroud_en_r2_05_5_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_5_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4771dc46dacec44a"></a>
## `lmx_stroud_en_r2_05_6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_05_6 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e6799fe509d509b"></a>
## `lmx_stroud_en_r2_05_6_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_05_6_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_906238075cd2e91c"></a>
## `lmx_stroud_en_r2_07_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_07_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f44cedbb0e53b6aa"></a>
## `lmx_stroud_en_r2_07_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_07_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc261d05297fb562"></a>
## `lmx_stroud_en_r2_07_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_07_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ce2d02c52774653"></a>
## `lmx_stroud_en_r2_07_2_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_07_2_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3ed75496d716a88"></a>
## `lmx_stroud_en_r2_07_3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_07_3 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a28ab7452a942d8"></a>
## `lmx_stroud_en_r2_07_3_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_07_3_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81b97906a7509ec2"></a>
## `lmx_stroud_en_r2_09_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_09_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7af94166149cd83d"></a>
## `lmx_stroud_en_r2_09_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_09_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6701baf8424a524"></a>
## `lmx_stroud_en_r2_11_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_en_r2_11_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(n := input_n; option := input_option; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47247b31203b552f"></a>
## `lmx_stroud_en_r2_11_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_en_r2_11_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a23250b88bb97457"></a>
## `lmx_stroud_en_r2_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_en_r2_monomial_integral ( int n , int alpha [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_832770604fa2bd8d"></a>
## `lmx_stroud_ep1_glg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `expon` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ep1_glg_monomial_integral ( int expon , double alpha )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(expon := input_expon; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46d810aa43eb3a4b"></a>
## `lmx_stroud_ep1_lag_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `expon` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_ep1_lag_monomial_integral ( int expon )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d687654142b67731"></a>
## `lmx_stroud_epn_glg_00_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_glg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04676ed7c50d81b5"></a>
## `lmx_stroud_epn_glg_00_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_glg_00_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2c387d25b1e8a37"></a>
## `lmx_stroud_epn_glg_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_glg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d491621c48e71016"></a>
## `lmx_stroud_epn_glg_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_glg_01_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ac5c1040a023ff1"></a>
## `lmx_stroud_epn_glg_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_glg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(n := input_n; alpha := input_alpha; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6179eacb9bf67af0"></a>
## `lmx_stroud_epn_glg_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_glg_02_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(n := input_n; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4833be718d34293e"></a>
## `lmx_stroud_epn_glg_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |
| `alpha` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_epn_glg_monomial_integral ( int n , int expon [ ] , double alpha )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(n := input_n; expon := input_expon; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50fda1e14f50a70f"></a>
## `lmx_stroud_epn_lag_00_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_lag_00_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ae0895581218962"></a>
## `lmx_stroud_epn_lag_00_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_lag_00_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c09ff87ac4bdb54f"></a>
## `lmx_stroud_epn_lag_01_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_lag_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e7c38d44f7e35a8"></a>
## `lmx_stroud_epn_lag_01_1_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_lag_01_1_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fe157419b928b12"></a>
## `lmx_stroud_epn_lag_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_epn_lag_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(n := input_n; o := input_o; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78bc9c4a16e01b94"></a>
## `lmx_stroud_epn_lag_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_epn_lag_02_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd81d3b068254bfe"></a>
## `lmx_stroud_epn_lag_monomial_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_epn_lag_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(n := input_n; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e8382774b43c3a0"></a>
## `lmx_stroud_gw_02_xiu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `o` | `int` | Параметр исходного C-объявления. |
| `gamma0` | `double` | Параметр исходного C-объявления. |
| `delta0` | `double` | Параметр исходного C-объявления. |
| `c1` | `double` | Параметр исходного C-объявления. |
| `volume_1d` | `double` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_gw_02_xiu ( int n , int o , double gamma0 , double delta0 , double c1 , double volume_1d , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(n := input_n; o := input_o; gamma0 := input_gamma0; delta0 := input_delta0; c1 := input_c1; volume_1d := input_volume_1d; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4de8928e99cfac6"></a>
## `lmx_stroud_gw_02_xiu_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_gw_02_xiu_size ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c76c47c23ddadf36"></a>
## `lmx_stroud_hexagon_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_hexagon_area_2d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a913caf6954ba3d"></a>
## `lmx_stroud_hexagon_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_hexagon_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cff0bee98231bf5e"></a>
## `lmx_stroud_hexagon_unit_area_2d`

### Аргументы

Без аргументов.

```c
double lmx_stroud_hexagon_unit_area_2d ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91a9f7639092519d"></a>
## `lmx_stroud_hexagon_unit_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_hexagon_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efe95e54e83b627b"></a>
## `lmx_stroud_hexagon_unit_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_hexagon_unit_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55c7d37256505edc"></a>
## `lmx_stroud_i4_factorial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4_factorial ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_686766daeca40dcd"></a>
## `lmx_stroud_i4_factorial2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4_factorial2 ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial2(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec4b8edab8b710f0"></a>
## `lmx_stroud_i4_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `int` | Параметр исходного C-объявления. |
| `i2` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4_max ( int i1 , int i2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_max(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6da25bda5604ac78"></a>
## `lmx_stroud_i4_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `int` | Параметр исходного C-объявления. |
| `i2` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4_min ( int i1 , int i2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_min(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79b18c5f020905a4"></a>
## `lmx_stroud_i4_power`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `int` | Параметр исходного C-объявления. |
| `j` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4_power ( int i , int j )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_power(i := input_i; j := input_j)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70de51bb5a33c4ea"></a>
## `lmx_stroud_i4vec_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |

```c
int lmx_stroud_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_sum(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbf365fb3b64ed62"></a>
## `lmx_stroud_i4vec_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_i4vec_zero ( int n , int a [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_zero(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98eb53ce6a889d55"></a>
## `lmx_stroud_ksub_next2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `in` | `int *` | Параметр исходного C-объявления. |
| `iout` | `int *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_ksub_next2 ( int n , int k , int a [ ] , int * in , int * iout )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ksub_next2(n := input_n; k := input_k; a := input_a; in := input_in; iout := input_iout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_437361ec9b788f1a"></a>
## `lmx_stroud_legendre_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_legendre_set ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set(order := input_order; xtab := input_xtab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b68b120f764242d"></a>
## `lmx_stroud_legendre_set_x1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_legendre_set_x1 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(order := input_order; xtab := input_xtab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e9bb3a75ea5d683"></a>
## `lmx_stroud_legendre_set_x2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_legendre_set_x2 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(order := input_order; xtab := input_xtab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_688a31987eff7ef5"></a>
## `lmx_stroud_lens_half_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_lens_half_2d ( double func ( double x , double y ) , double center [ 2 ] , double r , double theta1 , double theta2 , int order )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_2d(func := input_func; center := input_center; r := input_r; theta1 := input_theta1; theta2 := input_theta2; order := input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_135a24308bbb4716"></a>
## `lmx_stroud_lens_half_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_lens_half_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(r := input_r; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_354fd849422721c6"></a>
## `lmx_stroud_lens_half_h_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_lens_half_h_area_2d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_176d780814271bbe"></a>
## `lmx_stroud_lens_half_w_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `w` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_lens_half_w_area_2d ( double r , double w )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(r := input_r; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a3a7e6df36aa051"></a>
## `lmx_stroud_monomial_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `point_num` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `expon` | `int [ ]` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_monomial_value ( int dim_num , int point_num , double x [ ] , int expon [ ] )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_monomial_value(dim_num := input_dim_num; point_num := input_point_num; x := input_x; expon := input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fac9c4d461dade6"></a>
## `lmx_stroud_octahedron_unit_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_octahedron_unit_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c758c9e35d8c67a"></a>
## `lmx_stroud_octahedron_unit_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_octahedron_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dffc84cf54a6eda"></a>
## `lmx_stroud_parallelipiped_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `y` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `z` | `double [ 4 ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_parallelipiped_volume_3d ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1fc1a8b15d4f862"></a>
## `lmx_stroud_parallelipiped_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `v` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_parallelipiped_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(n := input_n; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_231bbb7d10dc87a6"></a>
## `lmx_stroud_polygon_1_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_1_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41634e90b2cc5f99"></a>
## `lmx_stroud_polygon_x_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_x_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a86e0cfa2f39a577"></a>
## `lmx_stroud_polygon_xx_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_xx_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b8c9cb3a4110e5c"></a>
## `lmx_stroud_polygon_xy_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_xy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28164b187a8b5a70"></a>
## `lmx_stroud_polygon_y_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_y_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_560f1d80c8ae6ecc"></a>
## `lmx_stroud_polygon_yy_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_polygon_yy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(n := input_n; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2862f92b6a919883"></a>
## `lmx_stroud_pyramid_unit_monomial_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `int` | Параметр исходного C-объявления. |
| `beta` | `int` | Параметр исходного C-объявления. |
| `gamma` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_monomial_3d ( int alpha , int beta , int gamma )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(alpha := input_alpha; beta := input_beta; gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b754b34389ee17f3"></a>
## `lmx_stroud_pyramid_unit_o01_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o01_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64711bbda706d308"></a>
## `lmx_stroud_pyramid_unit_o05_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o05_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daec2873563bffa7"></a>
## `lmx_stroud_pyramid_unit_o06_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o06_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23726ee6f65dcb20"></a>
## `lmx_stroud_pyramid_unit_o08_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o08_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_311c62b98ae4404f"></a>
## `lmx_stroud_pyramid_unit_o08b_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o08b_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df9f4d7e26f96214"></a>
## `lmx_stroud_pyramid_unit_o09_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o09_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74de34f117fb6478"></a>
## `lmx_stroud_pyramid_unit_o13_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o13_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L190)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_66bd758422c2ceaf"></a>
## `lmx_stroud_pyramid_unit_o18_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o18_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a9fb039e4efcc89"></a>
## `lmx_stroud_pyramid_unit_o27_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o27_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L192)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_846ce70db78c96ee"></a>
## `lmx_stroud_pyramid_unit_o48_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_unit_o48_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L193)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_825a9f718ccc554b"></a>
## `lmx_stroud_pyramid_unit_volume_3d`

### Аргументы

Без аргументов.

```c
double lmx_stroud_pyramid_unit_volume_3d ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ddb6f4bcca9dbfc"></a>
## `lmx_stroud_pyramid_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_pyramid_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91fbaec1439513f6"></a>
## `lmx_stroud_qmdpt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `nsub` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_qmdpt ( double func ( int n , double x [ ] ) , int n , int nsub )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmdpt(func := input_func; n := input_n; nsub := input_nsub)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L197)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d077bca53284fc9"></a>
## `lmx_stroud_qmult_1d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x )` | Параметр исходного C-объявления. |
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_qmult_1d ( double func ( double x ) , double a , double b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_1d(func := input_func; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb2606fb3163c367"></a>
## `lmx_stroud_qmult_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `fup` | `double ( double x )` | Параметр исходного C-объявления. |
| `flo` | `double ( double x )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_qmult_2d ( double func ( double x , double y ) , double a , double b , double fup ( double x ) , double flo ( double x ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_2d(func := input_func; a := input_a; b := input_b; fup := input_fup; flo := input_flo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b156f6c65a98dbd2"></a>
## `lmx_stroud_qmult_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `fup1` | `double ( double x )` | Параметр исходного C-объявления. |
| `flo1` | `double ( double x )` | Параметр исходного C-объявления. |
| `fup2` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `flo2` | `double ( double x , double y )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_qmult_3d ( double func ( double x , double y , double z ) , double a , double b , double fup1 ( double x ) , double flo1 ( double x ) , double fup2 ( double x , double y ) , double flo2 ( double x , double y ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_3d(func := input_func; a := input_a; b := input_b; fup1 := input_fup1; flo1 := input_flo1; fup2 := input_fup2; flo2 := input_flo2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06d730f60840ade4"></a>
## `lmx_stroud_r8_asin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_asin ( double s )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_asin(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dafb17e3da67d36c"></a>
## `lmx_stroud_r8_choose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_choose ( int n , int k )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_choose(n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_878fdb997abdcda7"></a>
## `lmx_stroud_r8_factorial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_factorial ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_factorial(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df817a91b497b93a"></a>
## `lmx_stroud_r8_hyper_2f1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_hyper_2f1 ( double a , double b , double c , double x )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(a := input_a; b := input_b; c := input_c; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8f58ed01db375c3"></a>
## `lmx_stroud_r8_mop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_mop ( int i )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_mop(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_594e080715f4c13e"></a>
## `lmx_stroud_r8_psi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xx` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_psi ( double xx )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_psi(xx := input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe1904e4d45e6e4a"></a>
## `lmx_stroud_r8_swap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_r8_swap ( double * x , double * y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b372d6b809fb2caf"></a>
## `lmx_stroud_r8_swap3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |
| `z` | `double *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_r8_swap3 ( double * x , double * y , double * z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap3(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_113be0e0bd81cd96"></a>
## `lmx_stroud_r8_uniform_01`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78311f7283ee1eaa"></a>
## `lmx_stroud_r8ge_det`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a_lu` | `double [ ]` | Параметр исходного C-объявления. |
| `pivot` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8ge_det ( int n , double a_lu [ ] , int pivot [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_det(n := input_n; a_lu := input_a_lu; pivot := input_pivot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3654498da42fab71"></a>
## `lmx_stroud_r8ge_fa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `pivot` | `int [ ]` | Параметр исходного C-объявления. |

```c
int lmx_stroud_r8ge_fa ( int n , double a [ ] , int pivot [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_fa(n := input_n; a := input_a; pivot := input_pivot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L214)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_291939d55f6b2d0d"></a>
## `lmx_stroud_r8vec_dot_product`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a1` | `double [ ]` | Параметр исходного C-объявления. |
| `a2` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(n := input_n; a1 := input_a1; a2 := input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a83af54682d689ff"></a>
## `lmx_stroud_r8vec_even_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `xlo` | `double` | Параметр исходного C-объявления. |
| `xhi` | `double` | Параметр исходного C-объявления. |
| `ival` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_r8vec_even_select ( int n , double xlo , double xhi , int ival )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(n := input_n; xlo := input_xlo; xhi := input_xhi; ival := input_ival)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7385b5e6bc48357d"></a>
## `lmx_stroud_r8vec_mirror_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |

```c
int lmx_stroud_r8vec_mirror_next ( int n , double a [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03e5a330d4dbcb28"></a>
## `lmx_stroud_r8vec_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_print(n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3874572f45b73b"></a>
## `lmx_stroud_r8vec_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_r8vec_zero ( int n , double a [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_zero(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc8e623267a53e7a"></a>
## `lmx_stroud_rectangle_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_rectangle_3d ( double func ( double x , double y , double z ) , double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_3d(func := input_func; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7886309de41437ad"></a>
## `lmx_stroud_rectangle_sub_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `xval` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `yval` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `nsub` | `int [ 2 ]` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_rectangle_sub_2d ( double func ( double x , double y ) , double xval [ 2 ] , double yval [ 2 ] , int nsub [ 2 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(func := input_func; xval := input_xval; yval := input_yval; nsub := input_nsub; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b1e9ebcdcbfdfc7"></a>
## `lmx_stroud_rule_adjust`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `d` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_rule_adjust ( double a , double b , double c , double d , int order , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_rule_adjust(a := input_a; b := input_b; c := input_c; d := input_d; order := input_order; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2db24fdd5bc2ff0a"></a>
## `lmx_stroud_s_len_trim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `char *` | Параметр исходного C-объявления. |

```c
int lmx_stroud_s_len_trim ( char * s )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_s_len_trim(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_638bc8fd28783e1b"></a>
## `lmx_stroud_simplex_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `v` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_nd ( double func ( int n , double x [ ] ) , int n , double v [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_nd(func := input_func; n := input_n; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L228)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bcf273291216dd1"></a>
## `lmx_stroud_simplex_unit_01_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_unit_01_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c167de3555ea3ab"></a>
## `lmx_stroud_simplex_unit_03_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50f44660c03a5bbe"></a>
## `lmx_stroud_simplex_unit_05_2_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_unit_05_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L232)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_087efc5f0be7edfa"></a>
## `lmx_stroud_simplex_unit_05_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cade9a6934b73dd"></a>
## `lmx_stroud_simplex_unit_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d86937e6bd9efc46"></a>
## `lmx_stroud_simplex_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `v` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_simplex_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(n := input_n; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f741d67df8d64840"></a>
## `lmx_stroud_sin_power_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sin_power_int ( double a , double b , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sin_power_int(a := input_a; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6d68dd0260c559b"></a>
## `lmx_stroud_sphere_05_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `center` | `double [ ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_05_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(func := input_func; n := input_n; center := input_center; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6258ae52432076ba"></a>
## `lmx_stroud_sphere_07_1_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `center` | `double [ ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_07_1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(func := input_func; n := input_n; center := input_center; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20f9091bcc02157d"></a>
## `lmx_stroud_sphere_area_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_area_3d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56ce6b37a0fcb9ac"></a>
## `lmx_stroud_sphere_area_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_area_nd ( int n , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(n := input_n; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfd9ab89bdd8c37e"></a>
## `lmx_stroud_sphere_cap_area_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_area_2d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdba077df56ae8f6"></a>
## `lmx_stroud_sphere_cap_area_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_area_3d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bcae6515d3cd37d"></a>
## `lmx_stroud_sphere_cap_area_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_area_nd ( int dim_num , double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(dim_num := input_dim_num; r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d64fe6462b34a6a8"></a>
## `lmx_stroud_sphere_cap_volume_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_volume_2d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0310a682ecdf295"></a>
## `lmx_stroud_sphere_cap_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46e051d0c7410440"></a>
## `lmx_stroud_sphere_cap_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_cap_volume_nd ( int dim_num , double r , double h )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(dim_num := input_dim_num; r := input_r; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe859a2408942225"></a>
## `lmx_stroud_sphere_k`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_k ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_k(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92a76218d04791e6"></a>
## `lmx_stroud_sphere_monomial_int_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `e` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_monomial_int_nd ( int n , double r , int e [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(n := input_n; r := input_r; e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcda054ab246c9c9"></a>
## `lmx_stroud_sphere_shell_03_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `center` | `double [ ]` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_shell_03_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(func := input_func; n := input_n; center := input_center; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ca30e418d302981"></a>
## `lmx_stroud_sphere_shell_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_shell_volume_nd ( int n , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(n := input_n; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c50d53e96bf97df7"></a>
## `lmx_stroud_sphere_unit_03_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L253)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7c6da63ea9848c9"></a>
## `lmx_stroud_sphere_unit_04_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_04_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1423c40ad1d67950"></a>
## `lmx_stroud_sphere_unit_05_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6ca06bb237fd880"></a>
## `lmx_stroud_sphere_unit_07_1_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_07_1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_575bbaa38ca64ab5"></a>
## `lmx_stroud_sphere_unit_07_2_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_07_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dac4e9fdca2523f"></a>
## `lmx_stroud_sphere_unit_07_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c8ec1c4811ba231"></a>
## `lmx_stroud_sphere_unit_11_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_11_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f99ba9f88c2a9e6"></a>
## `lmx_stroud_sphere_unit_11_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( int n , double x [ ] )` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_11_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(func := input_func; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L260)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26d176bf0a272d2d"></a>
## `lmx_stroud_sphere_unit_14_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cece0dc1fde58636"></a>
## `lmx_stroud_sphere_unit_15_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d931db6581491aa1"></a>
## `lmx_stroud_sphere_unit_area_3d`

### Аргументы

Без аргументов.

```c
double lmx_stroud_sphere_unit_area_3d ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54f14aebc41f176f"></a>
## `lmx_stroud_sphere_unit_area_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_area_nd ( int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bb4df016378959e"></a>
## `lmx_stroud_sphere_unit_area_values`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n_data` | `int *` | Параметр исходного C-объявления. |
| `n` | `int *` | Параметр исходного C-объявления. |
| `area` | `double *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_sphere_unit_area_values ( int * n_data , int * n , double * area )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(n_data := input_n_data; n := input_n; area := input_area)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5068d79d710a9bac"></a>
## `lmx_stroud_sphere_unit_monomial_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `p` | `int [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_monomial_nd ( int n , int p [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(n := input_n; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_686734ce6906027f"></a>
## `lmx_stroud_sphere_unit_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_unit_volume_nd ( int dim_num )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(dim_num := input_dim_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63d6ed83ea9d4736"></a>
## `lmx_stroud_sphere_unit_volume_values`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n_data` | `int *` | Параметр исходного C-объявления. |
| `n` | `int *` | Параметр исходного C-объявления. |
| `volume` | `double *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_sphere_unit_volume_values ( int * n_data , int * n , double * volume )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(n_data := input_n_data; n := input_n; volume := input_volume)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26031916c88d5fff"></a>
## `lmx_stroud_sphere_volume_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_volume_2d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_519591a25f865f06"></a>
## `lmx_stroud_sphere_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_volume_3d ( double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L270)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d9280d2623df6ef"></a>
## `lmx_stroud_sphere_volume_nd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_sphere_volume_nd ( int dim_num , double r )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(dim_num := input_dim_num; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_513cecbaf69d35f0"></a>
## `lmx_stroud_square_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `center` | `double [ 2 ]` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_square_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_sum(func := input_func; center := input_center; r := input_r; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L272)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c36fd3100a8ccda2"></a>
## `lmx_stroud_square_unit_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_square_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L274)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4cdb1c8af4b16393"></a>
## `lmx_stroud_square_unit_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_square_unit_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L276)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd3bffe810130ae9"></a>
## `lmx_stroud_square_unit_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_square_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db077263fe2bcc74"></a>
## `lmx_stroud_subset_gray_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `more` | `int *` | Параметр исходного C-объявления. |
| `ncard` | `int *` | Параметр исходного C-объявления. |
| `iadd` | `int *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_subset_gray_next ( int n , int a [ ] , int * more , int * ncard , int * iadd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_subset_gray_next(n := input_n; a := input_a; more := input_more; ncard := input_ncard; iadd := input_iadd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34093cdb29fe3e68"></a>
## `lmx_stroud_tetra_07`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `y` | `double [ ]` | Параметр исходного C-объявления. |
| `z` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_tetra_07 ( double func ( double x , double y , double z ) , double x [ ] , double y [ ] , double z [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_07(func := input_func; x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7f8213cbca89d4b"></a>
## `lmx_stroud_tetra_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `x` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `y` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `z` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `ztab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_tetra_sum ( double func ( double x , double y , double z ) , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_sum(func := input_func; x := input_x; y := input_y; z := input_z; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fff4421576ecd1d0"></a>
## `lmx_stroud_tetra_tproduct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `y` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `z` | `double [ 4 ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_tetra_tproduct ( double func ( double x , double y , double z ) , int order , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(func := input_func; order := input_order; x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_228cc93902b1a2d5"></a>
## `lmx_stroud_tetra_unit_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `ztab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_tetra_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17bdfe1fcdbaefee"></a>
## `lmx_stroud_tetra_unit_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_tetra_unit_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6594da25572b01a"></a>
## `lmx_stroud_tetra_unit_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `ztab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_tetra_unit_sum ( double func ( double x , double y , double z ) , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; ztab := input_ztab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9fcfb641ec13ff33"></a>
## `lmx_stroud_tetra_unit_volume`

### Аргументы

Без аргументов.

```c
double lmx_stroud_tetra_unit_volume ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a6bdeb3a26cdad1"></a>
## `lmx_stroud_tetra_volume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `y` | `double [ 4 ]` | Параметр исходного C-объявления. |
| `z` | `double [ 4 ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_tetra_volume ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_volume(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c913fc611506bfef"></a>
## `lmx_stroud_torus_1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_1 ( double func ( double x , double y , double z ) , double r1 , double r2 , int n )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_1(func := input_func; r1 := input_r1; r2 := input_r2; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0574f5136588a64a"></a>
## `lmx_stroud_torus_14s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_14s ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_14s(func := input_func; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L296)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fca3c2110183fe58"></a>
## `lmx_stroud_torus_5s2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_5s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_5s2(func := input_func; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L298)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe5bd0d78b5a7ca5"></a>
## `lmx_stroud_torus_6s2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_6s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_6s2(func := input_func; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edbef63f63cdb301"></a>
## `lmx_stroud_torus_area_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_area_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_area_3d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5a1f00e7c2d3b84"></a>
## `lmx_stroud_torus_square_14c`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_square_14c ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_14c(func := input_func; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_898ca0376dff73c3"></a>
## `lmx_stroud_torus_square_5c2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y , double z )` | Параметр исходного C-объявления. |
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_square_5c2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(func := input_func; r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_053e897b2ea2ce93"></a>
## `lmx_stroud_torus_square_area_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_square_area_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51aeec639df46f93"></a>
## `lmx_stroud_torus_square_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_square_volume_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L308)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7285e9a2c0927a6b"></a>
## `lmx_stroud_torus_volume_3d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1` | `double` | Параметр исходного C-объявления. |
| `r2` | `double` | Параметр исходного C-объявления. |

```c
double lmx_stroud_torus_volume_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(r1 := input_r1; r2 := input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6d422f34e77a568"></a>
## `lmx_stroud_triangle_rule_adjust`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xval` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `yval` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |
| `xtab2` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab2` | `double [ ]` | Параметр исходного C-объявления. |
| `weight2` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_triangle_rule_adjust ( double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] , double xtab2 [ ] , double ytab2 [ ] , double weight2 [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(xval := input_xval; yval := input_yval; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight; xtab2 := input_xtab2; ytab2 := input_ytab2; weight2 := input_weight2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34b7a4f599c158a3"></a>
## `lmx_stroud_triangle_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `xval` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `yval` | `double [ ]` | Параметр исходного C-объявления. |
| `nsub` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_triangle_sub ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ ] , int nsub , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sub(func := input_func; xval := input_xval; yval := input_yval; nsub := input_nsub; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec049ef3a0729dca"></a>
## `lmx_stroud_triangle_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `xval` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `yval` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_triangle_sum ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum(func := input_func; xval := input_xval; yval := input_yval; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b1f78284e0ef887"></a>
## `lmx_stroud_triangle_sum_adjusted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_triangle_sum_adjusted ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfdfcb41539082bd"></a>
## `lmx_stroud_triangle_unit_product_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_triangle_unit_product_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L321)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_815d8b0d1fb82cd7"></a>
## `lmx_stroud_triangle_unit_product_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_triangle_unit_product_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1220b55eedb438ac"></a>
## `lmx_stroud_triangle_unit_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_stroud_triangle_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(rule := input_rule; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L324)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa91749e92415a8e"></a>
## `lmx_stroud_triangle_unit_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `int` | Параметр исходного C-объявления. |

```c
int lmx_stroud_triangle_unit_size ( int rule )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(rule := input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L326)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76ff4808627daff9"></a>
## `lmx_stroud_triangle_unit_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `double ( double x , double y )` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `xtab` | `double [ ]` | Параметр исходного C-объявления. |
| `ytab` | `double [ ]` | Параметр исходного C-объявления. |
| `weight` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_triangle_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(func := input_func; order := input_order; xtab := input_xtab; ytab := input_ytab; weight := input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df9cad8b7a94296e"></a>
## `lmx_stroud_triangle_unit_volume`

### Аргументы

Без аргументов.

```c
double lmx_stroud_triangle_unit_volume ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_stroud.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba67fe1070d93816"></a>
## `lmx_stroud_triangle_volume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `y` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double lmx_stroud_triangle_volume ( double x [ 3 ] , double y [ 3 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_volume(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53c913ac511ebbec"></a>
## `lmx_stroud_tvec_even`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even ( int nt )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even(nt := input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L331)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b961159c5b0d5022"></a>
## `lmx_stroud_tvec_even2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even2 ( int nt )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even2(nt := input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c04d0a8f01ab0803"></a>
## `lmx_stroud_tvec_even3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even3 ( int nt )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even3(nt := input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_692f4b29891587f9"></a>
## `lmx_stroud_tvec_even_bracket`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even_bracket ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0422b1d89e5a14c9"></a>
## `lmx_stroud_tvec_even_bracket2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even_bracket2 ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa87ef4031b567f2"></a>
## `lmx_stroud_tvec_even_bracket3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nt` | `int` | Параметр исходного C-объявления. |
| `theta1` | `double` | Параметр исходного C-объявления. |
| `theta2` | `double` | Параметр исходного C-объявления. |

```c
double * lmx_stroud_tvec_even_bracket3 ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(nt := input_nt; theta1 := input_theta1; theta2 := input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c132bc5496d5f0bb"></a>
## `lmx_stroud_vec_lex_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `more` | `int *` | Параметр исходного C-объявления. |

```c
void lmx_stroud_vec_lex_next ( int dim_num , int base , int a [ ] , int * more )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\stroud_rule\lmx_stroud_vec_lex_next(dim_num := input_dim_num; base := input_base; a := input_a; more := input_more)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_stroud.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
