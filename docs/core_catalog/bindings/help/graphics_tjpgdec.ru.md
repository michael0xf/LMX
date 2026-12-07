# graphics:tjpgdec — справка по методам

Закреплённая версия исходников: `R0.03 + official patch1 (2023-05-17; build view)`. Лицензия: Разрешительное уведомление ChaN.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jd` | `JDEC *` | Параметр исходного C-объявления. |
| `outfunc` | `int ( * ) ( JDEC * , void * , JRECT * )` | Параметр исходного C-объявления. |
| `scale` | `uint8_t` | Параметр исходного C-объявления. |

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Native result:** `JRESULT`.

**Форма вызова:**

```lm2
image\tjpgdec\jd_decomp(jd := input_jd; outfunc := input_outfunc; scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jd` | `JDEC *` | Параметр исходного C-объявления. |
| `infunc` | `size_t ( * ) ( JDEC * , uint8_t * , size_t )` | Параметр исходного C-объявления. |
| `pool` | `void *` | Параметр исходного C-объявления. |
| `sz_pool` | `size_t` | Параметр исходного C-объявления. |
| `dev` | `void *` | Параметр исходного C-объявления. |

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

function TJpgDec API

**Native result:** `JRESULT`.

**Форма вызова:**

```lm2
image\tjpgdec\jd_prepare(jd := input_jd; infunc := input_infunc; pool := input_pool; sz_pool := input_sz_pool; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94)
