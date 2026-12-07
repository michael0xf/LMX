# science_extra:erfa — справка по методам

Закреплённая версия исходников: `2.0.1`. Лицензия: BSD-3-Clause (уведомление для кода, производного от ERFA/SOFA, сохранено).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_bde448c0023b3706"></a>
## `eraA2af`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndp` | `int` | Параметр исходного C-объявления. |
| `angle` | `double` | Параметр исходного C-объявления. |
| `sign` | `char *` | Параметр исходного C-объявления. |
| `idmsf` | `int [ 4 ]` | Параметр исходного C-объявления. |

```c
void eraA2af ( int ndp , double angle , char * sign , int idmsf [ 4 ] )
```

VectorMatrix/AngleOps

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraA2af(ndp := input_ndp; angle := input_angle; sign := input_sign; idmsf := input_idmsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L442) · [erfa.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443)


<a id="method-capi_3ea308b92df3baa5"></a>
## `eraA2tf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndp` | `int` | Параметр исходного C-объявления. |
| `angle` | `double` | Параметр исходного C-объявления. |
| `sign` | `char *` | Параметр исходного C-объявления. |
| `ihmsf` | `int [ 4 ]` | Параметр исходного C-объявления. |

```c
void eraA2tf ( int ndp , double angle , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraA2tf(ndp := input_ndp; angle := input_angle; sign := input_sign; ihmsf := input_ihmsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff365e3a0423b5da"></a>
## `eraAb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pnat` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `v` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |
| `bm1` | `double` | Параметр исходного C-объявления. |
| `ppr` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraAb ( double pnat [ 3 ] , double v [ 3 ] , double s , double bm1 , double ppr [ 3 ] )
```

Астрономия/Астрометрия

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAb(pnat := input_pnat; v := input_v; s := input_s; bm1 := input_bm1; ppr := input_ppr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L60) · [erfa.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61)


<a id="method-capi_f1f961242d064650"></a>
## `eraAe2hd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `az` | `double` | Параметр исходного C-объявления. |
| `el` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `ha` | `double *` | Параметр исходного C-объявления. |
| `dec` | `double *` | Параметр исходного C-объявления. |

```c
void eraAe2hd ( double az , double el , double phi , double * ha , double * dec )
```

Astronomy/HorizonEquatorial

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAe2hd(az := input_az; el := input_el; phi := input_phi; ha := input_ha; dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L423) · [erfa.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424)


<a id="method-capi_4129ce2fef72493d"></a>
## `eraAf2a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `char` | Параметр исходного C-объявления. |
| `ideg` | `int` | Параметр исходного C-объявления. |
| `iamin` | `int` | Параметр исходного C-объявления. |
| `asec` | `double` | Параметр исходного C-объявления. |
| `rad` | `double *` | Параметр исходного C-объявления. |

```c
int eraAf2a ( char s , int ideg , int iamin , double asec , double * rad )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraAf2a(s := input_s; ideg := input_ideg; iamin := input_iamin; asec := input_asec; rad := input_rad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d75e5c4f7bf302fb"></a>
## `eraAnp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |

```c
double eraAnp ( double a )
```

**Native result:** `double`.

**Пример LMX:**

```lm2
astro\erfa\eraAnp(-0.1)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 6.183185307179587. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
astro\erfa\eraAnp(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8c98d4361137977"></a>
## `eraAnpm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |

```c
double eraAnpm ( double a )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraAnpm(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9641288de014e81e"></a>
## `eraApcg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ebpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ehp` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApcg ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApcg(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c18a7e65781cbb04"></a>
## `eraApcg13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApcg13 ( double date1 , double date2 , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApcg13(date1 := input_date1; date2 := input_date2; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1ce12b61a28f528"></a>
## `eraApci`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ebpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ehp` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApci ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApci(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f752eef5efb3ff57"></a>
## `eraApci13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `eo` | `double *` | Параметр исходного C-объявления. |

```c
void eraApci13 ( double date1 , double date2 , eraASTROM * astrom , double * eo )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApci13(date1 := input_date1; date2 := input_date2; astrom := input_astrom; eo := input_eo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cabe8723cb5562f"></a>
## `eraApco`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ebpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ehp` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |
| `theta` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `sp` | `double` | Параметр исходного C-объявления. |
| `refa` | `double` | Параметр исходного C-объявления. |
| `refb` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApco ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , double theta , double elong , double phi , double hm , double xp , double yp , double sp , double refa , double refb , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApco(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; sp := input_sp; refa := input_refa; refb := input_refb; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6392f7b04d673f98"></a>
## `eraApco13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `eo` | `double *` | Параметр исходного C-объявления. |

```c
int eraApco13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom , double * eo )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraApco13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom; eo := input_eo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11f913ec19c559ef"></a>
## `eraApcs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ebpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ehp` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApcs ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApcs(date1 := input_date1; date2 := input_date2; pv := input_pv; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b997d9b7d2b39929"></a>
## `eraApcs13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApcs13 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApcs13(date1 := input_date1; date2 := input_date2; pv := input_pv; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b994973c0d659b75"></a>
## `eraAper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `theta` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraAper ( double theta , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAper(theta := input_theta; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da0fc0d436c2e8a7"></a>
## `eraAper13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ut11` | `double` | Параметр исходного C-объявления. |
| `ut12` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraAper13 ( double ut11 , double ut12 , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAper13(ut11 := input_ut11; ut12 := input_ut12; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b652591afe78167"></a>
## `eraApio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sp` | `double` | Параметр исходного C-объявления. |
| `theta` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `refa` | `double` | Параметр исходного C-объявления. |
| `refb` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
void eraApio ( double sp , double theta , double elong , double phi , double hm , double xp , double yp , double refa , double refb , eraASTROM * astrom )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraApio(sp := input_sp; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; refa := input_refa; refb := input_refb; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d16dc7a278e65c0"></a>
## `eraApio13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |

```c
int eraApio13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraApio13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35e679a3d0933544"></a>
## `eraAtcc13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ra` | `double *` | Параметр исходного C-объявления. |
| `da` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtcc13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ra , double * da )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtcc13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ra := input_ra; da := input_da)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f36dfcc0cef4539"></a>
## `eraAtccq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `ra` | `double *` | Параметр исходного C-объявления. |
| `da` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtccq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ra , double * da )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtccq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ra := input_ra; da := input_da)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b9506036c1f2dc4"></a>
## `eraAtci13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |
| `eo` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtci13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ri , double * di , double * eo )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtci13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ri := input_ri; di := input_di; eo := input_eo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6de117ee0c709430"></a>
## `eraAtciq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtciq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtciq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ri := input_ri; di := input_di)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e79a904e5f5a16e2"></a>
## `eraAtciqn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `b` | `eraLDBODY [ ]` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtciqn ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * ri , double * di )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtciqn(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; n := input_n; b := input_b; ri := input_ri; di := input_di)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2f7313009c21a01"></a>
## `eraAtciqz`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtciqz ( double rc , double dc , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtciqz(rc := input_rc; dc := input_dc; astrom := input_astrom; ri := input_ri; di := input_di)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff2ea1a979a80e1f"></a>
## `eraAtco13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `aob` | `double *` | Параметр исходного C-объявления. |
| `zob` | `double *` | Параметр исходного C-объявления. |
| `hob` | `double *` | Параметр исходного C-объявления. |
| `dob` | `double *` | Параметр исходного C-объявления. |
| `rob` | `double *` | Параметр исходного C-объявления. |
| `eo` | `double *` | Параметр исходного C-объявления. |

```c
int eraAtco13 ( double rc , double dc , double pr , double pd , double px , double rv , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob , double * eo )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraAtco13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob; eo := input_eo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3697f0fcb511338c"></a>
## `eraAtic13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ri` | `double` | Параметр исходного C-объявления. |
| `di` | `double` | Параметр исходного C-объявления. |
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rc` | `double *` | Параметр исходного C-объявления. |
| `dc` | `double *` | Параметр исходного C-объявления. |
| `eo` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtic13 ( double ri , double di , double date1 , double date2 , double * rc , double * dc , double * eo )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtic13(ri := input_ri; di := input_di; date1 := input_date1; date2 := input_date2; rc := input_rc; dc := input_dc; eo := input_eo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e1fa7c37acdbbbe"></a>
## `eraAticq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ri` | `double` | Параметр исходного C-объявления. |
| `di` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `rc` | `double *` | Параметр исходного C-объявления. |
| `dc` | `double *` | Параметр исходного C-объявления. |

```c
void eraAticq ( double ri , double di , eraASTROM * astrom , double * rc , double * dc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAticq(ri := input_ri; di := input_di; astrom := input_astrom; rc := input_rc; dc := input_dc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_677019739754799e"></a>
## `eraAticqn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ri` | `double` | Параметр исходного C-объявления. |
| `di` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `b` | `eraLDBODY [ ]` | Параметр исходного C-объявления. |
| `rc` | `double *` | Параметр исходного C-объявления. |
| `dc` | `double *` | Параметр исходного C-объявления. |

```c
void eraAticqn ( double ri , double di , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * rc , double * dc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAticqn(ri := input_ri; di := input_di; astrom := input_astrom; n := input_n; b := input_b; rc := input_rc; dc := input_dc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eca2081316433be3"></a>
## `eraAtio13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ri` | `double` | Параметр исходного C-объявления. |
| `di` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `aob` | `double *` | Параметр исходного C-объявления. |
| `zob` | `double *` | Параметр исходного C-объявления. |
| `hob` | `double *` | Параметр исходного C-объявления. |
| `dob` | `double *` | Параметр исходного C-объявления. |
| `rob` | `double *` | Параметр исходного C-объявления. |

```c
int eraAtio13 ( double ri , double di , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraAtio13(ri := input_ri; di := input_di; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3f2da91d5d49571"></a>
## `eraAtioq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ri` | `double` | Параметр исходного C-объявления. |
| `di` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `aob` | `double *` | Параметр исходного C-объявления. |
| `zob` | `double *` | Параметр исходного C-объявления. |
| `hob` | `double *` | Параметр исходного C-объявления. |
| `dob` | `double *` | Параметр исходного C-объявления. |
| `rob` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtioq ( double ri , double di , eraASTROM * astrom , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtioq(ri := input_ri; di := input_di; astrom := input_astrom; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38f8cab91a6cb835"></a>
## `eraAtoc13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `const char *` | Параметр исходного C-объявления. |
| `ob1` | `double` | Параметр исходного C-объявления. |
| `ob2` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `rc` | `double *` | Параметр исходного C-объявления. |
| `dc` | `double *` | Параметр исходного C-объявления. |

```c
int eraAtoc13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * rc , double * dc )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraAtoc13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; rc := input_rc; dc := input_dc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bc39aa12870d107"></a>
## `eraAtoi13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `const char *` | Параметр исходного C-объявления. |
| `ob1` | `double` | Параметр исходного C-объявления. |
| `ob2` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `hm` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |

```c
int eraAtoi13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * ri , double * di )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraAtoi13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; ri := input_ri; di := input_di)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d852a2cf08b186c0"></a>
## `eraAtoiq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `const char *` | Параметр исходного C-объявления. |
| `ob1` | `double` | Параметр исходного C-объявления. |
| `ob2` | `double` | Параметр исходного C-объявления. |
| `astrom` | `eraASTROM *` | Параметр исходного C-объявления. |
| `ri` | `double *` | Параметр исходного C-объявления. |
| `di` | `double *` | Параметр исходного C-объявления. |

```c
void eraAtoiq ( const char * type , double ob1 , double ob2 , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraAtoiq(type := input_type; ob1 := input_ob1; ob2 := input_ob2; astrom := input_astrom; ri := input_ri; di := input_di)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1382de5cd58da2b9"></a>
## `eraBi00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dpsibi` | `double *` | Параметр исходного C-объявления. |
| `depsbi` | `double *` | Параметр исходного C-объявления. |
| `dra` | `double *` | Параметр исходного C-объявления. |

```c
void eraBi00 ( double * dpsibi , double * depsbi , double * dra )
```

Астрономия/PrecNutPolar

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraBi00(dpsibi := input_dpsibi; depsbi := input_depsbi; dra := input_dra)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L194) · [erfa.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195)


<a id="method-capi_0f1392ca24809929"></a>
## `eraBp00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraBp00 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraBp00(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cae8a0298ff8d917"></a>
## `eraBp06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraBp06 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraBp06(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6cd1feb1ba521aa"></a>
## `eraBpn2xy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |

```c
void eraBpn2xy ( double rbpn [ 3 ] [ 3 ] , double * x , double * y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraBpn2xy(rbpn := input_rbpn; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d6bcb59a4b60397"></a>
## `eraC2i00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2i00a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2i00a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b926a4079219f0dd"></a>
## `eraC2i00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2i00b ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2i00b(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a604c98d74210608"></a>
## `eraC2i06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2i06a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2i06a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eefcf8047ca96e1b"></a>
## `eraC2ibpn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2ibpn ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2ibpn(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd77b5e2a75decb6"></a>
## `eraC2ixy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2ixy ( double date1 , double date2 , double x , double y , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2ixy(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3985e7f0805b1e70"></a>
## `eraC2ixys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2ixys ( double x , double y , double s , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2ixys(x := input_x; y := input_y; s := input_s; rc2i := input_rc2i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e197142b743eb051"></a>
## `eraC2s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `theta` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |

```c
void eraC2s ( double p [ 3 ] , double * theta , double * phi )
```

VectorMatrix/SphericalCartesian

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2s(p := input_p; theta := input_theta; phi := input_phi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L490) · [erfa.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491)


<a id="method-capi_d026b92b33e5e607"></a>
## `eraC2t00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2t00a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2t00a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80cce4532c2f5aa0"></a>
## `eraC2t00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2t00b ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2t00b(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_322d0f7f73d34ac8"></a>
## `eraC2t06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2t06a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2t06a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20856b3514f7a915"></a>
## `eraC2tcio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc2i` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `era` | `double` | Параметр исходного C-объявления. |
| `rpom` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2tcio ( double rc2i [ 3 ] [ 3 ] , double era , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2tcio(rc2i := input_rc2i; era := input_era; rpom := input_rpom; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffbb72c297b40898"></a>
## `eraC2teqx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `gst` | `double` | Параметр исходного C-объявления. |
| `rpom` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2teqx ( double rbpn [ 3 ] [ 3 ] , double gst , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2teqx(rbpn := input_rbpn; gst := input_gst; rpom := input_rpom; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8e722688b787874"></a>
## `eraC2tpe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double` | Параметр исходного C-объявления. |
| `deps` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2tpe ( double tta , double ttb , double uta , double utb , double dpsi , double deps , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2tpe(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; dpsi := input_dpsi; deps := input_deps; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aaa8b17238543440"></a>
## `eraC2txy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `rc2t` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraC2txy ( double tta , double ttb , double uta , double utb , double x , double y , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraC2txy(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; x := input_x; y := input_y; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d862494f7b336d95"></a>
## `eraCal2jd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iy` | `int` | Параметр исходного C-объявления. |
| `im` | `int` | Параметр исходного C-объявления. |
| `id` | `int` | Параметр исходного C-объявления. |
| `djm0` | `double *` | Параметр исходного C-объявления. |
| `djm` | `double *` | Параметр исходного C-объявления. |

```c
int eraCal2jd ( int iy , int im , int id , double * djm0 , double * djm )
```

Астрономия/Календари

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraCal2jd(iy := input_iy; im := input_im; id := input_id; djm0 := input_djm0; djm := input_djm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L50) · [erfa.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51)


<a id="method-capi_f257df4a71838d8e"></a>
## `eraCp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `c` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraCp ( double p [ 3 ] , double c [ 3 ] )
```

VectorMatrix/CopyExtendExtract

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraCp(p := input_p; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L457) · [erfa.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458)


<a id="method-capi_1a7bf4f302bc16f0"></a>
## `eraCpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `c` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraCpv ( double pv [ 2 ] [ 3 ] , double c [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraCpv(pv := input_pv; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c4ddeb7a8f5c811"></a>
## `eraCr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `c` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraCr ( double r [ 3 ] [ 3 ] , double c [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraCr(r := input_r; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84563a7958ef2fa5"></a>
## `eraD2dtf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `scale` | `const char *` | Параметр исходного C-объявления. |
| `ndp` | `int` | Параметр исходного C-объявления. |
| `d1` | `double` | Параметр исходного C-объявления. |
| `d2` | `double` | Параметр исходного C-объявления. |
| `iy` | `int *` | Параметр исходного C-объявления. |
| `im` | `int *` | Параметр исходного C-объявления. |
| `id` | `int *` | Параметр исходного C-объявления. |
| `ihmsf` | `int [ 4 ]` | Параметр исходного C-объявления. |

```c
int eraD2dtf ( const char * scale , int ndp , double d1 , double d2 , int * iy , int * im , int * id , int ihmsf [ 4 ] )
```

Астрономия/Временные шкалы

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraD2dtf(scale := input_scale; ndp := input_ndp; d1 := input_d1; d2 := input_d2; iy := input_iy; im := input_im; id := input_id; ihmsf := input_ihmsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L390) · [erfa.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391)


<a id="method-capi_cc8390b8546f6d6f"></a>
## `eraD2tf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndp` | `int` | Параметр исходного C-объявления. |
| `days` | `double` | Параметр исходного C-объявления. |
| `sign` | `char *` | Параметр исходного C-объявления. |
| `ihmsf` | `int [ 4 ]` | Параметр исходного C-объявления. |

```c
void eraD2tf ( int ndp , double days , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraD2tf(ndp := input_ndp; days := input_days; sign := input_sign; ihmsf := input_ihmsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1672d6a71f0d69de"></a>
## `eraDat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iy` | `int` | Параметр исходного C-объявления. |
| `im` | `int` | Параметр исходного C-объявления. |
| `id` | `int` | Параметр исходного C-объявления. |
| `fd` | `double` | Параметр исходного C-объявления. |
| `deltat` | `double *` | Параметр исходного C-объявления. |

```c
int eraDat ( int iy , int im , int id , double fd , double * deltat )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraDat(iy := input_iy; im := input_im; id := input_id; fd := input_fd; deltat := input_deltat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_491474806ca8e7d9"></a>
## `eraDtdb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `ut` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `u` | `double` | Параметр исходного C-объявления. |
| `v` | `double` | Параметр исходного C-объявления. |

```c
double eraDtdb ( double date1 , double date2 , double ut , double elong , double u , double v )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraDtdb(date1 := input_date1; date2 := input_date2; ut := input_ut; elong := input_elong; u := input_u; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14e353024bc3ffa7"></a>
## `eraDtf2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `scale` | `const char *` | Параметр исходного C-объявления. |
| `iy` | `int` | Параметр исходного C-объявления. |
| `im` | `int` | Параметр исходного C-объявления. |
| `id` | `int` | Параметр исходного C-объявления. |
| `ihr` | `int` | Параметр исходного C-объявления. |
| `imn` | `int` | Параметр исходного C-объявления. |
| `sec` | `double` | Параметр исходного C-объявления. |
| `d1` | `double *` | Параметр исходного C-объявления. |
| `d2` | `double *` | Параметр исходного C-объявления. |

```c
int eraDtf2d ( const char * scale , int iy , int im , int id , int ihr , int imn , double sec , double * d1 , double * d2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraDtf2d(scale := input_scale; iy := input_iy; im := input_im; id := input_id; ihr := input_ihr; imn := input_imn; sec := input_sec; d1 := input_d1; d2 := input_d2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5795082fb0d9b156"></a>
## `eraEceq06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dl` | `double` | Параметр исходного C-объявления. |
| `db` | `double` | Параметр исходного C-объявления. |
| `dr` | `double *` | Параметр исходного C-объявления. |
| `dd` | `double *` | Параметр исходного C-объявления. |

```c
void eraEceq06 ( double date1 , double date2 , double dl , double db , double * dr , double * dd )
```

Astronomy/EclipticCoordinates

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraEceq06(date1 := input_date1; date2 := input_date2; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L365) · [erfa.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366)


<a id="method-capi_a140c0a9261f6966"></a>
## `eraEcm06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rm` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraEcm06 ( double date1 , double date2 , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraEcm06(date1 := input_date1; date2 := input_date2; rm := input_rm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22796729158b9a98"></a>
## `eraEe00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `epsa` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double` | Параметр исходного C-объявления. |

```c
double eraEe00 ( double date1 , double date2 , double epsa , double dpsi )
```

Астрономия/RotationAndTime

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEe00(date1 := input_date1; date2 := input_date2; epsa := input_epsa; dpsi := input_dpsi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L303) · [erfa.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304)


<a id="method-capi_7b97cc4d4fbe88d2"></a>
## `eraEe00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEe00a ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEe00a(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15fdbada9272dd7e"></a>
## `eraEe00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEe00b ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEe00b(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_886720143bbb84d1"></a>
## `eraEe06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEe06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEe06a(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_168114aa60da3dfd"></a>
## `eraEect00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEect00 ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEect00(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c754ba51202fdf5"></a>
## `eraEform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double *` | Параметр исходного C-объявления. |
| `f` | `double *` | Параметр исходного C-объявления. |

```c
int eraEform ( int n , double * a , double * f )
```

Astronomy/GeodeticGeocentric

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraEform(n := input_n; a := input_a; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L379) · [erfa.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380)


<a id="method-capi_e5bb57e8fb25c33c"></a>
## `eraEo06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEo06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEo06a(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c424759edced09b1"></a>
## `eraEors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rnpb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |

```c
double eraEors ( double rnpb [ 3 ] [ 3 ] , double s )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEors(rnpb := input_rnpb; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cff463e139ba6d73"></a>
## `eraEpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |

```c
double eraEpb ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEpb(dj1 := input_dj1; dj2 := input_dj2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e81448e2b4dbbc3"></a>
## `eraEpb2jd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epb` | `double` | Параметр исходного C-объявления. |
| `djm0` | `double *` | Параметр исходного C-объявления. |
| `djm` | `double *` | Параметр исходного C-объявления. |

```c
void eraEpb2jd ( double epb , double * djm0 , double * djm )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraEpb2jd(epb := input_epb; djm0 := input_djm0; djm := input_djm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d019c8fcddcccef"></a>
## `eraEpj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |

```c
double eraEpj ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEpj(dj1 := input_dj1; dj2 := input_dj2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6020d808bfe2a7d3"></a>
## `eraEpj2jd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `djm0` | `double *` | Параметр исходного C-объявления. |
| `djm` | `double *` | Параметр исходного C-объявления. |

```c
void eraEpj2jd ( double epj , double * djm0 , double * djm )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraEpj2jd(epj := input_epj; djm0 := input_djm0; djm := input_djm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a181ee2fab5178d3"></a>
## `eraEpv00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `pvh` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `pvb` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraEpv00 ( double date1 , double date2 , double pvh [ 2 ] [ 3 ] , double pvb [ 2 ] [ 3 ] )
```

Астрономия/Эфемериды

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraEpv00(date1 := input_date1; date2 := input_date2; pvh := input_pvh; pvb := input_pvb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L172) · [erfa.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173)


<a id="method-capi_22ac651c50c352a5"></a>
## `eraEqec06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dr` | `double` | Параметр исходного C-объявления. |
| `dd` | `double` | Параметр исходного C-объявления. |
| `dl` | `double *` | Параметр исходного C-объявления. |
| `db` | `double *` | Параметр исходного C-объявления. |

```c
void eraEqec06 ( double date1 , double date2 , double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraEqec06(date1 := input_date1; date2 := input_date2; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9de21b86113e84d5"></a>
## `eraEqeq94`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraEqeq94 ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEqeq94(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dc6ed437c19e835"></a>
## `eraEra00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |

```c
double eraEra00 ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraEra00(dj1 := input_dj1; dj2 := input_dj2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22047e155dbb40be"></a>
## `eraFad03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFad03 ( double t )
```

Astronomy/FundamentalArgs

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFad03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L178) · [erfa.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179)


<a id="method-capi_5bf2fc2cec699fa1"></a>
## `eraFae03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFae03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFae03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f8c48e8a8d6b6e7"></a>
## `eraFaf03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFaf03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFaf03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb8db714fce43f5c"></a>
## `eraFaju03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFaju03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFaju03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3fbc4ea010dd6ef"></a>
## `eraFal03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFal03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFal03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_464f30d393b4fe0d"></a>
## `eraFalp03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFalp03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFalp03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3356a2b1cb73824a"></a>
## `eraFama03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFama03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFama03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d240f645b1163ca6"></a>
## `eraFame03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFame03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFame03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff8d4cffa8328b35"></a>
## `eraFane03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFane03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFane03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b61a57aed52c8178"></a>
## `eraFaom03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFaom03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFaom03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_655d1eda1c937779"></a>
## `eraFapa03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFapa03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFapa03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb7d125a0bace9bc"></a>
## `eraFasa03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFasa03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFasa03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a40e58ed44e8337f"></a>
## `eraFaur03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFaur03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFaur03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a61f8622bd5a590f"></a>
## `eraFave03`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `double` | Параметр исходного C-объявления. |

```c
double eraFave03 ( double t )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraFave03(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80a86ba93eaa0b89"></a>
## `eraFk425`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1950` | `double` | Параметр исходного C-объявления. |
| `d1950` | `double` | Параметр исходного C-объявления. |
| `dr1950` | `double` | Параметр исходного C-объявления. |
| `dd1950` | `double` | Параметр исходного C-объявления. |
| `p1950` | `double` | Параметр исходного C-объявления. |
| `v1950` | `double` | Параметр исходного C-объявления. |
| `r2000` | `double *` | Параметр исходного C-объявления. |
| `d2000` | `double *` | Параметр исходного C-объявления. |
| `dr2000` | `double *` | Параметр исходного C-объявления. |
| `dd2000` | `double *` | Параметр исходного C-объявления. |
| `p2000` | `double *` | Параметр исходного C-объявления. |
| `v2000` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk425 ( double r1950 , double d1950 , double dr1950 , double dd1950 , double p1950 , double v1950 , double * r2000 , double * d2000 , double * dr2000 , double * dd2000 , double * p2000 , double * v2000 )
```

Astronomy/StarCatalogs

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk425(r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950; r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L328) · [erfa.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329)


<a id="method-capi_b68a9880a1b134c6"></a>
## `eraFk45z`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r1950` | `double` | Параметр исходного C-объявления. |
| `d1950` | `double` | Параметр исходного C-объявления. |
| `bepoch` | `double` | Параметр исходного C-объявления. |
| `r2000` | `double *` | Параметр исходного C-объявления. |
| `d2000` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk45z ( double r1950 , double d1950 , double bepoch , double * r2000 , double * d2000 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk45z(r1950 := input_r1950; d1950 := input_d1950; bepoch := input_bepoch; r2000 := input_r2000; d2000 := input_d2000)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdacf2dd329e4716"></a>
## `eraFk524`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r2000` | `double` | Параметр исходного C-объявления. |
| `d2000` | `double` | Параметр исходного C-объявления. |
| `dr2000` | `double` | Параметр исходного C-объявления. |
| `dd2000` | `double` | Параметр исходного C-объявления. |
| `p2000` | `double` | Параметр исходного C-объявления. |
| `v2000` | `double` | Параметр исходного C-объявления. |
| `r1950` | `double *` | Параметр исходного C-объявления. |
| `d1950` | `double *` | Параметр исходного C-объявления. |
| `dr1950` | `double *` | Параметр исходного C-объявления. |
| `dd1950` | `double *` | Параметр исходного C-объявления. |
| `p1950` | `double *` | Параметр исходного C-объявления. |
| `v1950` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk524 ( double r2000 , double d2000 , double dr2000 , double dd2000 , double p2000 , double v2000 , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 , double * p1950 , double * v1950 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk524(r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aedb50d0e2d979ca"></a>
## `eraFk52h`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r5` | `double` | Параметр исходного C-объявления. |
| `d5` | `double` | Параметр исходного C-объявления. |
| `dr5` | `double` | Параметр исходного C-объявления. |
| `dd5` | `double` | Параметр исходного C-объявления. |
| `px5` | `double` | Параметр исходного C-объявления. |
| `rv5` | `double` | Параметр исходного C-объявления. |
| `rh` | `double *` | Параметр исходного C-объявления. |
| `dh` | `double *` | Параметр исходного C-объявления. |
| `drh` | `double *` | Параметр исходного C-объявления. |
| `ddh` | `double *` | Параметр исходного C-объявления. |
| `pxh` | `double *` | Параметр исходного C-объявления. |
| `rvh` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk52h ( double r5 , double d5 , double dr5 , double dd5 , double px5 , double rv5 , double * rh , double * dh , double * drh , double * ddh , double * pxh , double * rvh )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk52h(r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5; rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61666c86b501ed2e"></a>
## `eraFk54z`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r2000` | `double` | Параметр исходного C-объявления. |
| `d2000` | `double` | Параметр исходного C-объявления. |
| `bepoch` | `double` | Параметр исходного C-объявления. |
| `r1950` | `double *` | Параметр исходного C-объявления. |
| `d1950` | `double *` | Параметр исходного C-объявления. |
| `dr1950` | `double *` | Параметр исходного C-объявления. |
| `dd1950` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk54z ( double r2000 , double d2000 , double bepoch , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk54z(r2000 := input_r2000; d2000 := input_d2000; bepoch := input_bepoch; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e7131031ffefe61"></a>
## `eraFk5hip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r5h` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `s5h` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraFk5hip ( double r5h [ 3 ] [ 3 ] , double s5h [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk5hip(r5h := input_r5h; s5h := input_s5h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e7dcf4d5f6e6ec4"></a>
## `eraFk5hz`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r5` | `double` | Параметр исходного C-объявления. |
| `d5` | `double` | Параметр исходного C-объявления. |
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rh` | `double *` | Параметр исходного C-объявления. |
| `dh` | `double *` | Параметр исходного C-объявления. |

```c
void eraFk5hz ( double r5 , double d5 , double date1 , double date2 , double * rh , double * dh )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFk5hz(r5 := input_r5; d5 := input_d5; date1 := input_date1; date2 := input_date2; rh := input_rh; dh := input_dh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4309205f39b217ca"></a>
## `eraFw2m`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gamb` | `double` | Параметр исходного C-объявления. |
| `phib` | `double` | Параметр исходного C-объявления. |
| `psi` | `double` | Параметр исходного C-объявления. |
| `eps` | `double` | Параметр исходного C-объявления. |
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraFw2m ( double gamb , double phib , double psi , double eps , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFw2m(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61da7f64009d3585"></a>
## `eraFw2xy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gamb` | `double` | Параметр исходного C-объявления. |
| `phib` | `double` | Параметр исходного C-объявления. |
| `psi` | `double` | Параметр исходного C-объявления. |
| `eps` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |

```c
void eraFw2xy ( double gamb , double phib , double psi , double eps , double * x , double * y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraFw2xy(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a89ac616fdf1860"></a>
## `eraG2icrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dl` | `double` | Параметр исходного C-объявления. |
| `db` | `double` | Параметр исходного C-объявления. |
| `dr` | `double *` | Параметр исходного C-объявления. |
| `dd` | `double *` | Параметр исходного C-объявления. |

```c
void eraG2icrs ( double dl , double db , double * dr , double * dd )
```

Astronomy/GalacticCoordinates

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraG2icrs(dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L375) · [erfa.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376)


<a id="method-capi_9319bd88f71867a4"></a>
## `eraGc2gd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `xyz` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `elong` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |
| `height` | `double *` | Параметр исходного C-объявления. |

```c
int eraGc2gd ( int n , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraGc2gd(n := input_n; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38e80c6131081f35"></a>
## `eraGc2gde`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `f` | `double` | Параметр исходного C-объявления. |
| `xyz` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `elong` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |
| `height` | `double *` | Параметр исходного C-объявления. |

```c
int eraGc2gde ( double a , double f , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraGc2gde(a := input_a; f := input_f; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_001e11d2b327849b"></a>
## `eraGd2gc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `height` | `double` | Параметр исходного C-объявления. |
| `xyz` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraGd2gc ( int n , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraGd2gc(n := input_n; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a269af365036b05"></a>
## `eraGd2gce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `f` | `double` | Параметр исходного C-объявления. |
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `height` | `double` | Параметр исходного C-объявления. |
| `xyz` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraGd2gce ( double a , double f , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraGd2gce(a := input_a; f := input_f; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8c0d5ac95784893"></a>
## `eraGetLeapSeconds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `leapseconds` | `eraLEAPSECOND * *` | Параметр исходного C-объявления. |

```c
int eraGetLeapSeconds ( eraLEAPSECOND * * leapseconds )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraGetLeapSeconds(leapseconds := input_leapseconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfaextra.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_935565e21b67b9de"></a>
## `eraGmst00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |

```c
double eraGmst00 ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGmst00(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53e5e20ffcb5d3f3"></a>
## `eraGmst06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |

```c
double eraGmst06 ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGmst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eda3c471c61a9754"></a>
## `eraGmst82`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |

```c
double eraGmst82 ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGmst82(dj1 := input_dj1; dj2 := input_dj2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20d4792532a4304b"></a>
## `eraGst00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |

```c
double eraGst00a ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGst00a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36a43bea025a80f9"></a>
## `eraGst00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |

```c
double eraGst00b ( double uta , double utb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGst00b(uta := input_uta; utb := input_utb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8489185266070a3"></a>
## `eraGst06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |
| `rnpb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
double eraGst06 ( double uta , double utb , double tta , double ttb , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb; rnpb := input_rnpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ff690c64216005a"></a>
## `eraGst06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |
| `tta` | `double` | Параметр исходного C-объявления. |
| `ttb` | `double` | Параметр исходного C-объявления. |

```c
double eraGst06a ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGst06a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1706a175bf5c7d5"></a>
## `eraGst94`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uta` | `double` | Параметр исходного C-объявления. |
| `utb` | `double` | Параметр исходного C-объявления. |

```c
double eraGst94 ( double uta , double utb )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraGst94(uta := input_uta; utb := input_utb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c42ee8ccb204c2c7"></a>
## `eraH2fk5`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rh` | `double` | Параметр исходного C-объявления. |
| `dh` | `double` | Параметр исходного C-объявления. |
| `drh` | `double` | Параметр исходного C-объявления. |
| `ddh` | `double` | Параметр исходного C-объявления. |
| `pxh` | `double` | Параметр исходного C-объявления. |
| `rvh` | `double` | Параметр исходного C-объявления. |
| `r5` | `double *` | Параметр исходного C-объявления. |
| `d5` | `double *` | Параметр исходного C-объявления. |
| `dr5` | `double *` | Параметр исходного C-объявления. |
| `dd5` | `double *` | Параметр исходного C-объявления. |
| `px5` | `double *` | Параметр исходного C-объявления. |
| `rv5` | `double *` | Параметр исходного C-объявления. |

```c
void eraH2fk5 ( double rh , double dh , double drh , double ddh , double pxh , double rvh , double * r5 , double * d5 , double * dr5 , double * dd5 , double * px5 , double * rv5 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraH2fk5(rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1d9a23f88e92484"></a>
## `eraHd2ae`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ha` | `double` | Параметр исходного C-объявления. |
| `dec` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `az` | `double *` | Параметр исходного C-объявления. |
| `el` | `double *` | Параметр исходного C-объявления. |

```c
void eraHd2ae ( double ha , double dec , double phi , double * az , double * el )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraHd2ae(ha := input_ha; dec := input_dec; phi := input_phi; az := input_az; el := input_el)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce86a33a043a00e4"></a>
## `eraHd2pa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ha` | `double` | Параметр исходного C-объявления. |
| `dec` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |

```c
double eraHd2pa ( double ha , double dec , double phi )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraHd2pa(ha := input_ha; dec := input_dec; phi := input_phi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9cf81620e119b33"></a>
## `eraHfk5z`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rh` | `double` | Параметр исходного C-объявления. |
| `dh` | `double` | Параметр исходного C-объявления. |
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `r5` | `double *` | Параметр исходного C-объявления. |
| `d5` | `double *` | Параметр исходного C-объявления. |
| `dr5` | `double *` | Параметр исходного C-объявления. |
| `dd5` | `double *` | Параметр исходного C-объявления. |

```c
void eraHfk5z ( double rh , double dh , double date1 , double date2 , double * r5 , double * d5 , double * dr5 , double * dd5 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraHfk5z(rh := input_rh; dh := input_dh; date1 := input_date1; date2 := input_date2; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0f1c8dab6ba3b1b"></a>
## `eraIcrs2g`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dr` | `double` | Параметр исходного C-объявления. |
| `dd` | `double` | Параметр исходного C-объявления. |
| `dl` | `double *` | Параметр исходного C-объявления. |
| `db` | `double *` | Параметр исходного C-объявления. |

```c
void eraIcrs2g ( double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraIcrs2g(dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7448f064615586d6"></a>
## `eraIr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraIr ( double r [ 3 ] [ 3 ] )
```

VectorMatrix/Initialization

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraIr(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L464) · [erfa.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465)


<a id="method-capi_306e36455a585a81"></a>
## `eraJd2cal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |
| `iy` | `int *` | Параметр исходного C-объявления. |
| `im` | `int *` | Параметр исходного C-объявления. |
| `id` | `int *` | Параметр исходного C-объявления. |
| `fd` | `double *` | Параметр исходного C-объявления. |

```c
int eraJd2cal ( double dj1 , double dj2 , int * iy , int * im , int * id , double * fd )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraJd2cal(dj1 := input_dj1; dj2 := input_dj2; iy := input_iy; im := input_im; id := input_id; fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ddad21dc7040360"></a>
## `eraJdcalf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndp` | `int` | Параметр исходного C-объявления. |
| `dj1` | `double` | Параметр исходного C-объявления. |
| `dj2` | `double` | Параметр исходного C-объявления. |
| `iymdf` | `int [ 4 ]` | Параметр исходного C-объявления. |

```c
int eraJdcalf ( int ndp , double dj1 , double dj2 , int iymdf [ 4 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraJdcalf(ndp := input_ndp; dj1 := input_dj1; dj2 := input_dj2; iymdf := input_iymdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5e07e6896ff9648"></a>
## `eraLd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bm` | `double` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `q` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `e` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `em` | `double` | Параметр исходного C-объявления. |
| `dlim` | `double` | Параметр исходного C-объявления. |
| `p1` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLd ( double bm , double p [ 3 ] , double q [ 3 ] , double e [ 3 ] , double em , double dlim , double p1 [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLd(bm := input_bm; p := input_p; q := input_q; e := input_e; em := input_em; dlim := input_dlim; p1 := input_p1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60fe4944af12c910"></a>
## `eraLdn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `b` | `eraLDBODY [ ]` | Параметр исходного C-объявления. |
| `ob` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `sc` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `sn` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLdn ( int n , eraLDBODY b [ ] , double ob [ 3 ] , double sc [ 3 ] , double sn [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLdn(n := input_n; b := input_b; ob := input_ob; sc := input_sc; sn := input_sn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10be2e4f54b9597d"></a>
## `eraLdsun`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `e` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `em` | `double` | Параметр исходного C-объявления. |
| `p1` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLdsun ( double p [ 3 ] , double e [ 3 ] , double em , double p1 [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLdsun(p := input_p; e := input_e; em := input_em; p1 := input_p1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07ff2b10d45d65c3"></a>
## `eraLteceq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `dl` | `double` | Параметр исходного C-объявления. |
| `db` | `double` | Параметр исходного C-объявления. |
| `dr` | `double *` | Параметр исходного C-объявления. |
| `dd` | `double *` | Параметр исходного C-объявления. |

```c
void eraLteceq ( double epj , double dl , double db , double * dr , double * dd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLteceq(epj := input_epj; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0646f3beb0ed6da"></a>
## `eraLtecm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `rm` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLtecm ( double epj , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLtecm(epj := input_epj; rm := input_rm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc07d0569f2bfc6b"></a>
## `eraLteqec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `dr` | `double` | Параметр исходного C-объявления. |
| `dd` | `double` | Параметр исходного C-объявления. |
| `dl` | `double *` | Параметр исходного C-объявления. |
| `db` | `double *` | Параметр исходного C-объявления. |

```c
void eraLteqec ( double epj , double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLteqec(epj := input_epj; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7f2f61b98cebd22"></a>
## `eraLtp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLtp ( double epj , double rp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLtp(epj := input_epj; rp := input_rp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e021044852681f3"></a>
## `eraLtpb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `rpb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLtpb ( double epj , double rpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLtpb(epj := input_epj; rpb := input_rpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d686904272bfb00e"></a>
## `eraLtpecl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `vec` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLtpecl ( double epj , double vec [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLtpecl(epj := input_epj; vec := input_vec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c98496e6d1d2fc6d"></a>
## `eraLtpequ`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epj` | `double` | Параметр исходного C-объявления. |
| `veq` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraLtpequ ( double epj , double veq [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraLtpequ(epj := input_epj; veq := input_veq)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efc8851b3578c9d6"></a>
## `eraMoon98`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraMoon98 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraMoon98(date1 := input_date1; date2 := input_date2; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04dbe3231e82a72c"></a>
## `eraNum00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraNum00a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNum00a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46e1a617821dc77c"></a>
## `eraNum00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraNum00b ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNum00b(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fb9df4aa33a644a"></a>
## `eraNum06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraNum06a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNum06a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7e99c4c45207030"></a>
## `eraNumat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `epsa` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double` | Параметр исходного C-объявления. |
| `deps` | `double` | Параметр исходного C-объявления. |
| `rmatn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraNumat ( double epsa , double dpsi , double deps , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNumat(epsa := input_epsa; dpsi := input_dpsi; deps := input_deps; rmatn := input_rmatn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65927e5a5251823d"></a>
## `eraNut00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |

```c
void eraNut00a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNut00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44ac6eb22c3f483c"></a>
## `eraNut00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |

```c
void eraNut00b ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNut00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_993933c37341d545"></a>
## `eraNut06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |

```c
void eraNut06a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNut06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c18d5b542494ebb"></a>
## `eraNut80`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |

```c
void eraNut80 ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNut80(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcd9d64dcb182e0b"></a>
## `eraNutm80`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraNutm80 ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraNutm80(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf96cef6d16df9e8"></a>
## `eraObl06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraObl06 ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraObl06(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5faa0c84fc2ba63"></a>
## `eraObl80`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraObl80 ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraObl80(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e73dd73718b7d56b"></a>
## `eraP06e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `eps0` | `double *` | Параметр исходного C-объявления. |
| `psia` | `double *` | Параметр исходного C-объявления. |
| `oma` | `double *` | Параметр исходного C-объявления. |
| `bpa` | `double *` | Параметр исходного C-объявления. |
| `bqa` | `double *` | Параметр исходного C-объявления. |
| `pia` | `double *` | Параметр исходного C-объявления. |
| `bpia` | `double *` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `chia` | `double *` | Параметр исходного C-объявления. |
| `za` | `double *` | Параметр исходного C-объявления. |
| `zetaa` | `double *` | Параметр исходного C-объявления. |
| `thetaa` | `double *` | Параметр исходного C-объявления. |
| `pa` | `double *` | Параметр исходного C-объявления. |
| `gam` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |
| `psi` | `double *` | Параметр исходного C-объявления. |

```c
void eraP06e ( double date1 , double date2 , double * eps0 , double * psia , double * oma , double * bpa , double * bqa , double * pia , double * bpia , double * epsa , double * chia , double * za , double * zetaa , double * thetaa , double * pa , double * gam , double * phi , double * psi )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraP06e(date1 := input_date1; date2 := input_date2; eps0 := input_eps0; psia := input_psia; oma := input_oma; bpa := input_bpa; bqa := input_bqa; pia := input_pia; bpia := input_bpia; epsa := input_epsa; chia := input_chia; za := input_za; zetaa := input_zetaa; thetaa := input_thetaa; pa := input_pa; gam := input_gam; phi := input_phi; psi := input_psi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03f0bbbee1018129"></a>
## `eraP2pv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraP2pv ( double p [ 3 ] , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraP2pv(p := input_p; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fddd09db243795cd"></a>
## `eraP2s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `theta` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |

```c
void eraP2s ( double p [ 3 ] , double * theta , double * phi , double * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraP2s(p := input_p; theta := input_theta; phi := input_phi; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0caf67b36370b1e"></a>
## `eraPap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double eraPap ( double a [ 3 ] , double b [ 3 ] )
```

VectorMatrix/SeparationAndAngle

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraPap(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L484) · [erfa.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485)


<a id="method-capi_55eb6951dec08043"></a>
## `eraPas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `al` | `double` | Параметр исходного C-объявления. |
| `ap` | `double` | Параметр исходного C-объявления. |
| `bl` | `double` | Параметр исходного C-объявления. |
| `bp` | `double` | Параметр исходного C-объявления. |

```c
double eraPas ( double al , double ap , double bl , double bp )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraPas(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0617d01ad64e9ba2"></a>
## `eraPb06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `bzeta` | `double *` | Параметр исходного C-объявления. |
| `bz` | `double *` | Параметр исходного C-объявления. |
| `btheta` | `double *` | Параметр исходного C-объявления. |

```c
void eraPb06 ( double date1 , double date2 , double * bzeta , double * bz , double * btheta )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPb06(date1 := input_date1; date2 := input_date2; bzeta := input_bzeta; bz := input_bz; btheta := input_btheta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46012da0a9b23792"></a>
## `eraPdp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double eraPdp ( double a [ 3 ] , double b [ 3 ] )
```

VectorMatrix/VectorOps

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraPdp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L502) · [erfa.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503)


<a id="method-capi_a9fed392bd892dfa"></a>
## `eraPfw06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `gamb` | `double *` | Параметр исходного C-объявления. |
| `phib` | `double *` | Параметр исходного C-объявления. |
| `psib` | `double *` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |

```c
void eraPfw06 ( double date1 , double date2 , double * gamb , double * phib , double * psib , double * epsa )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPfw06(date1 := input_date1; date2 := input_date2; gamb := input_gamb; phib := input_phib; psib := input_psib; epsa := input_epsa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e4a79ca59c0ab83"></a>
## `eraPlan94`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `np` | `int` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraPlan94 ( double date1 , double date2 , int np , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraPlan94(date1 := input_date1; date2 := input_date2; np := input_np; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1211587f2ddd1f98"></a>
## `eraPm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double eraPm ( double p [ 3 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraPm(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_725fd345760f7b12"></a>
## `eraPmat00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPmat00 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPmat00(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e13128b09ebee9e1"></a>
## `eraPmat06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPmat06 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPmat06(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_431601e72cc80bd3"></a>
## `eraPmat76`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPmat76 ( double date1 , double date2 , double rmatp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPmat76(date1 := input_date1; date2 := input_date2; rmatp := input_rmatp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89c0a274ef433bf9"></a>
## `eraPmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `amb` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPmp ( double a [ 3 ] , double b [ 3 ] , double amb [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPmp(a := input_a; b := input_b; amb := input_amb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9146216701150a2b"></a>
## `eraPmpx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `double` | Параметр исходного C-объявления. |
| `dc` | `double` | Параметр исходного C-объявления. |
| `pr` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `pmt` | `double` | Параметр исходного C-объявления. |
| `pob` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `pco` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPmpx ( double rc , double dc , double pr , double pd , double px , double rv , double pmt , double pob [ 3 ] , double pco [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPmpx(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; pmt := input_pmt; pob := input_pob; pco := input_pco)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a03069dffbf7f552"></a>
## `eraPmsafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ra1` | `double` | Параметр исходного C-объявления. |
| `dec1` | `double` | Параметр исходного C-объявления. |
| `pmr1` | `double` | Параметр исходного C-объявления. |
| `pmd1` | `double` | Параметр исходного C-объявления. |
| `px1` | `double` | Параметр исходного C-объявления. |
| `rv1` | `double` | Параметр исходного C-объявления. |
| `ep1a` | `double` | Параметр исходного C-объявления. |
| `ep1b` | `double` | Параметр исходного C-объявления. |
| `ep2a` | `double` | Параметр исходного C-объявления. |
| `ep2b` | `double` | Параметр исходного C-объявления. |
| `ra2` | `double *` | Параметр исходного C-объявления. |
| `dec2` | `double *` | Параметр исходного C-объявления. |
| `pmr2` | `double *` | Параметр исходного C-объявления. |
| `pmd2` | `double *` | Параметр исходного C-объявления. |
| `px2` | `double *` | Параметр исходного C-объявления. |
| `rv2` | `double *` | Параметр исходного C-объявления. |

```c
int eraPmsafe ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraPmsafe(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_58a213635e1f3c33"></a>
## `eraPn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `u` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn ( double p [ 3 ] , double * r , double u [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn(p := input_p; r := input_r; u := input_u)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31173781bb289bc3"></a>
## `eraPn00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double` | Параметр исходного C-объявления. |
| `deps` | `double` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn00 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn00(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd5b54774aeb471d"></a>
## `eraPn00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn00a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbfb71eb1e1cf729"></a>
## `eraPn00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn00b ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b0c4287886e31d5"></a>
## `eraPn06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double` | Параметр исходного C-объявления. |
| `deps` | `double` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn06 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn06(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f31af7d836933260"></a>
## `eraPn06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsi` | `double *` | Параметр исходного C-объявления. |
| `deps` | `double *` | Параметр исходного C-объявления. |
| `epsa` | `double *` | Параметр исходного C-объявления. |
| `rb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbp` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPn06a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPn06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a564a5b0ac52a3a"></a>
## `eraPnm00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPnm00a ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPnm00a(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3b1c88c57b0326e"></a>
## `eraPnm00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rbpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPnm00b ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPnm00b(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_467676fb91f33166"></a>
## `eraPnm06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rnpb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPnm06a ( double date1 , double date2 , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPnm06a(date1 := input_date1; date2 := input_date2; rnpb := input_rnpb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb18df9a705af6c8"></a>
## `eraPnm80`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `rmatpn` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPnm80 ( double date1 , double date2 , double rmatpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPnm80(date1 := input_date1; date2 := input_date2; rmatpn := input_rmatpn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_630ad5a4c70b413d"></a>
## `eraPom00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `sp` | `double` | Параметр исходного C-объявления. |
| `rpom` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPom00 ( double xp , double yp , double sp , double rpom [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPom00(xp := input_xp; yp := input_yp; sp := input_sp; rpom := input_rpom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5aea49dd05f0f6a2"></a>
## `eraPpp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `apb` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPpp ( double a [ 3 ] , double b [ 3 ] , double apb [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPpp(a := input_a; b := input_b; apb := input_apb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14a5de8fcc65b38e"></a>
## `eraPpsp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `apsb` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPpsp ( double a [ 3 ] , double s , double b [ 3 ] , double apsb [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPpsp(a := input_a; s := input_s; b := input_b; apsb := input_apsb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b711333f615992c4"></a>
## `eraPr00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `dpsipr` | `double *` | Параметр исходного C-объявления. |
| `depspr` | `double *` | Параметр исходного C-объявления. |

```c
void eraPr00 ( double date1 , double date2 , double * dpsipr , double * depspr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPr00(date1 := input_date1; date2 := input_date2; dpsipr := input_dpsipr; depspr := input_depspr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53ae70c91e9d5979"></a>
## `eraPrec76`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date01` | `double` | Параметр исходного C-объявления. |
| `date02` | `double` | Параметр исходного C-объявления. |
| `date11` | `double` | Параметр исходного C-объявления. |
| `date12` | `double` | Параметр исходного C-объявления. |
| `zeta` | `double *` | Параметр исходного C-объявления. |
| `z` | `double *` | Параметр исходного C-объявления. |
| `theta` | `double *` | Параметр исходного C-объявления. |

```c
void eraPrec76 ( double date01 , double date02 , double date11 , double date12 , double * zeta , double * z , double * theta )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPrec76(date01 := input_date01; date02 := input_date02; date11 := input_date11; date12 := input_date12; zeta := input_zeta; z := input_z; theta := input_theta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccea65c4d349e75f"></a>
## `eraPv2p`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPv2p ( double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPv2p(pv := input_pv; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72c52fa57a85e345"></a>
## `eraPv2s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `theta` | `double *` | Параметр исходного C-объявления. |
| `phi` | `double *` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `td` | `double *` | Параметр исходного C-объявления. |
| `pd` | `double *` | Параметр исходного C-объявления. |
| `rd` | `double *` | Параметр исходного C-объявления. |

```c
void eraPv2s ( double pv [ 2 ] [ 3 ] , double * theta , double * phi , double * r , double * td , double * pd , double * rd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPv2s(pv := input_pv; theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_924e83b3e06c27a0"></a>
## `eraPvdpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `adb` | `double [ 2 ]` | Параметр исходного C-объявления. |

```c
void eraPvdpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double adb [ 2 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvdpv(a := input_a; b := input_b; adb := input_adb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f30f3d104f504308"></a>
## `eraPvm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `r` | `double *` | Параметр исходного C-объявления. |
| `s` | `double *` | Параметр исходного C-объявления. |

```c
void eraPvm ( double pv [ 2 ] [ 3 ] , double * r , double * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvm(pv := input_pv; r := input_r; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1650c429e91e1fce"></a>
## `eraPvmpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `amb` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvmpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double amb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvmpv(a := input_a; b := input_b; amb := input_amb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc091eb467fb53e6"></a>
## `eraPvppv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `apb` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvppv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double apb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvppv(a := input_a; b := input_b; apb := input_apb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_247e308844c15175"></a>
## `eraPvstar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `ra` | `double *` | Параметр исходного C-объявления. |
| `dec` | `double *` | Параметр исходного C-объявления. |
| `pmr` | `double *` | Параметр исходного C-объявления. |
| `pmd` | `double *` | Параметр исходного C-объявления. |
| `px` | `double *` | Параметр исходного C-объявления. |
| `rv` | `double *` | Параметр исходного C-объявления. |

```c
int eraPvstar ( double pv [ 2 ] [ 3 ] , double * ra , double * dec , double * pmr , double * pmd , double * px , double * rv )
```

Astronomy/SpaceMotion

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraPvstar(pv := input_pv; ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L321) · [erfa.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322)


<a id="method-capi_6f80fdd849af0442"></a>
## `eraPvtob`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `elong` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `height` | `double` | Параметр исходного C-объявления. |
| `xp` | `double` | Параметр исходного C-объявления. |
| `yp` | `double` | Параметр исходного C-объявления. |
| `sp` | `double` | Параметр исходного C-объявления. |
| `theta` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvtob ( double elong , double phi , double height , double xp , double yp , double sp , double theta , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvtob(elong := input_elong; phi := input_phi; height := input_height; xp := input_xp; yp := input_yp; sp := input_sp; theta := input_theta; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6255a08c7a492a19"></a>
## `eraPvu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dt` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `upv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvu ( double dt , double pv [ 2 ] [ 3 ] , double upv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvu(dt := input_dt; pv := input_pv; upv := input_upv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_173cbac2f675ecbe"></a>
## `eraPvup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dt` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvup ( double dt , double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvup(dt := input_dt; pv := input_pv; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62a289c32c42fc7f"></a>
## `eraPvxpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `axb` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPvxpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double axb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPvxpv(a := input_a; b := input_b; axb := input_axb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_914b5519b824f9c3"></a>
## `eraPxp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `axb` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraPxp ( double a [ 3 ] , double b [ 3 ] , double axb [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraPxp(a := input_a; b := input_b; axb := input_axb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b00c1b2a57321d9b"></a>
## `eraRefco`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `phpa` | `double` | Параметр исходного C-объявления. |
| `tc` | `double` | Параметр исходного C-объявления. |
| `rh` | `double` | Параметр исходного C-объявления. |
| `wl` | `double` | Параметр исходного C-объявления. |
| `refa` | `double *` | Параметр исходного C-объявления. |
| `refb` | `double *` | Параметр исходного C-объявления. |

```c
void eraRefco ( double phpa , double tc , double rh , double wl , double * refa , double * refb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRefco(phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; refa := input_refa; refb := input_refb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0003c13aa1446c24"></a>
## `eraRm2v`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `w` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRm2v ( double r [ 3 ] [ 3 ] , double w [ 3 ] )
```

VectorMatrix/RotationVectors

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRm2v(r := input_r; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L480) · [erfa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481)


<a id="method-capi_1aad26e2bf9fe3b5"></a>
## `eraRv2m`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `w` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRv2m ( double w [ 3 ] , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRv2m(w := input_w; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffafccf0aa489ca5"></a>
## `eraRx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `phi` | `double` | Параметр исходного C-объявления. |
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRx ( double phi , double r [ 3 ] [ 3 ] )
```

VectorMatrix/BuildRotations

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRx(phi := input_phi; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L452) · [erfa.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453)


<a id="method-capi_13a0b2a5781299af"></a>
## `eraRxp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `rp` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double rp [ 3 ] )
```

VectorMatrix/MatrixVectorProducts

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRxp(r := input_r; p := input_p; rp := input_rp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L474) · [erfa.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475)


<a id="method-capi_d4b1dfb196dac001"></a>
## `eraRxpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double rpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRxpv(r := input_r; pv := input_pv; rpv := input_rpv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d724135dc16fb82"></a>
## `eraRxr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `atb` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRxr ( double a [ 3 ] [ 3 ] , double b [ 3 ] [ 3 ] , double atb [ 3 ] [ 3 ] )
```

VectorMatrix/MatrixOps

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRxr(a := input_a; b := input_b; atb := input_atb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L470) · [erfa.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471)


<a id="method-capi_2878fa4197ef9687"></a>
## `eraRy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `theta` | `double` | Параметр исходного C-объявления. |
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRy ( double theta , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRy(theta := input_theta; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7af55ce6e6145a79"></a>
## `eraRz`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `psi` | `double` | Параметр исходного C-объявления. |
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraRz ( double psi , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraRz(psi := input_psi; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_621d64311cdf694a"></a>
## `eraS00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
double eraS00 ( double date1 , double date2 , double x , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraS00(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0afe551e5626306b"></a>
## `eraS00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraS00a ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraS00a(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ff6f16c46bab0df"></a>
## `eraS00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraS00b ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraS00b(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dfbcb94d5e76607"></a>
## `eraS06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
double eraS06 ( double date1 , double date2 , double x , double y )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraS06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ca2aeb745da2c50"></a>
## `eraS06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraS06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraS06a(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00e949a4d10d7562"></a>
## `eraS2c`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `theta` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `c` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraS2c ( double theta , double phi , double c [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraS2c(theta := input_theta; phi := input_phi; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c83e5d66dd6caa0"></a>
## `eraS2p`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `theta` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraS2p ( double theta , double phi , double r , double p [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraS2p(theta := input_theta; phi := input_phi; r := input_r; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b60d234589f2793a"></a>
## `eraS2pv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `theta` | `double` | Параметр исходного C-объявления. |
| `phi` | `double` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `td` | `double` | Параметр исходного C-объявления. |
| `pd` | `double` | Параметр исходного C-объявления. |
| `rd` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraS2pv ( double theta , double phi , double r , double td , double pd , double rd , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraS2pv(theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42e45fe6f38ba8f1"></a>
## `eraS2xpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `double` | Параметр исходного C-объявления. |
| `s2` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `spv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraS2xpv ( double s1 , double s2 , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraS2xpv(s1 := input_s1; s2 := input_s2; pv := input_pv; spv := input_spv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_790e032e5187fc2c"></a>
## `eraSepp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `b` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
double eraSepp ( double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraSepp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72017a131272651b"></a>
## `eraSeps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `al` | `double` | Параметр исходного C-объявления. |
| `ap` | `double` | Параметр исходного C-объявления. |
| `bl` | `double` | Параметр исходного C-объявления. |
| `bp` | `double` | Параметр исходного C-объявления. |

```c
double eraSeps ( double al , double ap , double bl , double bp )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraSeps(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad160e1e554f91c6"></a>
## `eraSetLeapSeconds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `leapseconds` | `eraLEAPSECOND *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
void eraSetLeapSeconds ( eraLEAPSECOND * leapseconds , int count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraSetLeapSeconds(leapseconds := input_leapseconds; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfaextra.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_829cb52971946b97"></a>
## `eraSofaVersion`

### Аргументы

Без аргументов.

```c
const char * eraSofaVersion ( void )
```

* Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
astro\erfa\eraSofaVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [erfaextra.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L57) · [erfaextra.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62)


<a id="method-capi_ad401db7ee77dc28"></a>
## `eraSp00`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |

```c
double eraSp00 ( double date1 , double date2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
astro\erfa\eraSp00(date1 := input_date1; date2 := input_date2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03ba7de34033ed33"></a>
## `eraStarpm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ra1` | `double` | Параметр исходного C-объявления. |
| `dec1` | `double` | Параметр исходного C-объявления. |
| `pmr1` | `double` | Параметр исходного C-объявления. |
| `pmd1` | `double` | Параметр исходного C-объявления. |
| `px1` | `double` | Параметр исходного C-объявления. |
| `rv1` | `double` | Параметр исходного C-объявления. |
| `ep1a` | `double` | Параметр исходного C-объявления. |
| `ep1b` | `double` | Параметр исходного C-объявления. |
| `ep2a` | `double` | Параметр исходного C-объявления. |
| `ep2b` | `double` | Параметр исходного C-объявления. |
| `ra2` | `double *` | Параметр исходного C-объявления. |
| `dec2` | `double *` | Параметр исходного C-объявления. |
| `pmr2` | `double *` | Параметр исходного C-объявления. |
| `pmd2` | `double *` | Параметр исходного C-объявления. |
| `px2` | `double *` | Параметр исходного C-объявления. |
| `rv2` | `double *` | Параметр исходного C-объявления. |

```c
int eraStarpm ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraStarpm(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1de34387e2598da"></a>
## `eraStarpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ra` | `double` | Параметр исходного C-объявления. |
| `dec` | `double` | Параметр исходного C-объявления. |
| `pmr` | `double` | Параметр исходного C-объявления. |
| `pmd` | `double` | Параметр исходного C-объявления. |
| `px` | `double` | Параметр исходного C-объявления. |
| `rv` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraStarpv ( double ra , double dec , double pmr , double pmd , double px , double rv , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraStarpv(ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv; pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e7ffb75bee67400"></a>
## `eraSxp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `double` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `sp` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraSxp ( double s , double p [ 3 ] , double sp [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraSxp(s := input_s; p := input_p; sp := input_sp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_013c165b836e2c08"></a>
## `eraSxpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `double` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `spv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraSxpv ( double s , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraSxpv(s := input_s; pv := input_pv; spv := input_spv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_720b0ecd03d398dd"></a>
## `eraTaitt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tai1` | `double` | Параметр исходного C-объявления. |
| `tai2` | `double` | Параметр исходного C-объявления. |
| `tt1` | `double *` | Параметр исходного C-объявления. |
| `tt2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTaitt ( double tai1 , double tai2 , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTaitt(tai1 := input_tai1; tai2 := input_tai2; tt1 := input_tt1; tt2 := input_tt2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69e08451d8750d34"></a>
## `eraTaiut1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tai1` | `double` | Параметр исходного C-объявления. |
| `tai2` | `double` | Параметр исходного C-объявления. |
| `dta` | `double` | Параметр исходного C-объявления. |
| `ut11` | `double *` | Параметр исходного C-объявления. |
| `ut12` | `double *` | Параметр исходного C-объявления. |

```c
int eraTaiut1 ( double tai1 , double tai2 , double dta , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTaiut1(tai1 := input_tai1; tai2 := input_tai2; dta := input_dta; ut11 := input_ut11; ut12 := input_ut12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da4fad6d481de084"></a>
## `eraTaiutc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tai1` | `double` | Параметр исходного C-объявления. |
| `tai2` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double *` | Параметр исходного C-объявления. |
| `utc2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTaiutc ( double tai1 , double tai2 , double * utc1 , double * utc2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTaiutc(tai1 := input_tai1; tai2 := input_tai2; utc1 := input_utc1; utc2 := input_utc2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bf88bd9a8ffa433"></a>
## `eraTcbtdb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tcb1` | `double` | Параметр исходного C-объявления. |
| `tcb2` | `double` | Параметр исходного C-объявления. |
| `tdb1` | `double *` | Параметр исходного C-объявления. |
| `tdb2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTcbtdb ( double tcb1 , double tcb2 , double * tdb1 , double * tdb2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTcbtdb(tcb1 := input_tcb1; tcb2 := input_tcb2; tdb1 := input_tdb1; tdb2 := input_tdb2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_100cca20ceb1c1db"></a>
## `eraTcgtt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tcg1` | `double` | Параметр исходного C-объявления. |
| `tcg2` | `double` | Параметр исходного C-объявления. |
| `tt1` | `double *` | Параметр исходного C-объявления. |
| `tt2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTcgtt ( double tcg1 , double tcg2 , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTcgtt(tcg1 := input_tcg1; tcg2 := input_tcg2; tt1 := input_tt1; tt2 := input_tt2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77b21084c415350d"></a>
## `eraTdbtcb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tdb1` | `double` | Параметр исходного C-объявления. |
| `tdb2` | `double` | Параметр исходного C-объявления. |
| `tcb1` | `double *` | Параметр исходного C-объявления. |
| `tcb2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTdbtcb ( double tdb1 , double tdb2 , double * tcb1 , double * tcb2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTdbtcb(tdb1 := input_tdb1; tdb2 := input_tdb2; tcb1 := input_tcb1; tcb2 := input_tcb2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9114d3b4d1f7bdd8"></a>
## `eraTdbtt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tdb1` | `double` | Параметр исходного C-объявления. |
| `tdb2` | `double` | Параметр исходного C-объявления. |
| `dtr` | `double` | Параметр исходного C-объявления. |
| `tt1` | `double *` | Параметр исходного C-объявления. |
| `tt2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTdbtt ( double tdb1 , double tdb2 , double dtr , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTdbtt(tdb1 := input_tdb1; tdb2 := input_tdb2; dtr := input_dtr; tt1 := input_tt1; tt2 := input_tt2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1466c81d2dad6cc5"></a>
## `eraTf2a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `char` | Параметр исходного C-объявления. |
| `ihour` | `int` | Параметр исходного C-объявления. |
| `imin` | `int` | Параметр исходного C-объявления. |
| `sec` | `double` | Параметр исходного C-объявления. |
| `rad` | `double *` | Параметр исходного C-объявления. |

```c
int eraTf2a ( char s , int ihour , int imin , double sec , double * rad )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTf2a(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; rad := input_rad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a25e7f41335fe72"></a>
## `eraTf2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `char` | Параметр исходного C-объявления. |
| `ihour` | `int` | Параметр исходного C-объявления. |
| `imin` | `int` | Параметр исходного C-объявления. |
| `sec` | `double` | Параметр исходного C-объявления. |
| `days` | `double *` | Параметр исходного C-объявления. |

```c
int eraTf2d ( char s , int ihour , int imin , double sec , double * days )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTf2d(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; days := input_days)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab7954310ea5d9d6"></a>
## `eraTpors`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xi` | `double` | Параметр исходного C-объявления. |
| `eta` | `double` | Параметр исходного C-объявления. |
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `a01` | `double *` | Параметр исходного C-объявления. |
| `b01` | `double *` | Параметр исходного C-объявления. |
| `a02` | `double *` | Параметр исходного C-объявления. |
| `b02` | `double *` | Параметр исходного C-объявления. |

```c
int eraTpors ( double xi , double eta , double a , double b , double * a01 , double * b01 , double * a02 , double * b02 )
```

Астрономия/Гномоника

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTpors(xi := input_xi; eta := input_eta; a := input_a; b := input_b; a01 := input_a01; b01 := input_b01; a02 := input_a02; b02 := input_b02)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L430) · [erfa.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431)


<a id="method-capi_a55945cd2b0f7321"></a>
## `eraTporv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xi` | `double` | Параметр исходного C-объявления. |
| `eta` | `double` | Параметр исходного C-объявления. |
| `v` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `v01` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `v02` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
int eraTporv ( double xi , double eta , double v [ 3 ] , double v01 [ 3 ] , double v02 [ 3 ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTporv(xi := input_xi; eta := input_eta; v := input_v; v01 := input_v01; v02 := input_v02)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_199e0fdcff3ffb67"></a>
## `eraTpsts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xi` | `double` | Параметр исходного C-объявления. |
| `eta` | `double` | Параметр исходного C-объявления. |
| `a0` | `double` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `a` | `double *` | Параметр исходного C-объявления. |
| `b` | `double *` | Параметр исходного C-объявления. |

```c
void eraTpsts ( double xi , double eta , double a0 , double b0 , double * a , double * b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraTpsts(xi := input_xi; eta := input_eta; a0 := input_a0; b0 := input_b0; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a3f84e6700c045c"></a>
## `eraTpstv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xi` | `double` | Параметр исходного C-объявления. |
| `eta` | `double` | Параметр исходного C-объявления. |
| `v0` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `v` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraTpstv ( double xi , double eta , double v0 [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraTpstv(xi := input_xi; eta := input_eta; v0 := input_v0; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fccf0ba41cb92f11"></a>
## `eraTpxes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `a0` | `double` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `xi` | `double *` | Параметр исходного C-объявления. |
| `eta` | `double *` | Параметр исходного C-объявления. |

```c
int eraTpxes ( double a , double b , double a0 , double b0 , double * xi , double * eta )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTpxes(a := input_a; b := input_b; a0 := input_a0; b0 := input_b0; xi := input_xi; eta := input_eta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2748d3262367a39b"></a>
## `eraTpxev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `v0` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `xi` | `double *` | Параметр исходного C-объявления. |
| `eta` | `double *` | Параметр исходного C-объявления. |

```c
int eraTpxev ( double v [ 3 ] , double v0 [ 3 ] , double * xi , double * eta )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTpxev(v := input_v; v0 := input_v0; xi := input_xi; eta := input_eta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe6e091c5096977d"></a>
## `eraTr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `rt` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraTr ( double r [ 3 ] [ 3 ] , double rt [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraTr(r := input_r; rt := input_rt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e40fc85faea00690"></a>
## `eraTrxp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |
| `trp` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraTrxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double trp [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraTrxp(r := input_r; p := input_p; trp := input_trp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39e7252d42c6300e"></a>
## `eraTrxpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |
| `trpv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraTrxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double trpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraTrxpv(r := input_r; pv := input_pv; trpv := input_trpv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b2d637c0c9698ed"></a>
## `eraTttai`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tt1` | `double` | Параметр исходного C-объявления. |
| `tt2` | `double` | Параметр исходного C-объявления. |
| `tai1` | `double *` | Параметр исходного C-объявления. |
| `tai2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTttai ( double tt1 , double tt2 , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTttai(tt1 := input_tt1; tt2 := input_tt2; tai1 := input_tai1; tai2 := input_tai2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1226554e9e2cfe1"></a>
## `eraTttcg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tt1` | `double` | Параметр исходного C-объявления. |
| `tt2` | `double` | Параметр исходного C-объявления. |
| `tcg1` | `double *` | Параметр исходного C-объявления. |
| `tcg2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTttcg ( double tt1 , double tt2 , double * tcg1 , double * tcg2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTttcg(tt1 := input_tt1; tt2 := input_tt2; tcg1 := input_tcg1; tcg2 := input_tcg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cb9cb9f27cba9bc"></a>
## `eraTttdb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tt1` | `double` | Параметр исходного C-объявления. |
| `tt2` | `double` | Параметр исходного C-объявления. |
| `dtr` | `double` | Параметр исходного C-объявления. |
| `tdb1` | `double *` | Параметр исходного C-объявления. |
| `tdb2` | `double *` | Параметр исходного C-объявления. |

```c
int eraTttdb ( double tt1 , double tt2 , double dtr , double * tdb1 , double * tdb2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTttdb(tt1 := input_tt1; tt2 := input_tt2; dtr := input_dtr; tdb1 := input_tdb1; tdb2 := input_tdb2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0544b8941b15bf93"></a>
## `eraTtut1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tt1` | `double` | Параметр исходного C-объявления. |
| `tt2` | `double` | Параметр исходного C-объявления. |
| `dt` | `double` | Параметр исходного C-объявления. |
| `ut11` | `double *` | Параметр исходного C-объявления. |
| `ut12` | `double *` | Параметр исходного C-объявления. |

```c
int eraTtut1 ( double tt1 , double tt2 , double dt , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraTtut1(tt1 := input_tt1; tt2 := input_tt2; dt := input_dt; ut11 := input_ut11; ut12 := input_ut12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9f4c81d988afe20"></a>
## `eraUt1tai`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ut11` | `double` | Параметр исходного C-объявления. |
| `ut12` | `double` | Параметр исходного C-объявления. |
| `dta` | `double` | Параметр исходного C-объявления. |
| `tai1` | `double *` | Параметр исходного C-объявления. |
| `tai2` | `double *` | Параметр исходного C-объявления. |

```c
int eraUt1tai ( double ut11 , double ut12 , double dta , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraUt1tai(ut11 := input_ut11; ut12 := input_ut12; dta := input_dta; tai1 := input_tai1; tai2 := input_tai2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d352980bb2e0c9e8"></a>
## `eraUt1tt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ut11` | `double` | Параметр исходного C-объявления. |
| `ut12` | `double` | Параметр исходного C-объявления. |
| `dt` | `double` | Параметр исходного C-объявления. |
| `tt1` | `double *` | Параметр исходного C-объявления. |
| `tt2` | `double *` | Параметр исходного C-объявления. |

```c
int eraUt1tt ( double ut11 , double ut12 , double dt , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraUt1tt(ut11 := input_ut11; ut12 := input_ut12; dt := input_dt; tt1 := input_tt1; tt2 := input_tt2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3b8a0f419dad119"></a>
## `eraUt1utc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ut11` | `double` | Параметр исходного C-объявления. |
| `ut12` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `utc1` | `double *` | Параметр исходного C-объявления. |
| `utc2` | `double *` | Параметр исходного C-объявления. |

```c
int eraUt1utc ( double ut11 , double ut12 , double dut1 , double * utc1 , double * utc2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraUt1utc(ut11 := input_ut11; ut12 := input_ut12; dut1 := input_dut1; utc1 := input_utc1; utc2 := input_utc2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43b09af049d9ef69"></a>
## `eraUtctai`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `tai1` | `double *` | Параметр исходного C-объявления. |
| `tai2` | `double *` | Параметр исходного C-объявления. |

```c
int eraUtctai ( double utc1 , double utc2 , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraUtctai(utc1 := input_utc1; utc2 := input_utc2; tai1 := input_tai1; tai2 := input_tai2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4f8240129e0d054"></a>
## `eraUtcut1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `utc1` | `double` | Параметр исходного C-объявления. |
| `utc2` | `double` | Параметр исходного C-объявления. |
| `dut1` | `double` | Параметр исходного C-объявления. |
| `ut11` | `double *` | Параметр исходного C-объявления. |
| `ut12` | `double *` | Параметр исходного C-объявления. |

```c
int eraUtcut1 ( double utc1 , double utc2 , double dut1 , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraUtcut1(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; ut11 := input_ut11; ut12 := input_ut12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3fc426a4cda2cba"></a>
## `eraVersion`

### Аргументы

Без аргументов.

```c
const char * eraVersion ( void )
```

* Возвращает версию пакета, * как определено в configure.ac * в строковом format.

config.h определяет макросы информации о версии; он автоматически генерируется в процессе сборки autotools.
без него макросы придется определять явно при вызове compiler.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
astro\erfa\eraVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [erfaversion.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaversion.c#L9) · [erfaextra.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L29) · [erfaextra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L34)


<a id="method-capi_b4865be6302a62a2"></a>
## `eraVersionMajor`

### Аргументы

Без аргументов.

```c
int eraVersionMajor ( void )
```

* Возвращает основную версию пакета, * как определено в configure.ac * как integer.

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraVersionMajor()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [erfaextra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L36) · [erfaextra.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41)


<a id="method-capi_fdd537f651c29220"></a>
## `eraVersionMicro`

### Аргументы

Без аргументов.

```c
int eraVersionMicro ( void )
```

* Возвращает микроверсию пакета * как определено в configure.ac * как integer

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraVersionMicro()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [erfaextra.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L50) · [erfaextra.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55)


<a id="method-capi_1912fd28910e6539"></a>
## `eraVersionMinor`

### Аргументы

Без аргументов.

```c
int eraVersionMinor ( void )
```

* Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

**Native result:** `int`.

**Форма вызова:**

```lm2
astro\erfa\eraVersionMinor()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [erfaextra.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L43) · [erfaextra.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48)


<a id="method-capi_d9a2cc0853c4b5fc"></a>
## `eraXy06`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |

```c
void eraXy06 ( double date1 , double date2 , double * x , double * y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraXy06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13024ac1d68b8a86"></a>
## `eraXys00a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |
| `s` | `double *` | Параметр исходного C-объявления. |

```c
void eraXys00a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraXys00a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab74c5ba44fee39c"></a>
## `eraXys00b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |
| `s` | `double *` | Параметр исходного C-объявления. |

```c
void eraXys00b ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraXys00b(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_436c8f93896a53b3"></a>
## `eraXys06a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date1` | `double` | Параметр исходного C-объявления. |
| `date2` | `double` | Параметр исходного C-объявления. |
| `x` | `double *` | Параметр исходного C-объявления. |
| `y` | `double *` | Параметр исходного C-объявления. |
| `s` | `double *` | Параметр исходного C-объявления. |

```c
void eraXys06a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraXys06a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4066e082bc59350a"></a>
## `eraZp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `double [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraZp ( double p [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraZp(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d0bd9d99c1e60d3"></a>
## `eraZpv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pv` | `double [ 2 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraZpv ( double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraZpv(pv := input_pv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b944969d956b00fb"></a>
## `eraZr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |

```c
void eraZr ( double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
astro\erfa\eraZr(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [erfa.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
