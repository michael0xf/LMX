# scientific_formats:netcdf — справка по методам

Закреплённая версия исходников: `4.10.1`. Лицензия: Разрешительная лицензия UCAR/Unidata, MIT, Unicode-DFS-2015, Zlib и bzip2-1.0.6 (сохранённые встроенные компоненты C).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_e35390824b54e6ef"></a>
## `NCJaddstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@c.NCjson` | — |
| `sort` | `int` | — |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJaddstring ( NCjson * json , int sort , const char * s )
```

Добавьте atomic значение к object array или dict.

**Native result:** `int`.

**Форма вызова [`NCJaddstring`](../document.lm2#L60412):**

```lm2
document\json\netcdf\NCJaddstring(input_json input_sort input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L98) · [ncjson.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L99)


<a id="method-capi_661e470e6a3e732d"></a>
## `NCJappend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `value` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJappend ( NCjson * object , NCjson * value )
```

Добавить значение к object array или dict.

**Native result:** `int`.

**Форма вызова [`NCJappend`](../document.lm2#L60474):**

```lm2
document\json\netcdf\NCJappend(input_object input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1052) · [ncjson.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L101) · [ncjson.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L102)


<a id="method-capi_da1d17e1f998d296"></a>
## `NCJappendint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `n` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | — |

```c
OPTEXPORT int NCJappendint ( NCjson * object , long long n )
```

Добавьте значение int к object array или dict.

Добавьте значение int в object array/диктанта.

**Native result:** `int`.

**Форма вызова [`NCJappendint`](../document.lm2#L60338):**

```lm2
document\json\netcdf\NCJappendint(input_object input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1088) · [ncjson.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L107) · [ncjson.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L108)


<a id="method-capi_7068552461a41a37"></a>
## `NCJappendstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `sort` | `int` | — |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJappendstring ( NCjson * object , int sort , const char * s )
```

Добавьте строковое значение в object array или dict.

**Native result:** `int`.

**Форма вызова [`NCJappendstring`](../document.lm2#L60426):**

```lm2
document\json\netcdf\NCJappendstring(input_object input_sort input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1069) · [ncjson.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L104) · [ncjson.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L105)


<a id="method-capi_cbd23dda9812a0d9"></a>
## `NCJclone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `clonep` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJclone ( const NCjson * json , NCjson * * clonep )
```

Глубокое клонирование object json

**Native result:** `int`.

**Форма вызова [`NCJclone`](../document.lm2#L60223):**

```lm2
document\json\netcdf\NCJclone(input_json input_clonep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L125) · [ncjson.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L126)


<a id="method-capi_9c5f6c395dde1360"></a>
## `NCJcvt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `outsort` | `int` | — |
| `output` | `c.lmx_scientific_formats_netcdf_struct_NCJconst_32cf339f6d` | — |

```c
OPTEXPORT int NCJcvt ( const NCjson * value , int outsort , struct NCJconst * output )
```

Преобразовать одну сортировку json в значение другого type; не используйте объединение, чтобы мы знали, когда вернуть sval

Преобразование значения JSON в эквивалентное значение указанного типа.

**Native result:** `int`.

**Форма вызова [`NCJcvt`](../document.lm2#L60210):**

```lm2
document\json\netcdf\NCJcvt(input_value input_outsort input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L729) · [ncjson.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L95) · [ncjson.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L96)


<a id="method-capi_4c6c927347fc31d1"></a>
## `NCJdictget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `valuep` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_3d87fe42aa` | — |

```c
OPTEXPORT int NCJdictget ( const NCjson * dict , const char * key , const NCjson * * valuep )
```

Получить значение ключа dict по имени

**Native result:** `int`.

**Форма вызова [`NCJdictget`](../document.lm2#L60195):**

```lm2
document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L89) · [ncjson.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L90)


<a id="method-capi_fa8736fb2695f30a"></a>
## `NCJdictlookup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT NCjson * NCJdictlookup ( const NCjson * dict , const char * key )
```

Функциональная версия NCJdictget

**Native result:** `NCjson *`.

**Форма вызова [`NCJdictlookup`](../document.lm2#L60180):**

```lm2
document\json\netcdf\NCJdictlookup(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L647) · [ncjson.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L92) · [ncjson.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L93)


<a id="method-capi_454e151352c9664b"></a>
## `NCJdictsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jdict` | `@c.NCjson` | — |

```c
extern void NCJdictsort ( NCjson * jdict )
```

Сортировка словаря по ключу

**Native result:** `void`.

**Форма вызова [`NCJdictsort`](../document.lm2#L60453):**

```lm2
document\json\netcdf\NCJdictsort(input_jdict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L136) · [ncjson.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L137)


<a id="method-capi_73f88ac109857adb"></a>
## `NCJdump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |
| `arg3` | `@c.FILE` | — |

```c
OPTEXPORT void NCJdump ( const NCjson * json , unsigned flags , FILE * )
```

дамп object NCjson* в выходной файл

**Native result:** `void`.

**Форма вызова [`NCJdump`](../document.lm2#L60250):**

```lm2
document\json\netcdf\NCJdump(input_json input_flags input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L130) · [ncjson.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L131)


<a id="method-capi_c3fae8addd96309b"></a>
## `NCJinsert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jvalue` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJinsert ( NCjson * object , const char * key , NCjson * jvalue )
```

Вставьте пару (string)ключ-(NCjson*)значение в object dict. ключ будет скопирован; jvalue не будет

Вставьте пару ключ-значение в object dict. ключ будет strdup, jvalue будет использоваться без копирования.
Если ключ уже существует, его значение перезаписывается.

**Native result:** `int`.

**Форма вызова [`NCJinsert`](../document.lm2#L60383):**

```lm2
document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L973) · [ncjson.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L110) · [ncjson.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L111)


<a id="method-capi_423059d24ca92e9a"></a>
## `NCJinsertint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `n` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | — |

```c
OPTEXPORT int NCJinsertint ( NCjson * object , const char * key , long long n )
```

Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

**Native result:** `int`.

**Форма вызова [`NCJinsertint`](../document.lm2#L60353):**

```lm2
document\json\netcdf\NCJinsertint(input_object input_key input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1031) · [ncjson.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L119) · [ncjson.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L120)


<a id="method-capi_9e6b722a66fac293"></a>
## `NCJinsertstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJinsertstring ( NCjson * object , const char * key , const char * value )
```

Вставьте пару ключ-значение в object dict. ключ и значение будут скопированы

Вставьте пару ключ-значение в object dict. ключ будет передан по стрдупу

**Native result:** `int`.

**Форма вызова [`NCJinsertstring`](../document.lm2#L60368):**

```lm2
document\json\netcdf\NCJinsertstring(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1014) · [ncjson.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L113) · [ncjson.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L114)


<a id="method-capi_226285a09c93e559"></a>
## `NCJnew`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sort` | `int` | — |
| `objectp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnew ( int sort , NCjson * * objectp )
```

Создайте новый узел JSON заданного типа.

function сборки

**Native result:** `int`.

**Форма вызова [`NCJnew`](../document.lm2#L60308):**

```lm2
document\json\netcdf\NCJnew(input_sort input_objectp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L566) · [ncjson.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L80) · [ncjson.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L81)


<a id="method-capi_4839f8bbb92435c6"></a>
## `NCJnewstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sort` | `int` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnewstring ( int sort , const char * value , NCjson * * jsonp )
```

Создать новый object json с заданным строковым содержимым.

**Native result:** `int`.

**Форма вызова [`NCJnewstring`](../document.lm2#L60295):**

```lm2
document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L83) · [ncjson.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L84)


<a id="method-capi_7f3f63a2957bff6d"></a>
## `NCJnewstringn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sort` | `int` | — |
| `len` | `size_t` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnewstringn ( int sort , size_t len , const char * value , NCjson * * jsonp )
```

Создайте новый object json с заданным содержимым подсчитанной string.

**Native result:** `int`.

**Форма вызова [`NCJnewstringn`](../document.lm2#L60325):**

```lm2
document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L86) · [ncjson.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L87)


<a id="method-capi_e847800ca78f9c91"></a>
## `NCJoverwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJoverwrite ( NCjson * object , const char * key , NCjson * value )
```

Перезаписать пару ключ-значение в object dict. Действуйте как NCJinsert, если ключ не найден.

Перезаписать пару ключ-значение в object dict.
Если ключ не существует, действуйте как NCJinsert().

**Native result:** `int`.

**Форма вызова [`NCJoverwrite`](../document.lm2#L60397):**

```lm2
document\json\netcdf\NCJoverwrite(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1104) · [ncjson.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L116) · [ncjson.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L117)


<a id="method-capi_c9bf49a1a6b15e60"></a>
## `NCJparse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `flags` | `unsigned` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJparse ( const char * text , unsigned flags , NCjson * * jsonp )
```

Разобрать string в NCjson

**Native result:** `int`.

**Форма вызова [`NCJparse`](../document.lm2#L60280):**

```lm2
document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L71) · [ncjson.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L72)


<a id="method-capi_528ac750b599817b"></a>
## `NCJparsen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | — |
| `text` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `flags` | `unsigned` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJparsen ( size_t len , const char * text , unsigned flags , NCjson * * jsonp )
```

Разобрать посчитанную string в NCjson

**Native result:** `int`.

**Форма вызова [`NCJparsen`](../document.lm2#L60443):**

```lm2
document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L74) · [ncjson.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L75)


<a id="method-capi_09723d711859db97"></a>
## `NCJreclaim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@c.NCjson` | — |

```c
OPTEXPORT void NCJreclaim ( NCjson * json )
```

Восстановить дерево JSON

**Native result:** `void`.

**Форма вызова [`NCJreclaim`](../document.lm2#L60462):**

```lm2
document\json\netcdf\NCJreclaim(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L77) · [ncjson.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L78)


<a id="method-capi_efe9d103c1218070"></a>
## `NCJtotext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |

```c
OPTEXPORT const char * NCJtotext ( const NCjson * json , unsigned flags )
```

преобразовать object NCjson* в выходную string

**Native result:** `const char *`.

**Форма вызова [`NCJtotext`](../document.lm2#L60236):**

```lm2
document\json\netcdf\NCJtotext(input_json input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L133) · [ncjson.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L134)


<a id="method-capi_63f397ee83c8f1ab"></a>
## `NCJunparse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |
| `textp` | `@@char` | — |

```c
OPTEXPORT int NCJunparse ( const NCjson * json , unsigned flags , char * * textp )
```

Unparser для преобразования object NCjson в текст в buffer

**Native result:** `int`.

**Форма вызова [`NCJunparse`](../document.lm2#L60265):**

```lm2
document\json\netcdf\NCJunparse(input_json input_flags input_textp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncjson.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1140) · [ncjson.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L122) · [ncjson.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L123)


<a id="method-capi_feeadc2aedcec297"></a>
## `NC_NOOP_inq_filter_avail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `id` | `unsigned` | Игнорируется. |

```c
EXTERNL int NC_NOOP_inq_filter_avail ( int ncid , unsigned id )
```

Не работает проверка доступности фильтра. Всегда возвращает NC_ENOFILTER.

**Результат:** ::NC_ENOFILTER Фильтр отсутствует.

**Форма вызова [`NC_NOOP_inq_filter_avail`](../document.lm2#L71221):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_filter_avail(input_ncid input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L147) · [netcdf_dispatch.h.in:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L194)


<a id="method-capi_855542a0a7d4e68e"></a>
## `NC_NOOP_inq_var_filter_ids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `nfilters` | `@size_t` | Получает 0, если не NULL. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Игнорируется. |

```c
EXTERNL int NC_NOOP_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

Нет операции для запроса фильтра. Сообщает об отсутствии фильтров.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`NC_NOOP_inq_var_filter_ids`](../document.lm2#L70385):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L110) · [netcdf_dispatch.h.in:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L192)


<a id="method-capi_1b166bce154036a1"></a>
## `NC_NOOP_inq_var_filter_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `id` | `unsigned` | Игнорируется. |
| `nparams` | `@size_t` | Игнорируется. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Игнорируется. |

```c
EXTERNL int NC_NOOP_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

Нет операций для запроса информации о фильтре. Всегда возвращает NC_ENOFILTER.

**Результат:** ::NC_ENOFILTER Фильтр не определен.

**Форма вызова [`NC_NOOP_inq_var_filter_info`](../document.lm2#L70517):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L128) · [netcdf_dispatch.h.in:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L193)


<a id="method-capi_89dd6b64e108e650"></a>
## `NC_NOTNC3_get_varm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Игнорируется. |
| `edges` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Игнорируется. |
| `stride` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Игнорируется. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Игнорируется. |
| `value0` | `@` | Игнорируется. |
| `memtype` | `c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC3_get_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , void * value0 , nc_type memtype )
```

Эти function предназначены для уровней диспетчеризации, которые не хотят реализовывать устаревшие function varm. Они возвращают NC_ENOTNC3.

Эта function делает что-либо только для файлов netcdf-3.

**Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

**Форма вызова [`NC_NOTNC3_get_varm`](../document.lm2#L68822):**

```lm2
document\netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc3.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L12) · [netcdf_dispatch.h.in:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L240) · [netcdf_dispatch.h.in:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L243)


<a id="method-capi_e4bdd0f8ad60c9ba"></a>
## `NC_NOTNC3_put_varm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Игнорируется. |
| `edges` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Игнорируется. |
| `stride` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Игнорируется. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Игнорируется. |
| `value0` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |
| `memtype` | `c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC3_put_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , const void * value0 , nc_type memtype )
```

Эта function делает что-либо только для файлов netcdf-3.

**Результат:** ::NC_ENOTNC3 Не является файлом классического format netCDF.

**Форма вызова [`NC_NOTNC3_put_varm`](../document.lm2#L68239):**

```lm2
document\netcdf\netcdf\NC_NOTNC3_put_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc3.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L35) · [netcdf_dispatch.h.in:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L246)


<a id="method-capi_c0529f17f8dc8680"></a>
## `NC_NOTNC4_def_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `size_t` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `@c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_compound ( int , size_t , const char * , nc_type * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_compound`](../document.lm2#L71123):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_compound(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L195) · [netcdf_dispatch.h.in:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L198)


<a id="method-capi_e38cdd833fbfd494"></a>
## `NC_NOTNC4_def_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `@c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_enum ( int , nc_type , const char * , nc_type * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_enum`](../document.lm2#L65121):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_enum(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L331) · [netcdf_dispatch.h.in:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L209)


<a id="method-capi_44b1de52e0b98cd2"></a>
## `NC_NOTNC4_def_grp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_grp ( int , const char * , int * )
```

Не допускается для классической модели.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_grp`](../document.lm2#L64889):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_grp(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L164) · [netcdf_dispatch.h.in:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L196)


<a id="method-capi_cbdfc65f3d5e527c"></a>
## `NC_NOTNC4_def_opaque`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `size_t` | — |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `@c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_opaque ( int , size_t , const char * , nc_type * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_opaque`](../document.lm2#L71133):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_opaque(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L295) · [netcdf_dispatch.h.in:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L213)


<a id="method-capi_f6e0e3f51e5678df"></a>
## `NC_NOTNC4_def_var_chunking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_chunking ( int , int , int , const size_t * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_var_chunking`](../document.lm2#L69623):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_chunking(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L515) · [netcdf_dispatch.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L216)


<a id="method-capi_72097f93d3f1d6c9"></a>
## `NC_NOTNC4_def_var_deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `int` | Игнорируется. |
| `arg5` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_deflate ( int , int , int , int , int )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_var_deflate`](../document.lm2#L63697):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_deflate(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L480) · [netcdf_dispatch.h.in:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L214)


<a id="method-capi_53ac984006016a4b"></a>
## `NC_NOTNC4_def_var_endian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_endian ( int , int , int )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_var_endian`](../document.lm2#L63643):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_endian(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L533) · [netcdf_dispatch.h.in:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L217)


<a id="method-capi_b7ad7bba2cd8b6f9"></a>
## `NC_NOTNC4_def_var_filter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `unsigned` | Игнорируется. |
| `arg4` | `size_t` | Игнорируется. |
| `arg5` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_filter ( int , int , unsigned int , size_t , const unsigned int * )
```

Эти function предназначены для уровней диспетчеризации, которые не реализуют расширенную модель. Они возвращают NC_ENOTNC4.

Не реализовано в некоторых таблицах диспетчеризации.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

**Форма вызова [`NC_NOTNC4_def_var_filter`](../document.lm2#L70562):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_filter(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L57) · [netcdf_dispatch.h.in:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L186) · [netcdf_dispatch.h.in:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L188)


<a id="method-capi_72b8729ee81e3a99"></a>
## `NC_NOTNC4_def_var_fletcher32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_fletcher32 ( int , int , int )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_var_fletcher32`](../document.lm2#L63652):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_fletcher32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L499) · [netcdf_dispatch.h.in:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L215)


<a id="method-capi_4c844d6239b7445c"></a>
## `NC_NOTNC4_def_var_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_var_quantize ( int , int , int , int )
```

Не реализовано в некоторых таблицах диспетчеризации.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

**Форма вызова [`NC_NOTNC4_def_var_quantize`](../document.lm2#L63678):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L22) · [netcdf_dispatch.h.in:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L232)


<a id="method-capi_52277822afabf028"></a>
## `NC_NOTNC4_def_vlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `base_typeid` | `c.nc_type` | Игнорируется. |
| `arg4` | `@c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_def_vlen ( int , const char * , nc_type base_typeid , nc_type * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_def_vlen`](../document.lm2#L64788):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_vlen(input_arg1 input_arg2 input_base_typeid input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L313) · [netcdf_dispatch.h.in:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L206)


<a id="method-capi_dd43b7680f3ed37a"></a>
## `NC_NOTNC4_get_var_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `@size_t` | Игнорируется. |
| `arg4` | `@size_t` | Игнорируется. |
| `arg5` | `@float` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_get_var_chunk_cache ( int , int , size_t * , size_t * , float * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_get_var_chunk_cache`](../document.lm2#L70428):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L461) · [netcdf_dispatch.h.in:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L219)


<a id="method-capi_e0c5f9110dca339a"></a>
## `NC_NOTNC4_get_vlen_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |
| `arg4` | `@size_t` | Игнорируется. |
| `arg5` | `@` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_get_vlen_element ( int , int , const void * , size_t * , void * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_get_vlen_element`](../document.lm2#L69485):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L423) · [netcdf_dispatch.h.in:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L208)


<a id="method-capi_3ec35f1c12418fed"></a>
## `NC_NOTNC4_inq_compound_field`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `@char` | Игнорируется. |
| `arg5` | `@size_t` | Игнорируется. |
| `arg6` | `@c.nc_type` | — |
| `arg7` | `@int` | Игнорируется. |
| `arg8` | `@int` | — |

```c
EXTERNL int NC_NOTNC4_inq_compound_field ( int , nc_type , int , char * , size_t * , nc_type * , int * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_compound_field`](../document.lm2#L65475):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_compound_field(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L253) · [netcdf_dispatch.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L203)


<a id="method-capi_ea5393407a92a016"></a>
## `NC_NOTNC4_inq_compound_fieldindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_compound_fieldindex ( int , nc_type , const char * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_compound_fieldindex`](../document.lm2#L65290):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_compound_fieldindex(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L276) · [netcdf_dispatch.h.in:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L205)


<a id="method-capi_af37fe006abf7a3c"></a>
## `NC_NOTNC4_inq_dimids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@int` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |
| `arg4` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_dimids ( int , int * , int * , int )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_dimids`](../document.lm2#L70936):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_dimids(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L675) · [netcdf_dispatch.h.in:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L228)


<a id="method-capi_297595b3a5ff39cf"></a>
## `NC_NOTNC4_inq_enum_ident`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | Игнорируется. |
| `arg4` | `@char` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_enum_ident ( int , nc_type , long long , char * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_enum_ident`](../document.lm2#L65085):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_enum_ident(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L350) · [netcdf_dispatch.h.in:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L212)


<a id="method-capi_b856df72b2e345ec"></a>
## `NC_NOTNC4_inq_enum_member`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `@char` | Игнорируется. |
| `arg5` | `@` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_enum_member ( int , nc_type , int , char * , void * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_enum_member`](../document.lm2#L65429):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_enum_member(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L367) · [netcdf_dispatch.h.in:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L211)


<a id="method-capi_05d74f994fee11ac"></a>
## `NC_NOTNC4_inq_grp_full_ncid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_grp_full_ncid ( int , const char * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_grp_full_ncid`](../document.lm2#L64898):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grp_full_ncid(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L643) · [netcdf_dispatch.h.in:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L226)


<a id="method-capi_aedc5d43267e906f"></a>
## `NC_NOTNC4_inq_grp_parent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_grp_parent ( int , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_grp_parent`](../document.lm2#L70692):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grp_parent(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L628) · [netcdf_dispatch.h.in:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L225)


<a id="method-capi_1f280f2b70f77a9d"></a>
## `NC_NOTNC4_inq_grpname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@char` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_grpname ( int , char * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_grpname`](../document.lm2#L70651):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grpname(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L597) · [netcdf_dispatch.h.in:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L223)


<a id="method-capi_f45c5427ba04ff01"></a>
## `NC_NOTNC4_inq_grpname_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@size_t` | Игнорируется. |
| `arg3` | `@char` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_grpname_full ( int , size_t * , char * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_grpname_full`](../document.lm2#L71075):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grpname_full(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L612) · [netcdf_dispatch.h.in:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L224)


<a id="method-capi_7810f125bc9826db"></a>
## `NC_NOTNC4_inq_grps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@int` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_grps ( int , int * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_grps`](../document.lm2#L70817):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grps(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L581) · [netcdf_dispatch.h.in:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L222)


<a id="method-capi_2cc33b6dc1943f53"></a>
## `NC_NOTNC4_inq_ncid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_ncid ( int , const char * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_ncid`](../document.lm2#L64907):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_ncid(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L565) · [netcdf_dispatch.h.in:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L221)


<a id="method-capi_5c41036cbd5a3589"></a>
## `NC_NOTNC4_inq_typeid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg3` | `@c.nc_type` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_typeid ( int , const char * , nc_type * )
```

Получите идентификатор type из имени.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_typeid`](../document.lm2#L64857):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_typeid(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L729) · [netcdf_dispatch.h.in:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L202)


<a id="method-capi_70f063beb029a845"></a>
## `NC_NOTNC4_inq_typeids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@int` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_typeids ( int , int * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_typeids`](../document.lm2#L70826):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_typeids(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L692) · [netcdf_dispatch.h.in:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L229)


<a id="method-capi_014567aa24d74df8"></a>
## `NC_NOTNC4_inq_user_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `@char` | Игнорируется. |
| `arg4` | `@size_t` | Игнорируется. |
| `arg5` | `@c.nc_type` | Игнорируется. |
| `arg6` | `@size_t` | Игнорируется. |
| `arg7` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_user_type ( int , nc_type , char * , size_t * , nc_type * , size_t * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_user_type`](../document.lm2#L65736):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_user_type(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L708) · [netcdf_dispatch.h.in:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L230)


<a id="method-capi_f0a90662feade137"></a>
## `NC_NOTNC4_inq_var_filter_ids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `nfilters` | `@size_t` | Игнорируется. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

**Форма вызова [`NC_NOTNC4_inq_var_filter_ids`](../document.lm2#L70395):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L75) · [netcdf_dispatch.h.in:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L190)


<a id="method-capi_7121ac3c167f796c"></a>
## `NC_NOTNC4_inq_var_filter_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `id` | `unsigned` | Игнорируется. |
| `nparams` | `@size_t` | Игнорируется. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

**Форма вызова [`NC_NOTNC4_inq_var_filter_info`](../document.lm2#L70528):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L92) · [netcdf_dispatch.h.in:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L191)


<a id="method-capi_44e006f847da6eb3"></a>
## `NC_NOTNC4_inq_var_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |
| `arg4` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_var_quantize ( int , int , int * , int * )
```

Не реализовано в некоторых таблицах диспетчеризации.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки

**Форма вызова [`NC_NOTNC4_inq_var_quantize`](../document.lm2#L70178):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L39) · [netcdf_dispatch.h.in:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L233)


<a id="method-capi_869a5ee4046bb2bc"></a>
## `NC_NOTNC4_inq_varids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `@int` | Игнорируется. |
| `arg3` | `@int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_inq_varids ( int , int * , int * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_inq_varids`](../document.lm2#L70835):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_varids(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L659) · [netcdf_dispatch.h.in:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L227)


<a id="method-capi_09aedf363e5a516b"></a>
## `NC_NOTNC4_insert_array_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `c.nc_type` | — |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `arg4` | `size_t` | — |
| `arg5` | `c.nc_type` | — |
| `arg6` | `int` | — |
| `arg7` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | — |

```c
EXTERNL int NC_NOTNC4_insert_array_compound ( int , nc_type , const char * , size_t , nc_type , int , const int * )
```

**Native result:** `int`.

**Форма вызова [`NC_NOTNC4_insert_array_compound`](../document.lm2#L65245):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_array_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_dispatch.h.in:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f5fa5bd082cc381"></a>
## `NC_NOTNC4_insert_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `size_t` | Игнорируется. |
| `arg5` | `c.nc_type` | — |

```c
EXTERNL int NC_NOTNC4_insert_compound ( int , nc_type , const char * , size_t , nc_type )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_insert_compound`](../document.lm2#L65162):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L212) · [netcdf_dispatch.h.in:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L199)


<a id="method-capi_904759afdb0b14f5"></a>
## `NC_NOTNC4_insert_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.nc_type` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_insert_enum ( int , nc_type , const char * , const void * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_insert_enum`](../document.lm2#L65202):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_enum(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L386) · [netcdf_dispatch.h.in:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L210)


<a id="method-capi_75c2c788e1ed3430"></a>
## `NC_NOTNC4_put_vlen_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `@` | Игнорируется. |
| `arg4` | `size_t` | Игнорируется. |
| `arg5` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_put_vlen_element ( int , int , void * , size_t , const void * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не файл netCDF-4 .

**Форма вызова [`NC_NOTNC4_put_vlen_element`](../document.lm2#L69793):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L404) · [netcdf_dispatch.h.in:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L207)


<a id="method-capi_480f0ae1e09540e4"></a>
## `NC_NOTNC4_rename_grp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_rename_grp ( int , const char * )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_rename_grp`](../document.lm2#L64660):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_rename_grp(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L180) · [netcdf_dispatch.h.in:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L197)


<a id="method-capi_653cf386f607aa5f"></a>
## `NC_NOTNC4_set_var_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `size_t` | Игнорируется. |
| `arg4` | `size_t` | Игнорируется. |
| `arg5` | `float` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_set_var_chunk_cache ( int , int , size_t , size_t , float )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_set_var_chunk_cache`](../document.lm2#L70473):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_set_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L442) · [netcdf_dispatch.h.in:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L218)


<a id="method-capi_1239948be6926fa9"></a>
## `NC_NOTNC4_var_par_access`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |

```c
EXTERNL int NC_NOTNC4_var_par_access ( int , int , int )
```

Не реализовано для таблицы отправки.

**Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

**Форма вызова [`NC_NOTNC4_var_par_access`](../document.lm2#L63661):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_var_par_access(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dnotnc4.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L549) · [netcdf_dispatch.h.in:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L220)


<a id="method-capi_9d3ee5b5091df00f"></a>
## `NC_RO__enddef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `h_minfree` | `size_t` | Игнорируется. |
| `v_align` | `size_t` | Игнорируется. |
| `v_minfree` | `size_t` | Игнорируется. |
| `r_align` | `size_t` | Игнорируется. |

```c
EXTERNL int NC_RO__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO__enddef`](../document.lm2#L71195):**

```lm2
document\netcdf\netcdf\NC_RO__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L204) · [netcdf_dispatch.h.in:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L167)


<a id="method-capi_76348b0f03daed75"></a>
## `NC_RO_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `cmode` | `int` | Игнорируется. |
| `initialsz` | `size_t` | Игнорируется. |
| `basepe` | `int` | Игнорируется. |
| `chunksizehintp` | `@size_t` | Игнорируется. |
| `parameters` | `@` | Игнорируется. |
| `arg7` | `c.lmx_scientific_formats_netcdf_readonly_NC_Dispatch_f0d99e906e` | Игнорируется. |
| `arg8` | `int` | Игнорируется. |

```c
EXTERNL int NC_RO_create ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , void * parameters , const NC_Dispatch * , int )
```

Уровни диспетчеризации, доступные read-only, могут использовать эти function для возврата NC_EPERM при всех попытках изменить файл.

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Невозможно создавать файлы.

**Форма вызова [`NC_RO_create`](../document.lm2#L64409):**

```lm2
document\netcdf\netcdf\NC_RO_create(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_parameters input_arg7 input_arg8)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L237) · [netcdf_dispatch.h.in:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L161) · [netcdf_dispatch.h.in:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L163)


<a id="method-capi_9447a924fe72ca1d"></a>
## `NC_RO_def_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `len` | `size_t` | Игнорируется. |
| `idp` | `@int` | Игнорируется. |

```c
EXTERNL int NC_RO_def_dim ( int ncid , const char * name , size_t len , int * idp )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_def_dim`](../document.lm2#L65022):**

```lm2
document\netcdf\netcdf\NC_RO_def_dim(input_ncid input_name input_len input_idp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L67) · [netcdf_dispatch.h.in:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L182)


<a id="method-capi_a9ce9e32baddc26f"></a>
## `NC_RO_def_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `xtype` | `c.nc_type` | Игнорируется. |
| `ndims` | `int` | Игнорируется. |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Игнорируется. |
| `varidp` | `@int` | Игнорируется. |

```c
EXTERNL int NC_RO_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_def_var`](../document.lm2#L64748):**

```lm2
document\netcdf\netcdf\NC_RO_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L100) · [netcdf_dispatch.h.in:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L176)


<a id="method-capi_349173e1120e5b38"></a>
## `NC_RO_def_var_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Игнорируется. |
| `arg2` | `int` | Игнорируется. |
| `arg3` | `int` | Игнорируется. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |

```c
EXTERNL int NC_RO_def_var_fill ( int , int , int , const void * )
```

Доступ к классической модели запрещен.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_def_var_fill`](../document.lm2#L69672):**

```lm2
document\netcdf\netcdf\NC_RO_def_var_fill(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L121) · [netcdf_dispatch.h.in:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L170)


<a id="method-capi_5e6c2d94647a7e11"></a>
## `NC_RO_del_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |

```c
EXTERNL int NC_RO_del_att ( int ncid , int varid , const char * )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_del_att`](../document.lm2#L66499):**

```lm2
document\netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L30) · [netcdf_dispatch.h.in:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L173)


<a id="method-capi_959176b3a72a5430"></a>
## `NC_RO_put_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `datatype` | `c.nc_type` | Игнорируется. |
| `len` | `size_t` | Игнорируется. |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Игнорируется. |
| `arg7` | `c.nc_type` | — |

```c
EXTERNL int NC_RO_put_att ( int ncid , int varid , const char * name , nc_type datatype , size_t len , const void * value , nc_type )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_put_att`](../document.lm2#L66424):**

```lm2
document\netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L46) · [netcdf_dispatch.h.in:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L174)


<a id="method-capi_2a9b435e0f2014c0"></a>
## `NC_RO_put_vara`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `varid` | `int` | — |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | — |
| `count` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | — |
| `arg6` | `c.nc_type` | — |

```c
EXTERNL int NC_RO_put_vara ( int ncid , int varid , const size_t * start , const size_t * count , const void * value , nc_type )
```

**Native result:** `int`.

**Форма вызова [`NC_RO_put_vara`](../document.lm2#L68882):**

```lm2
document\netcdf\netcdf\NC_RO_put_vara(input_ncid input_varid input_start input_count input_value input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_dispatch.h.in:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a52372ebf3f8af0"></a>
## `NC_RO_redef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |

```c
EXTERNL int NC_RO_redef ( int ncid )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_redef`](../document.lm2#L63721):**

```lm2
document\netcdf\netcdf\NC_RO_redef(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L190) · [netcdf_dispatch.h.in:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L166)


<a id="method-capi_4e6bf0e50a261b9a"></a>
## `NC_RO_rename_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `varid` | `int` | Игнорируется. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |

```c
EXTERNL int NC_RO_rename_att ( int ncid , int varid , const char * name , const char * newname )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_rename_att`](../document.lm2#L65889):**

```lm2
document\netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L13) · [netcdf_dispatch.h.in:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L171)


<a id="method-capi_507b30d7d43f08ce"></a>
## `NC_RO_rename_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |
| `dimid` | `int` | Игнорируется. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Игнорируется. |

```c
EXTERNL int NC_RO_rename_dim ( int ncid , int dimid , const char * name )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_rename_dim`](../document.lm2#L66463):**

```lm2
document\netcdf\netcdf\NC_RO_rename_dim(input_ncid input_dimid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L84) · [netcdf_dispatch.h.in:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L183)


<a id="method-capi_7eb0ebe92b787783"></a>
## `NC_RO_rename_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Новое имя переменной. |

```c
EXTERNL int NC_RO_rename_var ( int ncid , int varid , const char * name )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_rename_var`](../document.lm2#L66514):**

```lm2
document\netcdf\netcdf\NC_RO_rename_var(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L138) · [netcdf_dispatch.h.in:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L178)


<a id="method-capi_358e8a32148ae5e7"></a>
## `NC_RO_set_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл и группа ID. |
| `fillmode` | `int` | Файловый режим. |
| `old_modep` | `@int` | pointer, который переходит в старый режим. Игнорируется, если NULL. |

```c
EXTERNL int NC_RO_set_fill ( int ncid , int fillmode , int * old_modep )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_set_fill`](../document.lm2#L70029):**

```lm2
document\netcdf\netcdf\NC_RO_set_fill(input_ncid input_fillmode input_old_modep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L174) · [netcdf_dispatch.h.in:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L184)


<a id="method-capi_887618405f44f786"></a>
## `NC_RO_sync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Игнорируется. |

```c
EXTERNL int NC_RO_sync ( int ncid )
```

Запрещен доступ read-only.

**Результат:** ::NC_EPERM Не разрешено.

**Форма вызова [`NC_RO_sync`](../document.lm2#L63728):**

```lm2
document\netcdf\netcdf\NC_RO_sync(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dreadonly.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L223) · [netcdf_dispatch.h.in:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L169)


<a id="method-capi_3f15c36ca4a938b3"></a>
## `nc__create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла нового dataset netCDF. |
| `cmode` | `int` | flag режима создания, такой же, как в nc_create(). |
| `initialsz` | `size_t` | В некоторых системах, а также при использовании пользовательских уровней ввода-вывода может быть полезно установить размер выходного файла во время создания. Этот parameter устанавливает начальный размер файла во время создания. Это применимо только к классическим файлам CDF-1, 2,  и 5.  Специальное значение NC_SIZEHINT_DEFAULT (то есть значение 0) позволяет библиотеке netcdf выбрать подходящий начальный размер. |
| `chunksizehintp` | `@size_t` | pointer на подсказку о размере фрагмента, которая управляет соотношением пространства и времени, memory, выделяемой в библиотеке netcdf, в зависимости от количества системных вызовов. Из-за внутренних требований значение может быть установлено не совсем так, как запрошено. Выбранное фактическое значение возвращается по ссылке. Использование pointer NULL или наличие pointer на значение NC_SIZEHINT_DEFAULT приводит к тому, что библиотека выбирает значение по умолчанию. То, как система выбирает значение по умолчанию, зависит от системы. Во многих системах "preferred I/O block size" доступен из системного вызова stat(), member struct stat st_blksize. Если это доступно, оно используется. В противном случае используется двойной размер страницы системы. Из-за отсутствия вызова для определения размера страницы системы мы просто устанавливаем размер буфера по умолчанию равным 8192. Размер буфера — это свойство данного открытого descriptor netcdf ncid, а не постоянное свойство dataset netcdf. Это относится только к классическим файлам. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc__create ( const char * path , int cmode , size_t initialsz , size_t * chunksizehintp , int * ncidp )
```

Создайте файл netCDF с некоторыми дополнительными parameter, управляющими классическим кэшированием файлов.

Как и nc_create(), эта function создает файл netCDF.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOMEM Недостаточно memory в системе.
::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).
::NC_EDISKLESS, если при создании файла в memory произошла ошибка.

<h1>Примеры</h1>

В этом примере мы создаем dataset netCDF с именем foo_large.nc; мы хотим, чтобы dataset создавался в текущем каталоге только в том случае, если dataset с таким именем еще не существует. Мы также указываем размер буфера и начальный размер файла.

Примечание. Эта function использует те же коды возврата, что и function nc_create().

**Пример из документации:**

```c
 #include <netcdf.h>
 ...
 int status = NC_NOERR;
 int ncid;
 int intialsz = 2048;
 int *bufrsize;
 ...
bufrsize = 1024;
 status = nc__create("foo.nc", NC_NOCLOBBER, initialsz, bufrsize, &ncid);
 if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc__create`](../document.lm2#L64468):**

```lm2
document\netcdf\netcdf\nc__create(input_path input_cmode input_initialsz input_chunksizehintp input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L433) · [netcdf.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L649)


<a id="method-capi_eaf33541d77a35cb"></a>
## `nc__create_mp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла. |
| `cmode` | `int` | Создать режим. |
| `initialsz` | `size_t` | Начальный размер области метаданных для классических файлов, игнорируется для других файлов. |
| `basepe` | `int` | Устаревший parameter со времен Cray. |
| `chunksizehintp` | `@size_t` | pointer на подсказку о размере фрагмента. Это относится только к классическим файлам. |
| `ncidp` | `@int` | pointer, который получает ncid. |

```c
EXTERNL int nc__create_mp ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , int * ncidp )
```

Следующие function были написаны для поддержки старых систем Cray. Современные системы HPC больше не используют эти function, а вместо этого используют function nc_open_par()/nc_create_par() . Эти function сохранены для обеспечения обратной совместимости. Эти function работают так, как заявлено, но вы можете использовать только "processor element" 0..

Создайте файл со специальными (устаревшими) настройками Cray.

**Результат:** ::NC_NOERR Нет ошибок.

устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости. Вместо этого используйте nc_create().

**Форма вызова [`nc__create_mp`](../document.lm2#L64433):**

```lm2
document\netcdf\netcdf\nc__create_mp(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L553) · [netcdf.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1963) · [netcdf.h:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1973)


<a id="method-capi_6c066dc0d275b99a"></a>
## `nc__enddef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `h_minfree` | `size_t` | Устанавливает контактную площадку в конце раздела "header". |
| `v_align` | `size_t` | Управляет alignment начала раздела данных для переменных фиксированного размера. |
| `v_minfree` | `size_t` | Устанавливает отступ в конце раздела данных для переменных фиксированного размера. |
| `r_align` | `size_t` | Управляет alignment начала раздела данных для переменных, имеющих неограниченную размерность (переменные record). |

```c
EXTERNL int nc__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )
```

Это когда-нибудь используется? Преобразование в форму parameter

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный ncid.

**Пример из документации:**

```c
    nc_enddef(ncid);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Пример из документации:**

```c
    nc__enddef(ncid, 0, 4, 0, 4);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc__enddef`](../document.lm2#L71207):**

```lm2
document\netcdf\netcdf\nc__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1066) · [netcdf.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1051) · [netcdf.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1053)


<a id="method-capi_99ad0d15b4ed6f15"></a>
## `nc__open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла для dataset netCDF, который нужно открыть. Если поддержка DAP включена, путь может быть OPeNDAP URL, а не путем к файлу. |
| `mode` | `int` | flag открытого режима может включать NC_WRITE (для доступа для чтения/записи) и NC_SHARE, как в nc_open(). |
| `chunksizehintp` | `@size_t` | Подсказка по размеру классической библиотеки. Применяется только к классическим файлам. Дополнительную информацию см. ниже. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID .  <h1>parameter chunksizehintp</h1>  argument, на который ссылается bufrsizehintp, управляет соотношением пространства и времени, memory, выделяемой в библиотеке netcdf, в зависимости от количества системных вызовов.  Из-за внутренних требований значение может быть установлено не совсем так, как запрошено. Выбранное фактическое значение возвращается по ссылке.  Использование pointer NULL или наличие pointer на значение NC_SIZEHINT_DEFAULT приводит к тому, что библиотека выбирает значение по умолчанию. То, как система выбирает значение по умолчанию, зависит от системы. Во многих системах "preferred I/O block size" доступен из системного вызова stat(), member struct stat st_blksize. Если это доступно, оно используется. В противном случае используется двойной размер страницы системы.  Из-за отсутствия вызова для определения размера страницы системы мы просто устанавливаем размер буфера по умолчанию равным 8192.  Размер буфера — это свойство данного открытого descriptor netcdf ncid, а не постоянное свойство dataset netcdf. |

```c
EXTERNL int nc__open ( const char * path , int mode , size_t * chunksizehintp , int * ncidp )
```

**Результат:** ::NC_NOERR Нет ошибок.

::NC_ENOMEM Недостаточно memory.

::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.)

::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

**Форма вызова [`nc__open`](../document.lm2#L64383):**

```lm2
document\netcdf\netcdf\nc__open(input_path input_mode input_chunksizehintp input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L699) · [netcdf.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L656)


<a id="method-capi_362da34bf8e407c2"></a>
## `nc__open_mp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла нового dataset netCDF. |
| `mode` | `int` | Открытый режим. |
| `basepe` | `int` | Устаревший parameter со времен Cray. |
| `chunksizehintp` | `@size_t` | pointer на подсказку о размере фрагмента. Это относится только к классическим файлам. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc__open_mp ( const char * path , int mode , int basepe , size_t * chunksizehintp , int * ncidp )
```

Откройте файл netCDF с дополнительными parameter для Cray.

**Результат:** ::NC_NOERR

устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости. Вместо этого используйте nc_open().

**Форма вызова [`nc__open_mp`](../document.lm2#L64182):**

```lm2
document\netcdf\netcdf\nc__open_mp(input_path input_mode input_basepe input_chunksizehintp input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L885) · [netcdf.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1977)


<a id="method-capi_ec7e4b862b136104"></a>
## `nc_abort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |

```c
EXTERNL int nc_abort ( int ncid )
```

**Результат:** ::NC_NOERR Нет ошибок.

<h1>Пример</h1>

Вот пример использования nc_abort для отказа от переопределения dataset с именем foo.nc:

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int ncid, status, latid;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_redef(ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_def_dim(ncid, "lat", 18L, &latid);
    if (status != NC_NOERR) {
    handle_error(status);
    status = nc_abort(ncid);
    if (status != NC_NOERR) handle_error(status);
    }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_abort`](../document.lm2#L63735):**

```lm2
document\netcdf\netcdf\nc_abort(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1233) · [netcdf.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1063)


<a id="method-capi_3f0e83a88e0a1a8b"></a>
## `nc_advise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cdf_routine_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `err` | `int` | error code |
| `fmt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Pointer на char array, содержащий format string. |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
EXTERNL void nc_advise ( const char * cdf_routine_name , int err , const char * fmt , ... )
```

**Native result:** `void`.

**Форма вызова `nc_advise`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [netcdf.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2032) · [dv2i.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L461) · [dv2i.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L462)


<a id="method-capi_f1bbc81e42c605ea"></a>
## `nc_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |

```c
EXTERNL int nc_close ( int ncid )
```

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный идентификатор.

::NC_EBADGRPID ncid не содержал идентификатор корневой группы этого файла. (только NetCDF-4).

<h1>Пример</h1>

Вот пример использования nc_close для завершения определения нового dataset netCDF с именем foo.nc и выпуска его netCDF ID:.

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...   create dimensions, variables, attributes

    status = nc_close(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_close`](../document.lm2#L63743):**

```lm2
document\netcdf\netcdf\nc_close(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1289) · [netcdf.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1066)


<a id="method-capi_d08bc35e06f48d4e"></a>
## `nc_close_memio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `info` | `@c.NC_memio` | pointer на object NC_memio, в который будут возвращены окончательный допустимый размер memory и memory. |

```c
EXTERNL int nc_close_memio ( int ncid , NC_memio * info )
```

Закройте файл memory и верните окончательное состояние memory.

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный идентификатор.

::NC_ENOMEM Недостаточно memory.

::NC_EDISKLESS, если файл не был создан как файл в memory.

::NC_EBADGRPID ncid не содержал идентификатор корневой группы этого файла. (только NetCDF-4).

<h1>Пример</h1>

Вот пример использования nc_close_mem для завершения определения нового dataset netCDF с именем foo.nc, возврата последней memory и освобождения ее netCDF ID:.

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    NC_memio finalmem;
    size_t initialsize = 65000;
    ...
    status = nc_create_mem("foo.nc", NC_NOCLOBBER, initialsize, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...   create dimensions, variables, attributes
    status = nc_close_memio(ncid,&finalmem);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_close_memio`](../document.lm2#L70637):**

```lm2
document\netcdf\netcdf\nc_close_memio(input_ncid input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1346) · [netcdf_mem.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L43) · [netcdf_mem.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L44)


<a id="method-capi_432dc4b2bdbb89f9"></a>
## `nc_copy_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid_in` | `int` | Файл ID для копирования. |
| `varid_in` | `int` | Переменная ID для копирования. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута для копирования. |
| `ncid_out` | `int` | Файл ID, в который нужно скопировать. |
| `varid_out` | `int` | Переменная ID, в которую необходимо скопировать. |

```c
EXTERNL int nc_copy_att ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )
```

Скопируйте атрибут из одного открытого файла в другой.

Особая задача программирования: эта function должна работать, даже если один из других файлов является файлом netcdf версии 1.0 (т. е. не HDF5). Поэтому используйте только function netcdf api верхнего уровня.

Из документации netcdf-3: Выходной dataset netCDF должен находиться в режиме определения, если копируемый атрибут еще не существует для целевой переменной или если это приведет к увеличению существующего целевого атрибута.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_copy_att`](../document.lm2#L66588):**

```lm2
document\netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcopy.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L565) · [netcdf.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1135)


<a id="method-capi_478c57de784adbac"></a>
## `nc_copy_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | корневой идентификатор |
| `xtypeid` | `c.nc_type` | type идентификатора |
| `memory` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | ptr в memory верхнего уровня для копирования |
| `count` | `size_t` | количество instance type в блоке memory |
| `copy` | `@` | пространство верхнего уровня, в которое можно скопировать instance |

```c
EXTERNL int nc_copy_data ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * copy )
```

Копировать вектор instance произвольного type. Это рекурсивно обходит instance верхнего уровня для копирования любых вложенных данных, таких как vlen, string и т. д.

Предполагается, что ему передан pointer для подсчета instance xtype.
предупреждение: nc_copy_data не копирует memory верхнего уровня, но предполагает, что был передан блок подходящего размера. Однако nc_copy_data_all выделяет копию memory верхнего уровня.

Должно работать для любого format netcdf.

**Результат:** error code

**Форма вызова [`nc_copy_data`](../document.lm2#L65329):**

```lm2
document\netcdf\netcdf\nc_copy_data(input_ncid input_xtypeid input_memory input_count input_copy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dinstance.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L157) · [netcdf.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1883) · [netcdf.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1896)


<a id="method-capi_80febe0712c8e96a"></a>
## `nc_copy_data_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | корневой идентификатор |
| `xtypeid` | `c.nc_type` | type идентификатора |
| `memory` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | ptr в memory верхнего уровня для копирования |
| `count` | `size_t` | количество instance type в блоке memory |
| `copyp` | `@@` | pointer, в котором сохраняется выделенное пространство верхнего уровня. |

```c
EXTERNL int nc_copy_data_all ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * * copyp )
```

**Результат:** error code

**Форма вызова [`nc_copy_data_all`](../document.lm2#L65348):**

```lm2
document\netcdf\netcdf\nc_copy_data_all(input_ncid input_xtypeid input_memory input_count input_copyp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dinstance.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L211) · [netcdf.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1897)


<a id="method-capi_d82a0b4864b355a5"></a>
## `nc_copy_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid_in` | `int` | Файл ID для копирования. |
| `varid` | `int` | Переменная ID для копирования. |
| `ncid_out` | `int` | Файл ID, в который нужно скопировать. |

```c
EXTERNL int nc_copy_var ( int ncid_in , int varid , int ncid_out )
```

Это скопирует переменную, которая представляет собой array примитивного type, и ее атрибуты из одного файла в другой, при условии, что измерения в выходном файле уже определены и имеют одинаковые dimension IDs и длину. Однако это не работает для копирования переменных netCDF-4  строкового type или пользовательского type.

Эта function работает, даже если файлы имеют разные format (например, один netcdf classic, другой netcdf-4).

Если вы копируете в файл классической модели из файла netcdf-4, вы должны копировать переменную одного из шести type классической модели, и аналогично для атрибутов.

Для больших файлов netCDF-3  это может быть очень неэффективным способом копирования данных из одного файла в другой, поскольку добавление новой переменной в целевой файл может потребовать больше места в заголовке и, таким образом, привести к перемещению данных для других переменных в целевом файле. Это не проблема для файлов netCDF-4 , которые поддерживают эффективное добавление переменных без перемещения данных для других переменных.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_copy_var`](../document.lm2#L63833):**

```lm2
document\netcdf\netcdf\nc_copy_var(input_ncid_in input_varid input_ncid_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcopy.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L253) · [netcdf.h:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1271)


<a id="method-capi_1e904b975530482c"></a>
## `nc_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла нового dataset netCDF. |
| `cmode` | `int` | flag режима создания. Доступны следующие flag: NC_CLOBBER (перезаписать существующий файл), NC_NOCLOBBER (не перезаписывать существующий файл), NC_SHARE (ограничить кэширование записи — только файлы netcdf classic), NC_64BIT_OFFSET (создать файл 64-битового offset), NC_64BIT_DATA (псевдоним NC_CDF5) (создать файл CDF-5 ), NC_NETCDF4 (создать файл netCDF-4/HDF5 ), NC_CLASSIC_MODEL (применить классический режим netCDF для файлов netCDF-4/HDF5 ), NC_DISKLESS (сохранить данные в memory) и NC_PERSIST (принудительно NC_DISKLESS данные из memory в файл), NC_MMAP (используйте MMAP для NC_DISKLESS вместо NC_INMEMORY — устарело). Смотрите обсуждение ниже. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID .  <h2>flag cmode</h2>  flag cmode используется для управления type создаваемого файла и некоторыми аспектами его использования.  Установка NC_NOCLOBBER означает, что вы не хотите затирать (перезаписывать) существующий dataset; ошибка (NC_EEXIST) возвращается, если указанный dataset уже существует.  flag NC_SHARE подходит, когда один процесс может записывать dataset, а один или несколько других процессов одновременно читают dataset; это означает, что доступ к dataset не буферизуется и кэширование ограничено. Поскольку схема буферизации оптимизирована для последовательного доступа, программы, которые не обращаются к данным последовательно, могут увидеть некоторое повышение производительности, установив flag NC_SHARE. Этот flag игнорируется для файлов netCDF-4 .  Установка NC_64BIT_OFFSET приводит к тому, что netCDF создает файл format битового offset 64 вместо файла классического format netCDF. format битового offset 64 накладывает гораздо меньше ограничений на очень большие файлы данных (т. е. файлы данных 2 GB) . См. раздел «Поддержка больших файлов»).  Установка NC_64BIT_DATA (псевдоним NC_CDF5) приводит к тому, что netCDF создает format файла CDF-5 , который поддерживает большие файлы (т. е. более 2 ГБ) и большие переменные (более 2 Б элементов array). См. раздел Поддержка больших файлов.  Нулевое значение (определенное для удобства как NC_CLOBBER) определяет поведение по умолчанию: перезаписать любой существующий dataset с тем же именем файла и доступом к buffer и cache для повышения эффективности. dataset будет в классическом format netCDF. См. Ограничения классического format NetCDF.  Установка NC_NETCDF4 приводит к тому, что netCDF создает файл HDF5/NetCDF-4.  Установка NC_CLASSIC_MODEL приводит к тому, что netCDF применяет классическую модель данных в этом файле. (Это действует только для файлов netCDF-4/HDF5 , поскольку файлы CDF-1, 2  и 5 всегда используют классическую модель.) используемый с NC_NETCDF4, этот flag гарантирует, что результирующий файл netCDF-4/HDF5  никогда не будет содержать никаких новых конструкций из расширенной модели данных. То есть он не может содержать группы, определяемые пользователем type, несколько неограниченных измерений или новые atomic type. Преимущество этого ограничения в том, что такие файлы гарантированно будут работать с существующим программным обеспечением netCDF.  Установка NC_DISKLESS приводит к тому, что netCDF создает файл только в memory и при необходимости записывает окончательное содержимое в файл на диске с соответствующим именем. Это позволяет использовать файлы, не имеющие долгосрочной цели. Работа с существующим файлом в memory также может быть быстрее. Решение о том, следует ли сохранять содержимое memory "persist" в файл диска, подробно описано в файле docs/inmemory.md, который является окончательным.  По умолчанию закрытие бездискового заполнения приведет к потере его содержимого.  Если NC_DISKLESS будет использоваться для создания большого классического файла, следует использовать nc__create и указать достаточно большое значение parameter Initialsz, чтобы избежать большого количества расширений пространства в memory для файла.  Этот flag применяется к файлам в классическом format и к файлам в расширенном format (netcdf-4).  Обратите внимание, что nc_create(path,cmode,ncidp) эквивалентен вызову nc__create(path,cmode,NC_SIZEHINT_DEFAULT,NULL,ncidp). |

```c
EXTERNL int nc_create ( const char * path , int cmode , int * ncidp )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EEXIST Указание имени существующего файла, а также указание NC_NOCLOBBER.
::NC_EPERM Попытка создать файл netCDF в каталоге, в котором у вас нет разрешения на создание файлов.
::NC_ENOMEM Недостаточно memory в системе.
::NC_ENFILE Открыто слишком много файлов.
::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).
::NC_EDISKLESS, если при создании файла в memory произошла ошибка.

Примечание. При создании файла netCDF-4 file HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

<h1>Примеры</h1>

В этом примере мы создаем dataset netCDF с именем foo.nc; мы хотим, чтобы dataset создавался в текущем каталоге только в том случае, если dataset с таким именем еще не существует:

В этом примере мы создаем dataset netCDF с именем foo_large.nc. Он будет иметь format битового offset 64.

В этом примере мы создаем dataset netCDF с именем foo_HDF5.nc. Он будет в format HDF5.

В этом примере мы создаем dataset netCDF с именем foo_HDF5_classic.nc. Он будет в format HDF5, но не позволит использовать какие-либо расширенные функции netCDF-4 . То есть он будет соответствовать классической модели данных netCDF-3 .

В этом примере мы создаем в memory классический dataset netCDF с именем diskless.nc, содержимое которого будет потеряно при вызове nc_close().

В этом примере мы создаем в memory классический dataset netCDF с именем diskless.nc и указываем, что он должен быть постоянным в файле с именем diskless.nc при вызове nc_close().

Вариант nc_create(), nc__create() ( (обратите внимание на подчеркивание double) позволяет пользователям указывать два parameter настройки для создаваемого файла.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
     int status = NC_NOERR;
     int ncid;
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
     int status = NC_NOERR;
     int ncid;
     ...
     status = nc_create("foo_large.nc", NC_NOCLOBBER|NC_64BIT_OFFSET, &ncid);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_create`](../document.lm2#L64306):**

```lm2
document\netcdf\netcdf\nc_create(input_path input_cmode input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L234) · [netcdf.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L653)


<a id="method-capi_8a6d7bbdb15dd32f"></a>
## `nc_create_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Должно быть ненулевым, но в противном случае используется только для установки имени dataset. |
| `mode` | `int` | flag режима; Обратите внимание, что эта процедура использует ограниченный набор flag, поскольку она принудительно устанавливает NC_INMEMORY. |
| `initialsize` | `size_t` | (рекомендательный) размер, выделяемый для создаваемого файла |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc_create_mem ( const char * path , int mode , size_t initialsize , int * ncidp )
```

**Результат:** ::NC_NOERR Нет ошибок.

::NC_ENOMEM Недостаточно memory.

::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

<h1>Examples</h1>

В этом примере мы используем nc_create_mem() для создания классического dataset netCDF с именем foo.nc. Начальный размер установлен 4096.

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    int mode = 0;
    size_t initialsize = 4096;
    ...
    status = nc_create_mem("foo.nc", mode, initialsize, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_create_mem`](../document.lm2#L64512):**

```lm2
document\netcdf\netcdf\nc_create_mem(input_path input_mode input_initialsize input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L507) · [netcdf_mem.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L36)


<a id="method-capi_1308e124b309749a"></a>
## `nc_create_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла нового dataset netCDF. |
| `cmode` | `int` | flag режима создания. Доступны следующие flag: NC_CLOBBER (перезаписать существующий файл), NC_NOCLOBBER (не перезаписывать существующий файл), NC_NETCDF4 (создать файл netCDF-4/HDF5 ), NC_CLASSIC_MODEL (применить классический режим netCDF для файлов netCDF-4/HDF5 ), NC_64BIT_OFFSET (создать CDF-2 file), NC_64BIT_DATA (создать CDF-5 file). |
| `comm` | `c.MPI_Comm` | коммуникатор MPI, определяющий процессы, участвующие в параллельном вводе-выводе в этот файл. |
| `info` | `c.MPI_Info` | Информационный object MPI, содержащий подсказки ввода-вывода, или MPI_INFO_NULL. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc_create_par ( const char * path , int cmode , MPI_Comm comm , MPI_Info info , int * ncidp )
```

Создайте файл и включите параллельный ввод-вывод.

Создайте файл netCDF для параллельного ввода-вывода.

Эта function создает новый файл netCDF для параллельного доступа к вводу-выводу.

Доступ к параллельному вводу-выводу доступен только в сборках библиотек, поддерживающих параллельный ввод-вывод. Для поддержки параллельного ввода-вывода netCDF должен быть собран с netCDF-4 enabled (настройте параметры --enable-netcdf-4 и --enable-parallel4) и с библиотекой HDF5, поддерживающей параллельный ввод-вывод, или с поддержкой библиотеки PnetCDF через параметр --enable-pnetcdf.
Эта function является коллективной, т.е. должна вызываться всеми процессами MPI, определенными в коммуникаторе MPI, argument comm. Кроме того, значения argument этой function должны быть одинаковыми для всех процессов MPI.

См. nc_create() для более полного обсуждения создания файлов.

nc_create_par_example Пример

В этом примере из nc_test4/tst_parallel.c создается файл для параллельного ввода-вывода.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
::NC_EPERM: попытка создать файл netCDF в каталоге, где у вас нет разрешения на создание файлов.
:: Библиотека NC_ENOTBUILT не была собрана с помощью NETCDF4 или PnetCDF.
::NC_EEXIST Указание имени существующего файла, а также указание NC_NOCLOBBER.
::NC_EINVAL Недопустимые входные parameter.
::NC_ENOMEM Недостаточно memory в системе.
::NC_EHDFERR HDF5 error (только файлы netCDF-4 ).
::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).

Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

**Пример из документации:**

```c
    int mpi_size, mpi_rank;
    MPI_Comm comm = MPI_COMM_WORLD;
    MPI_Info info = MPI_INFO_NULL;
    int ncid, v1id, dimids[NDIMS];
    char file_name[NC_MAX_NAME + 1];

    MPI_Init(&argc,&argv);
    MPI_Comm_size(MPI_COMM_WORLD, &mpi_size);
    MPI_Comm_rank(MPI_COMM_WORLD, &mpi_rank);

    snprintf(file_name, sizeof(file_name), "%s/%s", TEMP_LARGE, FILE);
    if ((res = nc_create_par(file_name, NC_NETCDF4, comm, info, &ncid))) ERR;

    if (nc_def_dim(ncid, "d1", DIMSIZE, dimids)) ERR;
    if (nc_def_dim(ncid, "d2", DIMSIZE, &dimids[1])) ERR;
    if (nc_def_dim(ncid, "d3", NUM_SLABS, &dimids[2])) ERR;

    if ((res = nc_def_var(ncid, "v1", NC_INT, NDIMS, dimids, &v1id))) ERR;

        ... use collective I/O
    err = nc_var_par_access(ncid, v1id, NC_COLLECTIVE); ERR

    if ((res = nc_enddef(ncid))) ERR;

    ...

    if ((res = nc_close(ncid))) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_create_par`](../document.lm2#L64136):**

```lm2
document\netcdf\netcdf\nc_create_par(input_path input_cmode input_comm input_info input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dparallel.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L14) · [netcdf_par.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L34) · [netcdf_par.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L36)


<a id="method-capi_3b49cefdf0a58c00"></a>
## `nc_create_par_fortran`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла нового dataset netCDF. |
| `cmode` | `int` | flag режима создания. Доступны следующие flag: NC_CLOBBER (перезаписать существующий файл), NC_NOCLOBBER (не перезаписывать существующий файл), NC_NETCDF4 (создать файл netCDF-4/HDF5 ), NC_CLASSIC_MODEL (применить классический режим netCDF для файлов netCDF-4/HDF5 ), NC_64BIT_OFFSET (создать CDF-2 file) NC_64BIT_DATA (создать CDF-5 file) |
| `comm` | `int` | коммуникатор MPI, определяющий процессы, участвующие в параллельном вводе-выводе в этот файл. |
| `info` | `int` | Информационный object MPI, содержащий подсказки ввода-вывода, или MPI_INFO_NULL. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc_create_par_fortran ( const char * path , int cmode , int comm , int info , int * ncidp )
```

Создайте файл netCDF для параллельного доступа из Fortran API.

Эта function вызывает nc_create_par() после преобразования связи и информации MPI из Фортрана в C, если это необходимо.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
::NC_EPERM: попытка создать файл netCDF в каталоге, где у вас нет разрешения на создание файлов.
::NC_EINVAL Неверные входные parameter.
::NC_ENOMEM Недостаточно memory в системе.
::NC_ENOTNC Не удалось определить двоичный format.
::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).

**Форма вызова [`nc_create_par_fortran`](../document.lm2#L64209):**

```lm2
document\netcdf\netcdf\nc_create_par_fortran(input_path input_cmode input_comm input_info input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dparallel.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L399) · [netcdf_par.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L50)


<a id="method-capi_fb1b34b00856f485"></a>
## `nc_def_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `size` | `size_t` | Размер составного type в byte. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` созданного type. |
| `typeidp` | `@c.nc_type` | Сюда копируется type ID нового type. |

```c
EXTERNL int nc_def_compound ( int ncid , size_t size , const char * name , nc_type * typeidp )
```

Создайте составной type.

nc_def_compound_example Пример

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_ESTRICTNC3 Попытка операции netCDF-4  с файлом netCDF-3 .
::NC_ENOTNC4 Этот файл был создан со строгим flag netcdf-3, поэтому операции netcdf-4 не разрешены. (см. nc_open).
::NC_EHDFERR . Уровень HDF5 сообщил об ошибке.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Пример из документации:**

```c
struct s1
{
int i1;
int i2;
};
struct s1 data[DIM_LEN], data_in[DIM_LEN];

if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
if (nc_def_compound(ncid, sizeof(struct s1), SVC_REC, &typeid)) ERR;
if (nc_insert_compound(ncid, typeid, BATTLES_WITH_KLINGONS,
HOFFSET(struct s1, i1), NC_INT)) ERR;
if (nc_insert_compound(ncid, typeid, DATES_WITH_ALIENS,
HOFFSET(struct s1, i2), NC_INT)) ERR;
if (nc_def_dim(ncid, STARDATE, DIM_LEN, &dimid)) ERR;
if (nc_def_var(ncid, SERVICE_RECORD, typeid, 1, dimids, &varid)) ERR;
if (nc_put_var(ncid, varid, data)) ERR;
if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_compound`](../document.lm2#L71155):**

```lm2
document\netcdf\netcdf\nc_def_compound(input_ncid input_size input_name input_typeidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L14) · [netcdf.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L730) · [netcdf.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L732)


<a id="method-capi_8e5e7d16ab9e1475"></a>
## `nc_def_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя создаваемого измерения. |
| `len` | `size_t` | Длина создаваемого размера. Используйте NC_UNLIMITED для неограниченных размеров. |
| `idp` | `@int` | pointer, в котором будет храниться размер ID. |

```c
EXTERNL int nc_def_dim ( int ncid , const char * name , size_t len , int * idp )
```

Начать _dim

Определите новое измерение. function nc_def_dim() добавляет новое измерение к открытому dataset netCDF в режиме определения. Он возвращает (в качестве argument) измерение ID, учитывая имя измерения netCDF ID,  и длину измерения. Для каждого классического dataset или dataset с битовым offset 64 netCDF может быть определено не более одного измерения неограниченной длины, называемого измерением record. dataset NetCDF-4 могут иметь несколько неограниченных измерений.

nc_def_dim_example Пример

Вот пример использования nc_def_dim() для создания измерения с именем lat длиной 18 и неограниченного измерения с именем Rec в новом dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимое имя ID.
::NC_EMAXNAME . Имя слишком длинное.
::NC_EBADNAME Имя нарушает правила имен netCDF.
::NC_EINVAL Неверный ввод.
::NC_ENOTINDEFINE Не в режиме определения.
::NC_EDIMSIZE Неверный размер.
::NC_EUNLIMIT NC_UNLIMITED size уже используется ::NC_EMAXDIMS NC_MAX_DIMS exceeded [не применяется после совпадения 4.5.0]
::NC_ENAMEINUSE String с используемым именем ::NC_ENOMEM Ошибка memory allocation (malloc) ::NC_EPERM Запись read-only

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   ...
   status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_def_dim(ncid, "lat", 18L, &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "rec", NC_UNLIMITED, &recid);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_dim`](../document.lm2#L65037):**

```lm2
document\netcdf\netcdf\nc_def_dim(input_ncid input_name input_len input_idp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L67) · [netcdf.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1095) · [netcdf.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1098)


<a id="method-capi_7fb5e3d705f4c8e8"></a>
## `nc_def_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `base_typeid` | `c.nc_type` | Базовый integer type для этого перечисления. Должно быть один из: ::NC_BYTE, ::NC_UBYTE, ::NC_SHORT, ::NC_USHORT, ::NC_INT, ::NC_UINT, ::NC_INT64, ::NC_UINT64. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` нового type. |
| `typeidp` | `@c.nc_type` | pointer на nc_type. Туда будет помещен typeid нового type. |

```c
EXTERNL int nc_def_enum ( int ncid , nc_type base_typeid , const char * name , nc_type * typeidp )
```

Создайте type перечисления. Укажите базовый type и имя. На данный момент в качестве базовых type принимаются только целые числа.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_def_enum`](../document.lm2#L65142):**

```lm2
document\netcdf\netcdf\nc_def_enum(input_ncid input_base_typeid input_name input_typeidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [denum.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L13) · [netcdf.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L854) · [netcdf.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L857)


<a id="method-capi_b7baa4439793bca6"></a>
## `nc_def_grp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent_ncid` | `int` | [in] Ncid родительского элемента группы. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Имя новой группы. |
| `new_ncid` | `@int` | [out] pointer на memory для хранения нового ncid. |

```c
EXTERNL int nc_def_grp ( int parent_ncid , const char * name , int * new_ncid )
```

Создайте группу. его ncid возвращается в pointer new_ncid.

nc_def_grp_example Пример

Вот пример использования nc_def_grp() для создания новой группы и определения в ней переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_ENOTINDEFINE Не в режиме определения.
::NC_ESTRICTNC3 Недопустимо в классическом режиме nc4.
::NC_EPERM Запись read-only.
::NC_ENOMEM Ошибка memory allocation (malloc).
::NC_ENAMEINUSE string, соответствующая используемому имени.

**Пример из документации:**

```c
  #include <netcdf.h>
  ...
  int ncid, grpid, varid, dimid;

  if (nc_create("foo.nc", NC_NETCDF4, &ncid)) ERR;

  if (nc_def_grp(ncid, "my_group", &grpid)) ERR;

  if (nc_def_dim(grpid, "x", 10, &dimid)) ERR;
  if (nc_def_var(grpid, "data", NC_INT, 1, &dimid, &varid)) ERR;

  if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_grp`](../document.lm2#L65004):**

```lm2
document\netcdf\netcdf\nc_def_grp(input_parent_ncid input_name input_new_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L253) · [netcdf.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L720) · [netcdf.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L722)


<a id="method-capi_69e2a39e28bf605e"></a>
## `nc_def_opaque`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `size` | `size_t` | Размер каждого непрозрачного object в byte. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` нового type. |
| `xtypep` | `@c.nc_type` | pointer, куда возвращается новый идентификатор type для этого type. |

```c
EXTERNL int nc_def_opaque ( int ncid , size_t size , const char * name , nc_type * xtypep )
```

Создайте непрозрачный type. Укажите размер и имя.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_def_opaque`](../document.lm2#L71175):**

```lm2
document\netcdf\netcdf\nc_def_opaque(input_ncid input_size input_name input_xtypep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dopaque.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L13) · [netcdf.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L888) · [netcdf.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L890)


<a id="method-capi_4419b7bcba0a89ef"></a>
## `nc_def_user_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode_flag` | `int` | NC_UDF0 или NC_UDF1 |
| `dispatch_table` | `@c.NC_Dispatch` | pointer на таблицу отправки, которая будет использоваться для этого пользовательского format. |
| `magic_number` | `@char` | Магическое число, используемое для идентификации файла. Игнорируется, если NULL. |

```c
EXTERNL int nc_def_user_format ( int mode_flag , NC_Dispatch * dispatch_table , char * magic_number )
```

Добавьте обработку пользовательского format.

Пользовательские format позволяют пользователям писать библиотеки, которые могут читать их собственный format, как если бы это был netCDF. Это позволяет существующим кодам netCDF работать с format данных, отличными от netCDF.

Пользовательские format работают путем указания таблицы отправки netCDF. Таблица диспетчеризации представляет собой структуру (в основном) function pointer C. Он содержит pointer на ключевые function netCDF
API. . Как только эти function предоставлены и указана таблица диспетчеризации, библиотека netcdf-c может читать любой format.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Неверный ввод.

Примечание. В отличие от общедоступной версии netCDF API, , таблица диспетчеризации может не иметь обратной совместимости между выпусками netCDF. Вместо этого он содержит номер версии отправки. Если этот номер неверен (т.е. не соответствует текущей версии таблицы диспетчеризации), то будет возвращен ::NC_EINVAL.

**Форма вызова [`nc_def_user_format`](../document.lm2#L70619):**

```lm2
document\netcdf\netcdf\nc_def_user_format(input_mode_flag input_dispatch_table input_magic_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L136) · [netcdf.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L627)


<a id="method-capi_d37cf70c99e74823"></a>
## `nc_def_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Переменная `object_name`. |
| `xtype` | `c.nc_type` | (datatype)[https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type] переменной. |
| `ndims` | `int` | Число измерений переменной. Например, 2 указывает матрицу, 1 указывает вектор, а 0 означает, что переменная является скалярной величиной без размеров. Не должно быть отрицательным или превышать предопределенную константу ::NC_MAX_VAR_DIMS. В файлах netCDF-4/HDF5  не может превышать максимальное количество размеров HDF5 (32). |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Вектор идентификаторов измерений ndims, соответствующих переменным измерениям. Для файлов классической модели netCDF, если включен ID неограниченного размера, он должен быть первым. Этот argument игнорируется, если ndims равен 0. Для файлов расширенной модели netCDF4/HDF5  может быть любое количество неограниченных размеров, и их можно использовать в любом элементе array dimids. |
| `varidp` | `@int` | pointer на местоположение возвращаемой переменной ID. |

```c
EXTERNL int nc_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )
```

Начать _var

Определите новую переменную.

Эта function добавляет новую переменную в открытый dataset или группу netCDF.
Он возвращает (в качестве argument) переменную ID, учитывая имя переменной netCDF ID,
, type переменной, количество измерений и список идентификаторов измерений.

nc_def_var_example Пример

Вот пример использования nc_def_var для создания переменной с именем rh type double с тремя измерениями, временем, широтой и долготой в новом dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTINDEFINE Не в режиме определения.
::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
::NC_EMAXVARS NC_MAX_VARS exceeded [Не применяется после 4.5.0]
::NC_EBADTYPE Bad type.
::NC_EINVAL Неверный ввод.
::NC_ENAMEINUSE Имя уже используется.
::NC_EPERM Попытка создать object в файле, доступном read-only.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int  status;
   int  ncid;
   int  lat_dim, lon_dim, time_dim;
   int  rh_id;
   int  rh_dimids[3];
   ...
   status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...

   status = nc_def_dim(ncid, "lat", 5L, &lat_dim);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "lon", 10L, &lon_dim);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "time", NC_UNLIMITED, &time_dim);
   if (status != NC_NOERR) handle_error(status);
   ...

   rh_dimids[0] = time_dim;
   rh_dimids[1] = lat_dim;
   rh_dimids[2] = lon_dim;
   status = nc_def_var (ncid, "rh", NC_DOUBLE, 3, rh_dimids, &rh_id);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_var`](../document.lm2#L64770):**

```lm2
document\netcdf\netcdf\nc_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L141) · [netcdf.h:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1239) · [netcdf.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1242)


<a id="method-capi_b09f7ce46d6e96a3"></a>
## `nc_def_var_blosc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `subcompressor` | `unsigned` | Субкомпрессор. |
| `level` | `unsigned` | Настройка уровня. |
| `blocksize` | `unsigned` | Размер блока. |
| `addshuffle` | `unsigned` | Если не ноль, включите перемешивание. |

```c
EXTERNL int nc_def_var_blosc ( int ncid , int varid , unsigned subcompressor , unsigned level , unsigned blocksize , unsigned addshuffle )
```

Включите blosc для переменной.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_def_var_blosc`](../document.lm2#L70603):**

```lm2
document\netcdf\netcdf\nc_def_var_blosc(input_ncid input_varid input_subcompressor input_level input_blocksize input_addshuffle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L374) · [netcdf_filter.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L110)


<a id="method-capi_9ead0530927b2205"></a>
## `nc_def_var_bzip2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `level` | `int` | От 1 до 9. Установите размер блока 100 КБ, 200 КБ... 900 КБ при сжатии. (уровень по умолчанию для bzip2 — 9). |

```c
EXTERNL int nc_def_var_bzip2 ( int ncid , int varid , int level )
```

function доступа к стандартизированным фильтрам

Включите сжатие bzip2 для переменной.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_def_var_bzip2`](../document.lm2#L63901):**

```lm2
document\netcdf\netcdf\nc_def_var_bzip2(input_ncid input_varid input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L224) · [netcdf_filter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L101) · [netcdf_filter.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L103)


<a id="method-capi_00e531642dc6ec99"></a>
## `nc_def_var_chunking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `varid` | `int` | Переменная ID. |
| `storage` | `int` | Если ::NC_CONTIGUOUS или ::NC_COMPACT, то для этой переменной используется непрерывное или компактное storage. Переменные с одним или несколькими неограниченными измерениями не могут использовать непрерывное или компактное storage. Если включено непрерывное или компактное storage, parameter chunksize игнорируется. Если ::NC_CHUNKED, то для этой переменной используется фрагментированное storage. Размеры блоков можно указать с помощью parameter chunksizes, или будут использоваться размеры по умолчанию, если этот parameter равен NULL. |
| `chunksizesp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | pointer на список array размеров фрагментов. array должен иметь один размер фрагмента для каждого измерения переменной. Если установлено storage ::NC_CONTIGUOUS, то parameter chunksize игнорируется. Игнорируется, если NULL. |

```c
EXTERNL int nc_def_var_chunking ( int ncid , int varid , int storage , const size_t * chunksizesp )
```

Определите фрагментацию для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

Определите storage и, если используется фрагментированное storage, parameter фрагментирования для переменной.

В качестве storage можно установить NC_CONTIGUOUS, NC_COMPACT,  или NC_CHUNKED.

Непрерывное хранение означает, что переменная хранится в виде одного блока данных в файле. Это storage по умолчанию.

Компактное хранение означает, что переменная хранится в record заголовка файла. Это может дать большой выигрыш в производительности в системе HPC, на которой работает много процессоров. Компактное storage доступно только для переменных, данные которых имеют размер 64 KB  или меньше. Попытка включить компактное storage для слишком большой переменной приведет к ошибке ::NC_EVARSIZE.

Фрагментированное storage означает, что данные хранятся в виде блоков настраиваемого пользователем размера. Фрагментированное storage требуется для переменных с одним или несколькими неограниченными размерами, переменных, использующих сжатие, или любого другого фильтра.

Общий размер чанка должен быть меньше 4 GiB. То есть произведение всех размеров блоков и размера данных (или размера nc_vlen_t для type VLEN) должно быть меньше 4 GiB.

Эту function можно вызывать только после определения переменной, но до вызова nc_enddef. После того как parameter фрагментации установлены для переменной, их нельзя изменить.

nc_def_var_chunking_example Пример

В этом примере из libsrc4/tst_vars2.c размеры фрагментов устанавливаются с помощью nc_var_def_chunking и проверяются с помощью nc_var_inq_chunking.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Плохой ID.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_ELATEDEF Эта переменная уже была предметом вызова nc_enddef.  В файлах netCDF-4  nc_enddef будет вызываться автоматически при чтении или записи любых данных. Если nc_enddef был вызван после вызова nc_def_var для переменной, невозможно установить фрагментирование для этой переменной.
::NC_ENOTINDEFINE Не в режиме определения.  Это значение возвращается для файлов netCDF classic или 64-битового offset, а также для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
::NC_EPERM Attempt создать object в файле, доступном read-only.
::NC_EBADCHUNK Возвращает значение, если размер фрагмента, указанный для переменной, больше длины измерений, связанных с переменной.
::NC_EVARSIZE Попытка компактного хранения для переменной, превышающей 64 KB.
::NC_EINVAL Попытка установить непрерывное или компактное storage для переменной с одним или несколькими неограниченными размерами или разделение на фрагменты для скалярной переменной.

Примечание. Скалярные переменные могут иметь storage NC_CONTIGUOUS или NC_COMPACT. Попытки установить фрагментацию скалярной переменной приведут к возврату ::NC_EINVAL. Только нескалярные переменные могут иметь фрагментирование.

**Пример из документации:**

```c
   printf("**** testing chunking...");
   {
   #define NDIMS5 1
   #define DIM5_NAME "D5"
   #define VAR_NAME5 "V5"
   #define DIM5_LEN 1000

   int dimids[NDIMS5], dimids_in[NDIMS5];
   int varid;
   int ndims, nvars, natts, unlimdimid;
   nc_type xtype_in;
   char name_in[NC_MAX_NAME + 1];
   int data[DIM5_LEN], data_in[DIM5_LEN];
   size_t chunksize[NDIMS5] = {5};
   size_t chunksize_in[NDIMS5];
   int storage_in;
   int i, d;

   for (i = 0; i < DIM5_LEN; i++)
   data[i] = i;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM5_NAME, DIM5_LEN, &dimids[0])) ERR;
   if (nc_def_var(ncid, VAR_NAME5, NC_INT, NDIMS5, dimids, &varid)) ERR;
   if (nc_def_var_chunking(ncid, varid, NC_CHUNKED, chunksize)) ERR;
   if (nc_put_var_int(ncid, varid, data)) ERR;

   if (nc_inq_var_chunking(ncid, varid, &storage_in, chunksize_in)) ERR;
   for (d = 0; d < NDIMS5; d++)
   if (chunksize[d] != chunksize_in[d]) ERR;
   if (storage_in != NC_CHUNKED) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_var_chunking`](../document.lm2#L69654):**

```lm2
document\netcdf\netcdf\nc_def_var_chunking(input_ncid input_varid input_storage input_chunksizesp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L620) · [netcdf.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L987) · [netcdf.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L990)


<a id="method-capi_4c58eea15c9cc8d5"></a>
## `nc_def_var_deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `shuffle` | `int` | Верно, чтобы включить фильтр случайного воспроизведения. Фильтр перемешивания может способствовать сжатию данных путем изменения byte order в stream данных. Нет смысла использовать фильтр перемешивания без установки уровня сдувания. |
| `deflate` | `int` | Значение true, чтобы включить дефляцию для этой переменной. |
| `deflate_level` | `int` | Число от 0 (без сжатия) до 9 (максимальное сжатие). |

```c
EXTERNL int nc_def_var_deflate ( int ncid , int varid , int shuffle , int deflate , int deflate_level )
```

Установите параметры сжатия для переменной. Ниже – быстрее, выше – лучше. Должен вызываться после nc_def_var и перед nc_enddef.

Установите параметры сжатия и перемешивания zlib для переменной в файле netCDF/HDF5 .

Эту function необходимо вызывать после nc_def_var и до nc_enddef или любых function, записывающих данные в файл.

Дефляция и перемешивание доступны только для файлов HDF5. Попытка установить их для файлов, отличных от HDF5, вернет ::NC_ENOTNC4.

Дефляция и перемешивание требуют фрагментированных данных. Если эта function вызывается для переменной со смежными данными, тогда данные изменяются на фрагментированные данные с размерами фрагментов по умолчанию. Используйте nc_def_var_chunking() для настройки производительности с помощью определяемых пользователем размеров фрагментов.

Если эта function вызывается для скалярной переменной, возвращается ::NC_EINVAL. Только фрагментированные переменные могут использовать фильтры.

Сжатие Zlib нельзя использовать со сжатием szip. Если эта function вызывается для переменной, для которой уже включено сжатие szip, возвращается ::NC_EINVAL.

nc_def_var_deflate_example Пример

Вот пример из /examples/C/simple_xy_nc4_wr.c использования nc_def_var_deflate для создания переменной, а затем включения фильтра случайного воспроизведения и сжатия.

**Результат:** ::NC_NOERR — ошибок нет.
::NC_EBADID — неверный ncid.
::NC_ENOTVAR — недопустимый идентификатор переменной.
::NC_ENOTNC4 — попытка выполнить операцию netcdf-4 над файлом, который не имеет формата netCDF-4/HDF5.
::NC_ESTRICTNC3 — попытка выполнить операцию netcdf-4 над файлом netcdf-4 со строгим соблюдением модели nc3.
::NC_ELATEDEF — менять настройки этой переменной уже слишком поздно.
::NC_ENOTINDEFINE — режим определения не включён.
::NC_EPERM — файл доступен read-only.
::NC_ESTRICTNC3 — попытка создать переменную type netCDF-4 в файле классической модели.
::NC_EHDFERR — уровень HDF5 вернул ошибку.
::NC_EINVAL — недопустимые входные данные. Сжатие Deflate можно включить только при хранении переменной в формате NC_CHUNK.

Примечание. Параллельное чтение ввода-вывода работает со сжатыми данными. Параллельная запись ввода-вывода работает со сжатыми данными в netcdf-c-4.7.4  и более поздних версиях, используя hdf5-1.10.3  и более поздних версиях. Использование фильтра zlib, shuffle (или любого другого) требует коллективного доступа к переменной. Включение опустошения и/или перемешивания для переменной в файле, открытом для параллельного ввода-вывода, автоматически переключит доступ к этой переменной на коллективный доступ.

примечание: в руководстве HDF5 о перемешивании говорится следующее:

Фильтр перемешивания устраняет чересстрочную развертку блока данных, меняя порядок byte. Все byte из одной согласованной позиции каждого элемента данных помещаются вместе в один блок; все byte из второй согласованной позиции byte каждого элемента данных помещаются вместе во второй блок; и т. д. Например, для трех элементов данных байтового типа 4, хранящихся как 012301230123, при перетасовке данные будут переупорядочены как 000111222333. Это может быть ценным шагом в эффективном алгоритме сжатия, поскольку byte в каждой позиции byte часто тесно связаны друг с другом, и их объединение может увеличить степень сжатия.

Как подразумевалось выше, основная ценность фильтра перемешивания заключается в его скоординированном использовании с фильтром сжатия; он не обеспечивает сжатие данных при использовании отдельно. Когда фильтр перемешивания применяется к dataset непосредственно перед использованием фильтра сжатия, достигаемая степень сжатия часто превосходит коэффициент, достигнутый при использовании фильтра сжатия без фильтра перемешивания.

Примечание. flag перемешивания и сдувания неоднозначны.

В большинстве случаев, если flag перемешивания или сдувания равен нулю, это интерпретируется как означающее, что перетасовку или сдувание устанавливать не следует. Однако, если для переменной уже включено перемешивание или выкачивание, то неясно, означает ли нулевое значение flag оставить состояние как есть или это означает
что его следует отключить. Поскольку в настоящее время никакие другие фильтры невозможно отключить, здесь предполагается, что нулевое значение означает оставить состояние как есть.

**Пример из документации:**

```c
   #include <netcdf.h>
   #define NDIMS 2
   #define NX 6
   #define NY 12

   int ncid, x_dimid, y_dimid, varid;
   int dimids[NDIMS];
   int shuffle, deflate, deflate_level;
   int data_out[NX][NY];
   int x, y, retval;

   shuffle = NC_SHUFFLE;
   deflate = 1;
   deflate_level = 1;
   ...
   if ((retval = nc_create(FILE_NAME, NC_NETCDF4, &ncid)))
   ERR(retval);

   if ((retval = nc_def_dim(ncid, "x", NX, &x_dimid)))
   ERR(retval);
   if ((retval = nc_def_dim(ncid, "y", NY, &y_dimid)))
   ERR(retval);

   dimids[0] = x_dimid;
   dimids[1] = y_dimid;

   if ((retval = nc_def_var(ncid, "data", NC_INT, NDIMS,
   dimids, &varid)))
   ERR(retval);

   ...

   if ((retval = nc_def_var_deflate(ncid, varid, shuffle, deflate,
   deflate_level)))
   ERR(retval);
   ...
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_var_deflate`](../document.lm2#L64008):**

```lm2
document\netcdf\netcdf\nc_def_var_deflate(input_ncid input_varid input_shuffle input_deflate input_deflate_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L326) · [netcdf.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L959) · [netcdf.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L962)


<a id="method-capi_8c239c93b87a15a8"></a>
## `nc_def_var_endian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `varid` | `int` | Переменная ID. |
| `endian` | `int` | ::NC_ENDIAN_NATIVE, чтобы выбрать собственный byte order платформы (по умолчанию), ::NC_ENDIAN_LITTLE, чтобы использовать прямой byte order, ::NC_ENDIAN_BIG, чтобы использовать обратный byte order. |

```c
EXTERNL int nc_def_var_endian ( int ncid , int varid , int endian )
```

Определите byte order переменной.

Определите byte order переменной.

С помощью этой function byte order (т. е. byte order в integer) можно изменить для каждой переменной. По умолчанию byte order такой же, как byte order по умолчанию для платформы. Но с помощью nc_def_var_endianness для переменной можно явно установить byte order.

Внимание: эта function определяется только в том случае, если type переменной является atomic integer или type float.

Эту function можно вызывать только после определения переменной, но до вызова nc_enddef.

nc_def_var_endian_example Пример

В этом примере из libsrc4/tst_vars2.c создается переменная, и byte order устанавливается на ::NC_ENDIAN_BIG.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Плохой ID.
::NC_ENOTNC4 Не является файлом netCDF-4 .
::NC_ELATEDEF Эта переменная уже была предметом вызова nc_enddef. В файлах netCDF-4  nc_enddef будет вызываться автоматически при чтении или записи любых данных. Если nc_enddef был вызван после вызова nc_def_var для переменной, невозможно установить фрагментацию для этой переменной.
::NC_ENOTINDEFINE Не в режиме определения. Это возвращается для классических файлов netCDF или 64-битных файлов offset или для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
::NC_EPERM Попытка создать object в файле, доступном read-only.

**Пример из документации:**

```c
   #define NDIMS4 1
   #define DIM4_NAME "Joe"
   #define VAR_NAME4 "Ed"
   #define DIM4_LEN 10
   {
   int dimids[NDIMS4], dimids_in[NDIMS4];
   int varid;
   int ndims, nvars, natts, unlimdimid;
   nc_type xtype_in;
   char name_in[NC_MAX_NAME + 1];
   int data[DIM4_LEN], data_in[DIM4_LEN];
   int endian_in;
   int i;

   for (i = 0; i < DIM4_LEN; i++)
   data[i] = i;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM4_NAME, DIM4_LEN, &dimids[0])) ERR;
   if (dimids[0] != 0) ERR;
   if (nc_def_var(ncid, VAR_NAME4, NC_INT, NDIMS4, dimids, &varid)) ERR;
   if (nc_def_var_endian(ncid, varid, NC_ENDIAN_BIG)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_var_endian`](../document.lm2#L63867):**

```lm2
document\netcdf\netcdf\nc_def_var_endian(input_ncid input_varid input_endian)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L741) · [netcdf.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1005) · [netcdf.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1007)


<a id="method-capi_362115b1a5bbb586"></a>
## `nc_def_var_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `varid` | `int` | Переменная ID. |
| `no_fill` | `int` | Установите значение ::NC_NOFILL, чтобы отключить режим заполнения для этой переменной. Установите значение ::NC_FILL (по умолчанию), чтобы включить режим заполнения для переменной. |
| `fill_value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | значение заполнения, которое будет использоваться для этой переменной. Должен быть того же type, что и переменная. Это должно указывать на достаточно свободной memory для хранения одного элемента datatype переменной. (Например, для ::NC_INT потребуются byte 4 для значения заполнения, которое также является ::NC_INT.) |

```c
EXTERNL int nc_def_var_fill ( int ncid , int varid , int no_fill , const void * fill_value )
```

Определите поведение значения заполнения для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

Установите значение заполнения для переменной.

nc_def_var_fill_example Пример

В этом примере из libsrc4/tst_vars.c определена переменная и режим заполнения отключен. Затем nc_inq_fill() используется для проверки правильности настройки. Затем в переменную записываются некоторые данные. Поскольку записанные данные не охватывают всю переменную, пропущенные значения будут случайными. Если режим заполнения значений был включен, недостающие значения получат значение заполнения.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Ошибка ID.
::NC_ENOTINDEFINE Не в режиме определения.  Это возвращается для файлов данных netCDF classic, 64-bit или 64-bit данных, а также для файлов netCDF-4 , когда они были созданы с flag ::NC_CLASSIC_MODEL с помощью nc_create().
::NC_EPERM Attempt для создания object в файле, доступном read-only.
::NC_ELATEDEF (только NetCDF-4). Возвращается, когда пользователь пытается установить значение заполнения после записи данных.
::NC_EGLOBAL Попытка установить значение заполнения для NC_GLOBAL.

Предупреждение. Использование type vlen в качестве значения заполнения может привести к утечке memory.

Примечание. Для format netCDF classic, 64-bit offset и CDF5 разрешено (но не является хорошей практикой) устанавливать значение заполнения после записи данных в переменную. В этом случае, если переменная не указана полностью (без пробелов в данных), любые существующие заполненные значения не будут распознаваться приложениями, читающими данные, как значения заполнения. Лучше всего устанавливать значение заполнения после определения переменной, но до того, как в эту переменную будут записаны какие-либо данные. В файлах NetCDF-4 это обеспечивается библиотекой HDF5. Для файлов netCDF-4  возвращается ошибка, если пользователь пытается установить значение заполнения после записи данных в переменную.

**Пример из документации:**

```c
   #define DIM7_LEN 2
   #define DIM7_NAME "dim_7_from_Indiana"
   #define VAR7_NAME "var_7_from_Idaho"
   #define NDIMS 1
   int dimids[NDIMS];
   size_t index[NDIMS];
   int varid;
   int no_fill;
   unsigned short ushort_data = 42, ushort_data_in, fill_value_in;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM7_NAME, DIM7_LEN, &dimids[0])) ERR;
   if (nc_def_var(ncid, VAR7_NAME, NC_USHORT, NDIMS, dimids,
   &varid)) ERR;
   if (nc_def_var_fill(ncid, varid, 1, NULL)) ERR;

   if (nc_inq_var_fill(ncid, varid, &no_fill, &fill_value_in)) ERR;
   if (!no_fill) ERR;

   index[0] = 1;
   if (nc_put_var1_ushort(ncid, varid, index, &ushort_data)) ERR;

   index[0] = 0;
   if (nc_get_var1_ushort(ncid, varid, index, &ushort_data_in)) ERR;

   if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_def_var_fill`](../document.lm2#L69696):**

```lm2
document\netcdf\netcdf\nc_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L229) · [netcdf.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L996) · [netcdf.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L999)


<a id="method-capi_c1bf7a7826c9acf8"></a>
## `nc_def_var_filter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл и группа ID. |
| `varid` | `int` | Переменная ID. |
| `id` | `unsigned` | Фильтр ID. |
| `nparams` | `size_t` | Количество parameter фильтра. |
| `parms` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | parameter фильтра. |

```c
EXTERNL int nc_def_var_filter ( int ncid , int varid , unsigned int id , size_t nparams , const unsigned int * parms )
```

Определить фильтр для переменной

Определить новый фильтр переменных. Предполагается format HDF5 с использованием unsigned целых чисел.
Только переменные с фрагментированным storage могут использовать фильтры.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Переменная должна быть разбита на фрагменты.
::NC_EBADID Плохой ID.

**Форма вызова [`nc_def_var_filter`](../document.lm2#L70581):**

```lm2
document\netcdf\netcdf\nc_def_var_filter(input_ncid input_varid input_id input_nparams input_parms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L108) · [netcdf.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1013) · [netcdf.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1015)


<a id="method-capi_e621a9a185d11660"></a>
## `nc_def_var_fletcher32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `fletcher32` | `int` | Значение true, чтобы включить контрольные суммы Fletcher32 для этой переменной. |

```c
EXTERNL int nc_def_var_fletcher32 ( int ncid , int varid , int fletcher32 )
```

Установите контрольную сумму fletcher32 для переменной. Это необходимо сделать после nc_def_var и до nc_enddef.

Установить контрольную сумму для переменной.

Эту function необходимо вызывать после nc_def_var и до nc_enddef или любых function, записывающих данные в файл.

Контрольные суммы требуют фрагментированных данных. Если эта function вызывается для переменной со смежными данными, тогда данные изменяются на фрагментированные данные с размерами фрагментов по умолчанию. Используйте nc_def_var_chunking() для настройки производительности с помощью определяемых пользователем размеров фрагментов.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная. ID.
::NC_ENOTNC4 Попытка операции netcdf-4 с файлом, отличным от netCDF-4/HDF5.
::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
::NC_ELATEDEF Слишком поздно менять настройки этой переменной.
::NC_EINVAL Неверный ввод

Примечание. Параллельное чтение ввода-вывода работает с данными, закодированными fletcher32. Параллельная запись ввода-вывода работает с fletcher32 в netcdf-c-4.7.4
 и более поздних версиях, используя hdf5-1.10.2  и более поздних версиях. Использование фильтра fletcher32 (или любого другого) требует использования коллективного доступа к переменной. Включение fletcher32 для переменной в файле, открытом для параллельного ввода-вывода, автоматически переключит доступ к этой переменной на коллективный доступ.

**Форма вызова [`nc_def_var_fletcher32`](../document.lm2#L63885):**

```lm2
document\netcdf\netcdf\nc_def_var_fletcher32(input_ncid input_varid input_fletcher32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L574) · [netcdf.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L978) · [netcdf.h:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L981)


<a id="method-capi_161b8e5f04a4fa21"></a>
## `nc_def_var_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменную ID. ::NC_GLOBAL  использовать нельзя. |
| `quantize_mode` | `int` | Режим квантования. Может быть ::NC_NOQUANTIZE или ::NC_QUANTIZE_BITGROOM или ::NC_QUANTIZE_GRANULARBR или ::NC_QUANTIZE_BITROUND. |
| `nsd` | `int` | Количество значащих цифр (десятичных или двоичных). Может быть любым integer от 1 до ::NC_QUANTIZE_MAX_FLOAT_NSD (для переменных type ::NC_FLOAT) или ::NC_QUANTIZE_MAX_DOUBLE_NSD (для переменных type ::NC_DOUBLE) для режима ::NC_QUANTIZE_BITGROOM и режима ::NC_QUANTIZE_GRANULARBR. Может быть любым integer от 1 до ::NC_QUANTIZE_MAX_FLOAT_NSB (для переменных type ::NC_FLOAT) или ::NC_QUANTIZE_MAX_DOUBLE_NSB (для переменных type ::NC_DOUBLE) для режима ::NC_QUANTIZE_BITROUND. Игнорируется, если quantize_mode = NC_NOQUANTIZE. |

```c
EXTERNL int nc_def_var_quantize ( int ncid , int varid , int quantize_mode , int nsd )
```

Установите настройки квантования для переменной. Квантование данных улучшает последующее сжатие. Должен вызываться после nc_def_var и перед nc_enddef.

Включите квантование для переменной.

Данные квантуются путем установки ненужных bit в нули или единицы, чтобы они могли хорошо сжиматься. BitGroom поочередно устанавливает bit в 1/0,
, в то время как BitRound и Granular BitRound (GBR) округляют (больше) bit до нуля. Квантование происходит с потерями (данные безвозвратно изменяются) и улучшает степень сжатия, обеспечиваемую последующим фильтром сжатия без потерь. Одно только квантование не уменьшит размер данных.
Также необходимо использовать сжатие без потерь, такое как zlib (см. nc_def_var_deflate()).

Производители больших dataset могут обнаружить, что использование квантования со сжатием приведет к значительному увеличению конечного размера данных.

Примечательной особенностью всех алгоритмов квантования является то, что данные впоследствии сохраняются в format IEEE754. Поэтому алгоритмы квантования ничего не делают при чтении данных.

Квантование доступно только для переменных type NC_FLOAT или NC_DOUBLE. Попытки установить квантование для других type переменных возвращают ошибку (NC_EINVAL).

К переменным, использующим квантование, будет добавлен атрибут с именем NC_QUANTIZE_[ALGORITHM_NAME]_ATT_NAME, , который будет содержать количество значащих цифр. Пользователи не должны удалять или изменять этот атрибут. Это единственная запись, к данным которой было применено квантование.

Квантование не применяется к значениям, равным значению атрибута _FillValue, если таковой имеется. Если атрибут _FillValue не установлен, квантование не применяется к значениям, соответствующим значению заполнения по умолчанию.

Квантование может применяться к скалярным переменным.

Когда преобразование type происходит во время записи, оно происходит до применения квантования. Например, если nc_put_var_double() вызывается для переменной type NC_FLOAT, для которой включено квантование, то данные сначала преобразуются из double в float, затем квантование применяется к значениям float.

Как и в случае с настройками сдувания, настройки квантования могут быть изменены только
изменено перед первым вызовом nc_enddef(). После вызова nc_enddef() для файла настройки квантования для любой переменной в файле не могут быть изменены.

Использование квантования полностью обратно совместимо с существующими версиями и пакетами, которые могут читать сжатые данные netCDF. Квантованная переменная доступна для чтения более старым версиям библиотек netCDF и netCDF-Java.

Дополнительные сведения о квантовании и фильтре BitGroom см. в `quantize`.

**Результат:** ::NC_NOERR — ошибок нет.
::NC_EGLOBAL — ::NC_GLOBAL нельзя использовать с этой function.
::NC_EBADID — неверный ncid.
::NC_ENOTVAR — недопустимый идентификатор переменной.
::NC_ENOTNC4 — попытка выполнить операцию netcdf-4 над файлом, который не имеет формата netCDF-4/HDF5.
::NC_ESTRICTNC3 — попытка выполнить операцию netcdf-4 над файлом netcdf-4 со строгим соблюдением модели nc3.
::NC_ELATEDEF — менять настройки этой переменной уже слишком поздно.
::NC_EINVAL — недопустимые входные данные.

Примечание. Пользователям, плохо знакомым с квантованием, следует начать с Granular Bit Round, что обеспечивает наилучшее сжатие. Алгоритм Bit Groom не так эффективен при сжатии, но работает быстрее, чем Granular Bit Round. Алгоритм Bit Round принимает для обслуживания несколько bit, а не количество десятичных цифр, и предназначен для пользователей, которые уже выполняют некоторое побитовое квантование и хотят передать эту задачу библиотеке netCDF.

с: 4.9.0

**Форма вызова [`nc_def_var_quantize`](../document.lm2#L63980):**

```lm2
document\netcdf\netcdf\nc_def_var_quantize(input_ncid input_varid input_quantize_mode input_nsd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L471) · [netcdf.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L949) · [netcdf.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L953)


<a id="method-capi_40c8e1c80552f50c"></a>
## `nc_def_var_szip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `options_mask` | `int` | mask опций. Может быть ::NC_SZIP_EC или ::NC_SZIP_NN. |
| `pixels_per_block` | `int` | Пикселей на блок. Должно быть четным и не превышать 32, типичные значения — 8, 10, 16,  или 32. Этот parameter влияет на степень сжатия; чем больше варьируются значения пикселей, тем меньше должно быть это число для достижения лучшей производительности. Если pixels_per_block больше общего количества элементов в фрагменте dataset, будет возвращен ::NC_EINVAL. |

```c
EXTERNL int nc_def_var_szip ( int ncid , int varid , int options_mask , int pixels_per_block )
```

Установите сжатие szip для переменной.

Установите параметры сжатия szip для переменной. Szip — это реализация расширенного алгоритма сжатия без потерь Райса; Сообщается, что он обеспечивает быстрое и эффективное сжатие. Szip доступен только для netCDF, если HDF5 был создан с поддержкой szip.

Сжатие SZIP нельзя применить к переменным любого определяемого пользователем type.

Если для переменной уже включено сжатие zlib, то эта function вернет ::NC_EINVAL.

Чтобы узнать настройки szip для переменной, используйте nc_inq_var_szip().

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.
::NC_ENOTNC4 Попытка операции netcdf-4 с файлом, отличным от netCDF-4/HDF5.
::NC_ELATEDEF . Слишком поздно менять настройки этой переменной.
::NC_ENOTINDEFINE Не в режиме определения.
::NC_EINVAL Неверный ввод или фильтр zlib уже применен к этой переменной.

Примечание. parameter options_mask может быть либо ::NC_SZIP_EC (энтропийное кодирование), либо ::NC_SZIP_NN (ближайший сосед):
* method энтропийного кодирования лучше всего подходит для уже обработанных данных. method EC лучше всего работает для небольших чисел.
* method кодирования ближайшего соседа предварительно обрабатывает данные, а затем применяет method EC, как указано выше.

Дополнительные сведения о HDF5 и szip см. в https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetSzip и https://support.hdfgroup.org/doc_resource/SZIP/index.html..

с: 4.0.0

**Форма вызова [`nc_def_var_szip`](../document.lm2#L63936):**

```lm2
document\netcdf\netcdf\nc_def_var_szip(input_ncid input_varid input_options_mask input_pixels_per_block)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L818) · [netcdf.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L970) · [netcdf.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L971)


<a id="method-capi_eb7561ffadab822d"></a>
## `nc_def_var_zstandard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `level` | `int` | От -131072 до 22 (зависит от версии Zstandard). при сжатии. Обычные уровни сжатия — от 1 до 19. Используйте уровни >= 20, помеченные `--ultra`, осторожно: они требуют больше memory. Отрицательные уровни сжатия, которые расширяют диапазон предпочтений скорости и соотношения сторон. Чем ниже уровень, тем выше скорость (за счет сжатия). |

```c
EXTERNL int nc_def_var_zstandard ( int ncid , int varid , int level )
```

Обратите внимание на использование 'zstandard' вместо 'zstd'.

Включите сжатие Zstandard для переменной.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_def_var_zstandard`](../document.lm2#L63913):**

```lm2
document\netcdf\netcdf\nc_def_var_zstandard(input_ncid input_varid input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L293) · [netcdf_filter.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L106) · [netcdf_filter.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L107)


<a id="method-capi_ed142449a1d2aa02"></a>
## `nc_def_vlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` нового type. |
| `base_typeid` | `c.nc_type` | Идентификатор базового type VLEN. Например, для шорт VLEN базовым type является ::NC_SHORT. Это может быть type, определяемый пользователем. |
| `xtypep` | `@c.nc_type` | pointer на переменную nc_type. Здесь будет установлен typeid нового type VLEN. |

```c
EXTERNL int nc_def_vlen ( int ncid , const char * name , nc_type base_typeid , nc_type * xtypep )
```

Создайте type переменной длины.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_def_vlen`](../document.lm2#L64809):**

```lm2
document\netcdf\netcdf\nc_def_vlen(input_ncid input_name input_base_typeid input_xtypep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L66) · [netcdf.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L820) · [netcdf.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L822)


<a id="method-capi_8b2d1b01827551b1"></a>
## `nc_del_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута.  <h1>Пример</h1>  Вот пример использования nc_del_att() для удаления атрибута переменной Units для переменной rh в существующем dataset netCDF с именем foo.nc: |

```c
EXTERNL int nc_del_att ( int ncid , int varid , const char * name )
```

Удалить атрибут.

function nc_del_att() удаляет атрибут netCDF из открытого dataset netCDF. Для классических format netCDF dataset должен находиться в режиме определения, чтобы удалить атрибут. В файлах netCDF-4/HDF5  атрибуты можно удалить в любое время.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя.
::NC_EINVAL Имя не указано.
::NC_EPERM Файл открыт read-only.
::NC_ENOTINDEFINE Файл не находится в режиме определения.
::NC_ENOTATT Атрибут не найден.
::NC_EATTMETA Сбой на уровне HDF5.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_del_att(ncid, rh_id, "Units");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_del_att`](../document.lm2#L66527):**

```lm2
document\netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [datt.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L122) · [netcdf.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1141)


<a id="method-capi_86c302af97ea08fa"></a>
## `nc_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int nc_delete ( const char * path )
```

Удалить файл.

**Native result:** `int`.

**Форма вызова [`nc_delete`](../document.lm2#L63584):**

```lm2
document\netcdf\netcdf\nc_delete(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1959) · [netcdf.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1961)


<a id="method-capi_5ca74d61fabe8e7b"></a>
## `nc_delete_mp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла для удаления. |
| `basepe` | `int` | Должно быть 0. |

```c
EXTERNL int nc_delete_mp ( const char * path , int basepe )
```

Это устаревшая форма nc_delete(), поддерживаемая для обратной совместимости.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EIO Не удалось удалить файл.
::NC_EINVAL Недействительная база. Должно быть 0.

**Форма вызова [`nc_delete_mp`](../document.lm2#L64084):**

```lm2
document\netcdf\netcdf\nc_delete_mp(input_path input_basepe)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nc3internal.c:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc/nc3internal.c#L1648) · [netcdf.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1981)


<a id="method-capi_b14bd5db968bd059"></a>
## `nc_enddef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create().  Если вы используете идентификатор группы (в файле netCDF-4/HDF5 ), enddef будет применяться ко всему файлу. Это означает, что enddef завершит режим определения не только в одной группе, но и во всем файле. |

```c
EXTERNL int nc_enddef ( int ncid )
```

**Результат:** ::NC_NOERR нет ошибки

::NC_EBADID Передан неверный ncid.

<h1>Пример</h1>

Вот пример использования nc_enddef() для завершения определения нового dataset netCDF с именем foo.nc и перевода его в режим данных:

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...  create dimensions, variables, attributes

    status = nc_enddef(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_enddef`](../document.lm2#L63752):**

```lm2
document\netcdf\netcdf\nc_enddef(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1001) · [netcdf.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1057)


<a id="method-capi_9a4e5a4e9ba3f22d"></a>
## `nc_filter_path_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id` | `int` | — |

```c
EXTERNL int nc_filter_path_query ( int id )
```

Запрос/установка пути фильтра

**Native result:** `int`.

**Форма вызова `nc_filter_path_query`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [netcdf_filter.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L113) · [netcdf_filter.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L114)


<a id="method-capi_bcea38f8f8aa2765"></a>
## `nc_finalize`

### Аргументы

Без аргументов.

```c
EXTERNL int nc_finalize ( void )
```

Эту function можно вызвать, чтобы заставить библиотеку очистить глобальную memory, чтобы средства проверки memory не сообщали об ошибках. Однако это не обязательно.

Завершите работу над библиотекой netCDF.

Эта function освобождает все внутренние ресурсы и завершает все внешние библиотеки, инициализированные nc_initialize(). После вызова этой function библиотеку можно повторно инициализировать, снова вызвав nc_initialize().

Если установлен ::NETCDF_ENABLE_ATEXIT_FINALIZE, эта function регистрируется с помощью atexit() и вызывается автоматически при выходе из программы.

Эту function можно безопасно вызывать более одного раза; последующие вызовы являются пустыми.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EXXX Во время финализации произошла ошибка.

см.: nc_initialize

**Форма вызова [`nc_finalize`](../document.lm2#L71523):**

```lm2
document\netcdf\netcdf\nc_finalize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nc_initialize.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/liblib/nc_initialize.c#L150) · [netcdf.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2161) · [netcdf.h:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2165)


<a id="method-capi_955e3e5d165f1f62"></a>
## `nc_free_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nelems` | `size_t` | Количество array символов в array. |
| `data` | `@@char` | pointer на array данных. |

```c
EXTERNL int nc_free_string ( size_t nelems , char * * data )
```

Когда вы читаете array instance строкового типа, библиотека выделяет место для хранения string в array (но не для самого array). В конечном итоге string должны быть освобождены, поэтому передайте pointer на array плюс количество элементов в array в эту function, когда вы закончите с данными, и она освободит все instance string. Вызывающий объект по-прежнему несет ответственность за освобождение самого array, если он был выделен динамически.

Свободное строковое пространство, выделенное библиотекой.

Когда вы читаете данные типа string array, библиотека выделяет место для хранения данных. Выделенные string должны быть освобождены, поэтому передайте в эту function pointer на array плюс количество элементов в array, когда вы закончите с данными, и она освободит выделенную строковую memory.

предупреждение: это не освобождает сам array верхнего уровня, а только string, на которые он указывает.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_free_string`](../document.lm2#L71475):**

```lm2
document\netcdf\netcdf\nc_free_string(input_nelems input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1302) · [netcdf.h:1831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1831) · [netcdf.h:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1840)


<a id="method-capi_74a7071b00924fa1"></a>
## `nc_free_vlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vl` | `@c.nc_vlen_t` | pointer на object vlen. |

```c
EXTERNL int nc_free_vlen ( nc_vlen_t * vl )
```

Эта function является частным случаем "nc_free_vlens", где nelem == 1.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_free_vlen`](../document.lm2#L71662):**

```lm2
document\netcdf\netcdf\nc_free_vlen(input_vl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L51) · [netcdf.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1858) · [netcdf.h:1860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1860)


<a id="method-capi_8a7bd71771cf02ac"></a>
## `nc_free_vlens`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nelems` | `size_t` | количество элементов в array. |
| `vlens` | `c.lmx_scientific_formats_netcdf_nc_vlen_t_a1211b3e01` | pointer на object vlen. |

```c
EXTERNL int nc_free_vlens ( size_t nelems , nc_vlen_t vlens [ ] )
```

Когда вы читаете array instance типа VLEN, библиотека выделяет место для хранения данных в каждом VLEN в array (но не в самом array). Эти данные VLEN в конечном итоге должны быть освобождены, поэтому передайте pointer на array плюс количество элементов в array в эту function, когда вы закончите с данными, и она освободит все instance VLEN. Вызывающий объект по-прежнему несет ответственность за освобождение самого array, если он был выделен динамически.

предупреждение: эта function работает только в том случае, если базовый type type vlen имеет фиксированный размер. Это означает, что это atomic type, за исключением NC_STRING, или NC_ENUM, или NC_OPAQUE, или NC_COMPOUND, где все field составного type сами имеют фиксированный размер.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_free_vlens`](../document.lm2#L71437):**

```lm2
document\netcdf\netcdf\nc_free_vlens(input_nelems input_vlens)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L14) · [netcdf.h:1842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1842) · [netcdf.h:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1856)


<a id="method-capi_0588944245a3d8da"></a>
## `nc_get_alignment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thresholdp` | `@int` | Возвращает текущий минимальный размер, к которому применяется alignment, или ноль. |
| `alignmentp` | `@int` | Возвращает текущее значение alignment или ноль. |

```c
EXTERNL int nc_get_alignment ( int * thresholdp , int * alignmentp )
```

Получить свойство глобального alignment

Предоставьте function get для получения информации о глобальном alignment данных.

function nc_get_alignment возвращает последние значения, установленные nc_set_alignment.  Если nc_set_alignment не был вызван, он возвращает значение 0 как для порога, так и для alignment.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Неверный ввод.

**Форма вызова [`nc_get_alignment`](../document.lm2#L71676):**

```lm2
document\netcdf\netcdf\nc_get_alignment(input_thresholdp input_alignmentp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddispatch.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L368) · [netcdf.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L636) · [netcdf.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L638)


<a id="method-capi_ec90447970c63479"></a>
## `nc_get_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att ( int ncid , int varid , const char * name , void * ip )
```

Чтение атрибута любого type.

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

Примечание. См. документацию по nc_get_att_string() для особого случая, когда memory должна быть явно освобождена.

<h1>Пример</h1>

Вот пример использования nc_get_att() из nc_test4/tst_vl.c, который создает атрибут VLEN, а затем использует nc_get_att() для его чтения.

**Пример из документации:**

```c
#define FILE_NAME "tst_vl.nc"
#define VLEN_NAME "vlen_name"
#define ATT_NAME "att_name"

      int ncid, typeid;
      nc_vlen_t data[DIM_LEN], data_in[DIM_LEN];
      ...

      if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
      if (nc_def_vlen(ncid, VLEN_NAME, NC_INT, &typeid)) ERR;
      ...
      if (nc_put_att(ncid, NC_GLOBAL, ATT_NAME, typeid, DIM_LEN, data)) ERR;
      if (nc_close(ncid)) ERR;

      ...
      if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
      if (nc_get_att(ncid, NC_GLOBAL, ATT_NAME, data_in)) ERR;
      ...
      if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_get_att`](../document.lm2#L66618):**

```lm2
document\netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L73) · [netcdf.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L848) · [netcdf.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L850)


<a id="method-capi_d0bb6a1b91793fc7"></a>
## `nc_get_att_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@double` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_double ( int ncid , int varid , const char * name , double * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_double`](../document.lm2#L66725):**

```lm2
document\netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L429) · [netcdf.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1206)


<a id="method-capi_3de94b188d5ef7d4"></a>
## `nc_get_att_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@float` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_float ( int ncid , int varid , const char * name , float * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_float`](../document.lm2#L66744):**

```lm2
document\netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L396) · [netcdf.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1199)


<a id="method-capi_f0633a4ea3210327"></a>
## `nc_get_att_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@int` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_int ( int ncid , int varid , const char * name , int * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_int`](../document.lm2#L66784):**

```lm2
document\netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L330) · [netcdf.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1185)


<a id="method-capi_ec36786a402d453f"></a>
## `nc_get_att_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@c.long` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_long ( int ncid , int varid , const char * name , long * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_long`](../document.lm2#L66646):**

```lm2
document\netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L363) · [netcdf.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1192)


<a id="method-capi_53c73747f21528fb"></a>
## `nc_get_att_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_longlong ( int ncid , int varid , const char * name , long long * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_longlong`](../document.lm2#L65871):**

```lm2
document\netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L561) · [netcdf.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1227)


<a id="method-capi_6328fb1c4aebce5b"></a>
## `nc_get_att_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_schar ( int ncid , int varid , const char * name , signed char * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_schar`](../document.lm2#L66356):**

```lm2
document\netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L231) · [netcdf.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1171)


<a id="method-capi_a99313390cdc41d8"></a>
## `nc_get_att_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@c.short` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_short ( int ncid , int varid , const char * name , short * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_short`](../document.lm2#L66687):**

```lm2
document\netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L297) · [netcdf.h:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1178)


<a id="method-capi_9956775815528f87"></a>
## `nc_get_att_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@@char` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_string ( int ncid , int varid , const char * name , char * * ip )
```

nc_get_att_string_example Пример

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Пример из документации:**

```c
#include <stdlib.h>
#include <stdio.h>
#include <string.h>

#include <netcdf.h>

void check(int stat) {
  if (stat != NC_NOERR) {
    printf("NetCDF error: %s\n", nc_strerror(stat));
    exit(1);
  }
}

int main(int argc, char ** argv) {
  int stat = 0;

  int ncid = 0;
  stat = nc_open("test.nc", NC_NOWRITE, &ncid); check(stat);

  int varid = 0;
  stat = nc_inq_varid(ncid, "variable", &varid); check(stat);

  size_t attlen = 0;
  stat = nc_inq_attlen(ncid, varid, "attribute", &attlen); check(stat);

  char **string_attr = (char**)malloc(attlen * sizeof(char*));
  memset(string_attr, 0, attlen * sizeof(char*));

  stat = nc_get_att_string(ncid, varid, "attribute", string_attr); check(stat);

  for (size_t k = 0; k < attlen; ++k) {
    printf("variable:attribute[%d] = %s\n", k, string_attr[k]);
  }

  stat = nc_free_string(attlen, string_attr); check(stat);

  free(string_attr);

  stat = nc_close(ncid); check(stat);

  return 0;
}
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_get_att_string`](../document.lm2#L66804):**

```lm2
document\netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L627) · [netcdf.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1157)


<a id="method-capi_8ef9a8dbf6087055"></a>
## `nc_get_att_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `@char` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_text ( int ncid , int varid , const char * name , char * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

Примечание. Обработка терминаторов NULL не указана в netCDF. Программы C могут записывать атрибуты с терминатором NULL или без него. Читатель должен узнать, использовались ли терминаторы NULL, и, если нет, добавить терминатор NULL при чтении текстовых атрибутов.

<h1>Пример</h1>

Вот пример использования nc_get_att_text() для чтения глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc.

В этом примере мы узнаем длину атрибута, чтобы можно было выделить array, добавив 1 на случай, если потребуется терминатор NULL. Затем мы принимаем меры предосторожности, присваивая последнему элементу array значение 0, чтобы NULL завершил string. Если терминатор NULL был записан с этим атрибутом, strlen(title) покажет правильную длину (количество символов перед первым терминатором NULL).

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     int  t_len;
     char *title;

        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_attlen (ncid, NC_GLOBAL, "title", &t_len);
     if (status != NC_NOERR) handle_error(status);

     title = (char *) malloc(t_len + 1);
     status = nc_get_att_text(ncid, NC_GLOBAL, "title", title);
     if (status != NC_NOERR) handle_error(status);
     title[t_len] = '\0';
        ...
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_get_att_text`](../document.lm2#L66706):**

```lm2
document\netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L150) · [netcdf.h:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1150)


<a id="method-capi_e698beff0b16c2a8"></a>
## `nc_get_att_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_ubyte ( int ncid , int varid , const char * name , unsigned char * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_ubyte`](../document.lm2#L66156):**

```lm2
document\netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L462) · [netcdf.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1906)


<a id="method-capi_febe2ac4a6da117b"></a>
## `nc_get_att_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_uchar ( int ncid , int varid , const char * name , unsigned char * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_uchar`](../document.lm2#L66167):**

```lm2
document\netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L264) · [netcdf.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1164)


<a id="method-capi_8147d1a8226717e6"></a>
## `nc_get_att_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_uint ( int ncid , int varid , const char * name , unsigned int * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_uint`](../document.lm2#L66095):**

```lm2
document\netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L528) · [netcdf.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1220)


<a id="method-capi_34b7c3a634759ab0"></a>
## `nc_get_att_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_ulonglong ( int ncid , int varid , const char * name , unsigned long long * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_ulonglong`](../document.lm2#L66030):**

```lm2
document\netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L594) · [netcdf.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1234)


<a id="method-capi_70e5a6c455b0500a"></a>
## `nc_get_att_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя атрибута. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | pointer, который получит array значений атрибута. Используйте nc_inq_attlen(), чтобы узнать длину. |

```c
EXTERNL int nc_get_att_ushort ( int ncid , int varid , const char * name , unsigned short * ip )
```

**Результат:** ::NC_NOERR для успеха.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверный вариант.
::NC_EBADNAME Плохое имя. См. `object_name`.
::NC_EINVAL Недопустимые parameter.
::NC_ENOTATT Невозможно найти атрибут.
::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
::NC_ENOMEM Недостаточно memory.
::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

**Форма вызова [`nc_get_att_ushort`](../document.lm2#L66114):**

```lm2
document\netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattget.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L495) · [netcdf.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1213)


<a id="method-capi_2a6fb5f72a644fa5"></a>
## `nc_get_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizep` | `@size_t` | pointer, который получает размер в byte для установки cache. Игнорируется, если NULL. |
| `nelemsp` | `@size_t` | pointer, который получает количество элементов, которые будут храниться в cache. Игнорируется, если NULL. |
| `preemptionp` | `@float` | pointer, который получает стратегию вытеснения (между 0 и 1). Игнорируется, если NULL. |

```c
EXTERNL int nc_get_chunk_cache ( size_t * sizep , size_t * nelemsp , float * preemptionp )
```

Получите размер cache, нелемы и политику вытеснения.

Получите текущие настройки cache фрагментов netCDF. Эти настройки можно изменить с помощью nc_set_chunk_cache(). Эта function не получает настройки из HDF5, она просто сообщает текущие настройки cache фрагментов netCDF.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_get_chunk_cache`](../document.lm2#L71420):**

```lm2
document\netcdf\netcdf\nc_get_chunk_cache(input_sizep input_nelemsp input_preemptionp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nc4cache.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L77) · [netcdf.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1034) · [netcdf.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1036)


<a id="method-capi_509d295909f9df1d"></a>
## `nc_get_meta_block_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sizep` | `@size_t` | В ответ текущий минимальный размер блока метаданных в byte или 0, если переопределение отключено. |

```c
EXTERNL int nc_get_meta_block_size ( size_t * sizep )
```

Получите глобальное свойство минимального размера блока метаданных HDF5.

Получите текущий глобальный минимальный размер блока метаданных HDF5.

Возвращает значение, последнее установленное nc_set_meta_block_size. Если nc_set_meta_block_size не вызывался или последний раз вызывался с размером 0, при возврате sizep устанавливается в 0.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_get_meta_block_size`](../document.lm2#L71700):**

```lm2
document\netcdf\netcdf\nc_get_meta_block_size(input_sizep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddispatch.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L450) · [netcdf.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L644) · [netcdf.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L646)


<a id="method-capi_80ad593fed319566"></a>
## `nc_get_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var ( int ncid , int varid , void * ip )
```

Прочитать всю переменную любого type.

**Native result:** `int`.

**Форма вызова [`nc_get_var`](../document.lm2#L69743):**

```lm2
document\netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L900) · [netcdf.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L902) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_a471243a43cccbbb"></a>
## `nc_get_var1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1 ( int ncid , int varid , const size_t * indexp , void * ip )
```

Прочитайте одно значение.

**Native result:** `int`.

**Форма вызова [`nc_get_var1`](../document.lm2#L67115):**

```lm2
document\netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L909) · [netcdf.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L911) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_65b2ee01a98d8ba4"></a>
## `nc_get_var1_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@double` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_double ( int ncid , int varid , const size_t * indexp , double * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_double`](../document.lm2#L67179):**

```lm2
document\netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1333) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_154cbf128e3297a4"></a>
## `nc_get_var1_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@float` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_float ( int ncid , int varid , const size_t * indexp , float * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_float`](../document.lm2#L67195):**

```lm2
document\netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1327) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_af34312d994bb2e9"></a>
## `nc_get_var1_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@int` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_int ( int ncid , int varid , const size_t * indexp , int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_int`](../document.lm2#L67211):**

```lm2
document\netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1315) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_50a04881e8545ff4"></a>
## `nc_get_var1_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@c.long` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_long ( int ncid , int varid , const size_t * indexp , long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_long`](../document.lm2#L67131):**

```lm2
document\netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1321) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ccade67a83b0b08e"></a>
## `nc_get_var1_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_longlong ( int ncid , int varid , const size_t * indexp , long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_longlong`](../document.lm2#L69387):**

```lm2
document\netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1356) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_820e0204f8611fad"></a>
## `nc_get_var1_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_schar ( int ncid , int varid , const size_t * indexp , signed char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_schar`](../document.lm2#L68290):**

```lm2
document\netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1300) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c5c05cab3bff13a3"></a>
## `nc_get_var1_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@c.short` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_short ( int ncid , int varid , const size_t * indexp , short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_short`](../document.lm2#L67147):**

```lm2
document\netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1308) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b76023b5b5fe675d"></a>
## `nc_get_var1_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_string ( int ncid , int varid , const size_t * indexp , char * * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_string`](../document.lm2#L67227):**

```lm2
document\netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1372) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f12d93e4c42a82ba"></a>
## `nc_get_var1_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_text ( int ncid , int varid , const size_t * indexp , char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_text`](../document.lm2#L67163):**

```lm2
document\netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1285) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7d2b02b2a4361f1b"></a>
## `nc_get_var1_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_ubyte ( int ncid , int varid , const size_t * indexp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_ubyte`](../document.lm2#L68422):**

```lm2
document\netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1912) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_dc8751494f569cee"></a>
## `nc_get_var1_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_uchar ( int ncid , int varid , const size_t * indexp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_uchar`](../document.lm2#L68430):**

```lm2
document\netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1292) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e681ca87d6ae1718"></a>
## `nc_get_var1_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_uint ( int ncid , int varid , const size_t * indexp , unsigned int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_uint`](../document.lm2#L68347):**

```lm2
document\netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1348) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ea9a22701d4ad59a"></a>
## `nc_get_var1_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_ulonglong ( int ncid , int varid , const size_t * indexp , unsigned long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_ulonglong`](../document.lm2#L69289):**

```lm2
document\netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1364) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_28509043defc9c5d"></a>
## `nc_get_var1_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var1_ushort ( int ncid , int varid , const size_t * indexp , unsigned short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var1_ushort`](../document.lm2#L68522):**

```lm2
document\netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1340) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0cfa80e658569fcf"></a>
## `nc_get_var_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `sizep` | `@size_t` | Здесь будет указан общий размер cache фрагментов необработанных данных в byte. `ignored_if_null`. |
| `nelemsp` | `@size_t` | Здесь будет указано количество слотов фрагментов в hash table cache фрагментов необработанных данных. `ignored_if_null`. |
| `preemptionp` | `@float` | Здесь будет размещено упреждение. Значение вытеснения находится в диапазоне от 0 до 1 включительно и указывает, сколько фрагментов, которые были полностью прочитаны, имеют преимущество для вытеснения. Значение 0 означает, что полностью прочитанные фрагменты обрабатываются так же, как и другие фрагменты (вытеснение строго соответствует LRU), а значение единицы означает, что полностью прочитанные фрагменты всегда вытесняются раньше других фрагментов. @ref ignored_if_null. |

```c
EXTERNL int nc_get_var_chunk_cache ( int ncid , int varid , size_t * sizep , size_t * nelemsp , float * preemptionp )
```

Получите размер cache для каждой переменной, нелемы и политику вытеснения.

Получите настройки cache фрагментов для каждой переменной из слоя HDF5. Эти настройки можно изменить с помощью nc_set_var_chunk_cache().

См. nc_set_chunk_cache() для полного обсуждения этих настроек.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.
::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
::NC_EINVAL Неверный ввод

**Форма вызова [`nc_get_var_chunk_cache`](../document.lm2#L70453):**

```lm2
document\netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1408) · [netcdf.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1043) · [netcdf.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1045)


<a id="method-capi_5bfe1173aa04125f"></a>
## `nc_get_var_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@double` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_double ( int ncid , int varid , double * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_double`](../document.lm2#L69999):**

```lm2
document\netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1797) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e499176b4a2eccae"></a>
## `nc_get_var_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@float` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_float ( int ncid , int varid , float * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_float`](../document.lm2#L70013):**

```lm2
document\netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1791) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fc94b88ea2f4b979"></a>
## `nc_get_var_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@int` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_int ( int ncid , int varid , int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_int`](../document.lm2#L70108):**

```lm2
document\netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1779) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_47bb6c12512e554c"></a>
## `nc_get_var_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@c.long` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_long ( int ncid , int varid , long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_long`](../document.lm2#L69828):**

```lm2
document\netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1785) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7a1a4eb4141ecbd2"></a>
## `nc_get_var_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_longlong ( int ncid , int varid , long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_longlong`](../document.lm2#L65852):**

```lm2
document\netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1815) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5358a5d57f6227b7"></a>
## `nc_get_var_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_schar ( int ncid , int varid , signed char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_schar`](../document.lm2#L69518):**

```lm2
document\netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1767) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_698b1a72ff375499"></a>
## `nc_get_var_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@c.short` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_short ( int ncid , int varid , short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_short`](../document.lm2#L69859):**

```lm2
document\netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1773) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4c13b5150ed48b72"></a>
## `nc_get_var_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_string ( int ncid , int varid , char * * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_string`](../document.lm2#L70336):**

```lm2
document\netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1827) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0a8e1f39cd7602d7"></a>
## `nc_get_var_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_text ( int ncid , int varid , char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_text`](../document.lm2#L69892):**

```lm2
document\netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1755) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2f8327af9bbf754a"></a>
## `nc_get_var_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_ubyte ( int ncid , int varid , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_ubyte`](../document.lm2#L69532):**

```lm2
document\netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1940) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_38f54e2d765bda83"></a>
## `nc_get_var_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_uchar ( int ncid , int varid , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_uchar`](../document.lm2#L69539):**

```lm2
document\netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1761) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e1a0c46b2b335657"></a>
## `nc_get_var_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_uint ( int ncid , int varid , unsigned int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_uint`](../document.lm2#L69553):**

```lm2
document\netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1809) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fa0821a90e7e11fd"></a>
## `nc_get_var_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_ulonglong ( int ncid , int varid , unsigned long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_ulonglong`](../document.lm2#L69591):**

```lm2
document\netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1821) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4e49869f7a046fd9"></a>
## `nc_get_var_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_var_ushort ( int ncid , int varid , unsigned short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_var_ushort`](../document.lm2#L69605):**

```lm2
document\netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1803) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_3331d2877bd62314"></a>
## `nc_get_vara`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , void * ip )
```

Прочитайте array значений.

**Native result:** `int`.

**Форма вызова [`nc_get_vara`](../document.lm2#L67599):**

```lm2
document\netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L918) · [netcdf.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L920) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9303683bf308d7f0"></a>
## `nc_get_vara_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@double` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , double * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_double`](../document.lm2#L68034):**

```lm2
document\netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1439) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_153347aea144ab65"></a>
## `nc_get_vara_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@float` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , float * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_float`](../document.lm2#L67739):**

```lm2
document\netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1431) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d15d238a9de600d7"></a>
## `nc_get_vara_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@int` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_int`](../document.lm2#L68737):**

```lm2
document\netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1415) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_29311d6659fbf454"></a>
## `nc_get_vara_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@c.long` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_long`](../document.lm2#L68795):**

```lm2
document\netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1423) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e6edffdf4b92f6bb"></a>
## `nc_get_vara_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_longlong`](../document.lm2#L68213):**

```lm2
document\netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1463) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_78a6d425402ab53d"></a>
## `nc_get_vara_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , signed char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_schar`](../document.lm2#L69351):**

```lm2
document\netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1399) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fb7d368498ebff92"></a>
## `nc_get_vara_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@c.short` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_short`](../document.lm2#L68173):**

```lm2
document\netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1407) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_490f42b1f5b34333"></a>
## `nc_get_vara_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , char * * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_string`](../document.lm2#L68755):**

```lm2
document\netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1479) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_14f1c0d75910d5ad"></a>
## `nc_get_vara_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_text`](../document.lm2#L67637):**

```lm2
document\netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1383) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_97337955dddadd26"></a>
## `nc_get_vara_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_ubyte`](../document.lm2#L67892):**

```lm2
document\netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1918) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d00c2940483953d1"></a>
## `nc_get_vara_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_uchar`](../document.lm2#L67901):**

```lm2
document\netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1391) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4c0b4d8ac3b6f187"></a>
## `nc_get_vara_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_uint`](../document.lm2#L68388):**

```lm2
document\netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1455) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_006e227b973fbd89"></a>
## `nc_get_vara_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_ulonglong`](../document.lm2#L67939):**

```lm2
document\netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1471) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_95dea61f39bff82a"></a>
## `nc_get_vara_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vara_ushort`](../document.lm2#L67802):**

```lm2
document\netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1447) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4458c297146ec4d4"></a>
## `nc_get_varm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , void * ip )
```

Чтение сопоставленных фрагментов array значений.

**Native result:** `int`.

**Форма вызова [`nc_get_varm`](../document.lm2#L67762):**

```lm2
document\netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L941) · [netcdf.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L943) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_65eca8f57e721b99"></a>
## `nc_get_varm_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@double` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , double * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_double`](../document.lm2#L68682):**

```lm2
document\netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1694) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_cb3fb1868cd5bc30"></a>
## `nc_get_varm_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@float` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , float * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_float`](../document.lm2#L67366):**

```lm2
document\netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1684) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_6bd5b192cf92721f"></a>
## `nc_get_varm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@int` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_int`](../document.lm2#L67580):**

```lm2
document\netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1664) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_067c28d5a699a2f3"></a>
## `nc_get_varm_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@c.long` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_long`](../document.lm2#L68972):**

```lm2
document\netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1674) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9378fae2c103d6ae"></a>
## `nc_get_varm_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_longlong`](../document.lm2#L68622):**

```lm2
document\netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1724) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5ece48cf4cf9cdd5"></a>
## `nc_get_varm_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , signed char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_schar`](../document.lm2#L68660):**

```lm2
document\netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1644) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_15a4540577edb28e"></a>
## `nc_get_varm_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@c.short` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_short`](../document.lm2#L68777):**

```lm2
document\netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1654) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_599fe5c498abfbc8"></a>
## `nc_get_varm_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_string`](../document.lm2#L69333):**

```lm2
document\netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1744) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_107aaa0b2bced2db"></a>
## `nc_get_varm_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_text`](../document.lm2#L67388):**

```lm2
document\netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1624) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_77df858f1fe6fa2a"></a>
## `nc_get_varm_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_ubyte`](../document.lm2#L69032):**

```lm2
document\netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1933) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_06d98ccb64ba8278"></a>
## `nc_get_varm_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_uchar`](../document.lm2#L69043):**

```lm2
document\netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1634) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_327b279bf2da909e"></a>
## `nc_get_varm_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_uint`](../document.lm2#L67659):**

```lm2
document\netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1714) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4ff5f4fe763c0a75"></a>
## `nc_get_varm_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_ulonglong`](../document.lm2#L68016):**

```lm2
document\netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1734) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b975e91eb6f251a3"></a>
## `nc_get_varm_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_varm_ushort`](../document.lm2#L67824):**

```lm2
document\netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1704) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e8141bdc3075ef89"></a>
## `nc_get_vars`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , void * ip )
```

Чтение фрагментов array значений.

**Native result:** `int`.

**Форма вызова [`nc_get_vars`](../document.lm2#L67680):**

```lm2
document\netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L929) · [netcdf.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L931) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e4caa6fa01973266"></a>
## `nc_get_vars_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@double` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , double * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_double`](../document.lm2#L69221):**

```lm2
document\netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1561) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1845a114802777ea"></a>
## `nc_get_vars_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@float` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , float * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_float`](../document.lm2#L68950):**

```lm2
document\netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1551) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d19971c7e7214344"></a>
## `nc_get_vars_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@int` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_int`](../document.lm2#L68862):**

```lm2
document\netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1531) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c13c95162afa149c"></a>
## `nc_get_vars_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@c.long` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_long`](../document.lm2#L67921):**

```lm2
document\netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1541) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_36a7308548d207f3"></a>
## `nc_get_vars_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_longlong`](../document.lm2#L69101):**

```lm2
document\netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1591) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_58d87e7f678ae7f5"></a>
## `nc_get_vars_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , signed char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_schar`](../document.lm2#L68310):**

```lm2
document\netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1511) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_347db1c0a940bbd1"></a>
## `nc_get_vars_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@c.short` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_short`](../document.lm2#L67619):**

```lm2
document\netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1521) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_04dde6303bfd1f60"></a>
## `nc_get_vars_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_string`](../document.lm2#L68054):**

```lm2
document\netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1611) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_82968208d987a89c"></a>
## `nc_get_vars_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `@char` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_text`](../document.lm2#L67289):**

```lm2
document\netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1491) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c9a4fbb445eaa706"></a>
## `nc_get_vars_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_ubyte`](../document.lm2#L67844):**

```lm2
document\netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1925) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_88360c96f22d26c3"></a>
## `nc_get_vars_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_uchar`](../document.lm2#L67854):**

```lm2
document\netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1501) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d7b6dd899aa1e69a"></a>
## `nc_get_vars_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned int * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_uint`](../document.lm2#L67309):**

```lm2
document\netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1581) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fc05a12022fe9283"></a>
## `nc_get_vars_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned long long * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_ulonglong`](../document.lm2#L67247):**

```lm2
document\netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1601) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_8d4803545d2cb362"></a>
## `nc_get_vars_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов. |

```c
EXTERNL int nc_get_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned short * ip )
```

**Native result:** `int`.

**Форма вызова [`nc_get_vars_ushort`](../document.lm2#L68600):**

```lm2
document\netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1571) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2cb7f0194e63ae30"></a>
## `nc_get_vlen_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `typeid1` | `int` | Типовой идентификатор VLEN. |
| `vlen_element` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на элемент VLEN. |
| `len` | `@size_t` | Длина элемента VLEN. |
| `data` | `@` | Данные VLEN. |

```c
EXTERNL int nc_get_vlen_element ( int ncid , int typeid1 , const void * vlen_element , size_t * len , void * data )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_get_vlen_element`](../document.lm2#L69504):**

```lm2
document\netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L158) · [netcdf.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L835)


<a id="method-capi_c0231d51edf9740a"></a>
## `nc_initialize`

### Аргументы

Без аргументов.

```c
EXTERNL int nc_initialize ( void )
```

Эту function можно вызвать, чтобы заставить библиотеку инициализировать себя. Однако это не обязательно.

**Native result:** `int`.

**Форма вызова [`nc_initialize`](../document.lm2#L71529):**

```lm2
document\netcdf\netcdf\nc_initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netcdf.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2156) · [netcdf.h:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2159)


<a id="method-capi_60a868c8ec5f6d35"></a>
## `nc_inq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `ndimsp` | `@int` | pointer на местоположение возвращаемого количества измерений, определенных для этого dataset netCDF. Игнорируется, если NULL. |
| `nvarsp` | `@int` | pointer на местоположение возвращаемого количества переменных, определенных для этого dataset netCDF. Игнорируется, если NULL. |
| `nattsp` | `@int` | pointer на местоположение возвращаемого количества глобальных атрибутов, определенных для этого dataset netCDF. Игнорируется, если NULL. |
| `unlimdimidp` | `@int` | pointer на местоположение возвращенного ID неограниченного размера, если таковой имеется для этого dataset netCDF. Если размер неограниченной длины не был определен, возвращается -1. Игнорируется, если NULL.  Если существует несколько неограниченных размеров (возможно только для файлов netCDF-4 ), для обратной совместимости возвращается только pointer на первый.  Если вы хотите их все, используйте nc_inq_unlimids(). |

```c
EXTERNL int nc_inq ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimidp )
```

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный ncid.

<h1>Пример</h1>

Вот пример использования nc_inq для получения информации о dataset netCDF с именем foo.nc:

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, ndims, nvars, ngatts, unlimdimid;
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq(ncid, &ndims, &nvars, &ngatts, &unlimdimid);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq`](../document.lm2#L70997):**

```lm2
document\netcdf\netcdf\nc_inq(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1620) · [netcdf.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1069)


<a id="method-capi_134d1bc1992ff74a"></a>
## `nc_inq_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | pointer на расположение возвращаемого атрибута \ref object_name. `ignored_if_null`. |
| `xtypep` | `@c.nc_type` | pointer на местоположение возвращаемого атрибута [datatype](https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type). \ref ignored_if_null. |
| `lenp` | `@size_t` | pointer на местоположение возвращаемого количества значений, хранящихся в данный момент в атрибуте. Для атрибутов type ::NC_CHAR не следует предполагать, что он включает в себя завершающий нулевой byte; это не так, если атрибут был сохранен без конечного нулевого byte, например, из программы FORTRAN. Прежде чем использовать значение в виде string C, убедитесь, что оно заканчивается нулем. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_att ( int ncid , int varid , const char * name , nc_type * xtypep , size_t * lenp )
```

Начать _att

nc_inq_att_example Пример

Вот пример использования nc_inq_att() для определения type и длины переменного атрибута с именем valid_range для переменной netCDF с именем rh и глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR ошибки нет.
::NC_EBADID некорректный ncid.
::NC_ENOTVAR некорректный varid.
::NC_EBADGRPID некорректный group ID.
::NC_EBADNAME некорректное имя.
::NC_ENOTATT attribute не найден.
::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
::NC_ENOMEM недостаточно memory.
::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     nc_type vr_type, t_type;
     size_t  vr_len, t_len;

        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_att (ncid, rh_id, "valid_range", &vr_type, &vr_len);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_att (ncid, NC_GLOBAL, "title", &t_type, &t_len);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_att`](../document.lm2#L65964):**

```lm2
document\netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L17) · [netcdf.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1116) · [netcdf.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1119)


<a id="method-capi_df6952c08ae1e43c"></a>
## `nc_inq_attid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `idp` | `@int` | pointer на местоположение возвращаемого номера атрибута, который указывает, какой это атрибут для этой переменной (или какой глобальный атрибут). Если вы уже знаете имя атрибута, знать его номер не очень полезно, поскольку для доступа к информации об атрибуте требуется его имя. |

```c
EXTERNL int nc_inq_attid ( int ncid , int varid , const char * name , int * idp )
```

nc_inq_attid_example Пример

Вот пример использования nc_inq_attid() из nc_test4/tst_vars2.c. В этом примере в файле создаются три атрибута. Затем его снова открывают и проверяют их IDs. Это будут 0, 1,  и 2 в том порядке, в котором атрибуты были записаны в файл.

**Результат:** ::NC_NOERR нет ошибок.
::NC_EBADID плохой NCID.
::NC_ENOTVAR плохой вариант.
::NC_EBADGRPID неверная группа ID.
::NC_EBADNAME неправильное имя.
::Атрибут NC_ENOTATT не найден.
::NC_ENOMEM недостаточно memory.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
     printf("**** testing fill value with three other attributes...");
     {
#define NUM_LEADERS 3
         char leader[NUM_LEADERS][NC_MAX_NAME + 1] = {"hair_length_of_strategoi",
                                                      "hair_length_of_Miltiades",
                                                      "hair_length_of_Darius_I"};
         short hair_length[NUM_LEADERS] = {3, 11, 4};
         short short_in;
         int a;

         if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
         if (nc_def_dim(ncid, DIM1_NAME, DIM1_LEN, &dimids[0])) ERR;
         if (nc_def_var(ncid, VAR_NAME, NC_BYTE, NUM_DIMS, dimids, &varid)) ERR;
         for (a = 0; a < NUM_LEADERS; a++)
            if (nc_put_att_short(ncid, varid, leader[a], NC_SHORT, 1, &hair_length[a])) ERR;
         if (nc_put_att_schar(ncid, varid, _FillValue, NC_BYTE, 1, &fill_value)) ERR;
         if (nc_close(ncid)) ERR;

         if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
         for (a = 0; a < NUM_LEADERS; a++)
         {
            ...
            if (nc_inq_attid(ncid, 0, leader[a], &attnum_in)) ERR;
            if (attnum_in != a) ERR;
         }

         if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_attid`](../document.lm2#L66766):**

```lm2
document\netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L95) · [netcdf.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1123)


<a id="method-capi_063563c6093871fa"></a>
## `nc_inq_attlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального или группового атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `lenp` | `@size_t` | pointer на местоположение возвращаемого количества значений, хранящихся в данный момент в атрибуте. Прежде чем использовать значение в виде string C, убедитесь, что оно заканчивается нулем. `ignored_if_null`. |

```c
EXTERNL int nc_inq_attlen ( int ncid , int varid , const char * name , size_t * lenp )
```

nc_inq_attlen_example Пример

Вот пример из nc_test4/tst_h_scalar.c, который проверяет атрибуты уже открытого файла netCDF. В этом коде проверяется длина двух атрибутов и оказывается 1.

**Результат:** ::NC_NOERR ошибки нет.
::NC_EBADID некорректный ncid.
::NC_ENOTVAR некорректный varid.
::NC_EBADGRPID некорректный group ID.
::NC_EBADNAME некорректное имя.
::NC_ENOTATT attribute не найден.
::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
::NC_ENOMEM недостаточно memory.
::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
int
check_attrs(int ncid, int obj)
{
    int attid;
    int natts = 0;
    size_t len;
    nc_type type;
    char *vlstr;
    char fixstr[10];
    int x;

    ...
    if (nc_inq_attlen(ncid, obj, VSTR_ATT1_NAME, &len)) ERR_GOTO;
    if (len != 1) ERR_GOTO;
    ...
    if (nc_inq_attlen(ncid, obj, VSTR_ATT2_NAME, &len)) ERR_GOTO;
    if (len != 1) ERR_GOTO;

```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_attlen`](../document.lm2#L66826):**

```lm2
document\netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L366) · [netcdf.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1129)


<a id="method-capi_9f7f07c4ca4727eb"></a>
## `nc_inq_attname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального атрибута. |
| `attnum` | `int` | Номер атрибута. Атрибуты каждой переменной пронумерованы от 0 (первый атрибут) до natts-1, где natts — это количество атрибутов переменной, возвращаемое вызовом nc_inq_varnatts(). |
| `name` | `@char` | pointer на расположение возвращаемого атрибута \ref object_name. |

```c
EXTERNL int nc_inq_attname ( int ncid , int varid , int attnum , char * name )
```

nc_inq_attname_example Пример

Вот пример из nc_test4/tst_atts3.c: в файл добавляется переменная каждого type с именами из array 'names'. Затем файл открывается повторно и в цикле for проверяются имена атрибутов.

**Результат:** ::NC_NOERR ошибки нет.
::NC_EBADID некорректный ncid.
::NC_ENOTVAR некорректный varid.
::NC_EBADGRPID некорректный group ID.
::NC_EBADNAME некорректное имя.
::NC_ENOTATT attribute не найден.
::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
::NC_ENOMEM недостаточно memory.
::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
#define NUM_ATTS 8
#define ATT_MAX_NAME 25
int
tst_att_ordering(int cmode)
{
   int ncid;
   char name[NUM_ATTS][ATT_MAX_NAME + 1] = {"Gc", "Gb", "Gs", "Gi", "Gf",
					    "Gd", "Gatt-name-dashes", "Gatt.name.dots"};
   int len[NUM_ATTS] = {0, 2, 3, 3, 3, 3, 1, 1};
   signed char b[2] = {-128, 127};
   short s[3] = {-32768, 0, 32767};
   int i[3] = {42, 0, -42};
   float f[3] = {42.0, -42.0, 42.0};
   double d[3] = {420.0, -420.0, 420.0};
   int att_name_dashes = -1, att_name_dots = -2;
   char name_in[NC_MAX_NAME];
   int j;

   if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
   ...
   if (nc_put_att_text(ncid, NC_GLOBAL, name[0], len[0], NULL)) ERR;
   if (nc_put_att_schar(ncid, NC_GLOBAL, name[1], NC_BYTE, len[1], b)) ERR;
   if (nc_put_att_short(ncid, NC_GLOBAL, name[2], NC_SHORT, len[2], s)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[3], NC_INT, len[3], i)) ERR;
   if (nc_put_att_float(ncid, NC_GLOBAL, name[4], NC_FLOAT, len[4], f)) ERR;
   if (nc_put_att_double(ncid, NC_GLOBAL, name[5], NC_DOUBLE, len[5], d)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[6], NC_INT, len[6], &att_name_dashes)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[7], NC_INT, len[7], &att_name_dots)) ERR;
   if (nc_close(ncid)) ERR;

   ...
   if (nc_open(FILE_NAME, 0, &ncid)) ERR;
   for (j = 0; j < NUM_ATTS; j++)
   {
      if (nc_inq_attname(ncid, NC_GLOBAL, j, name_in)) ERR;
      if (strcmp(name_in, name[j])) ERR;
   }

   if (nc_close(ncid)) ERR;

```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_attname`](../document.lm2#L69719):**

```lm2
document\netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L172) · [netcdf.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1132)


<a id="method-capi_d1e231228cbede5c"></a>
## `nc_inq_atttype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального или группового атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtypep` | `@c.nc_type` | pointer на местоположение возвращаемого атрибута [datatype](https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type). |

```c
EXTERNL int nc_inq_atttype ( int ncid , int varid , const char * name , nc_type * xtypep )
```

nc_inq_atttype_example Пример

Вот пример из nc_test4/tst_h_refs.c. В этом примере открыт файл с integer атрибутом. Его type подтвержден как NC_INT.

**Результат:** ::NC_NOERR ошибки нет.
::NC_EBADID некорректный ncid.
::NC_ENOTVAR некорректный varid.
::NC_EBADGRPID некорректный group ID.
::NC_EBADNAME некорректное имя.
::NC_ENOTATT attribute не найден.
::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
::NC_ENOMEM недостаточно memory.
::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
    printf("*** Checking accessing file through netCDF-4 API...");
    {
	int ncid, varid, attid;
	nc_type type;

	if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
        ...
	if (nc_inq_atttype(ncid, NC_GLOBAL, INT_ATT_NAME, &type)) ERR;
	if (type != NC_INT) ERR;

```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_atttype`](../document.lm2#L66668):**

```lm2
document\netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L309) · [netcdf.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1126)


<a id="method-capi_8827463b4d15fc24"></a>
## `nc_inq_base_pe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл и группа ID. |
| `pe` | `@int` | pointer для базы PE. |

```c
EXTERNL int nc_inq_base_pe ( int ncid , int * pe )
```

Изучите базу PE.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Передан неверный ncid.

устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Края давно нет, и этот призыв теперь бессмыслен. Значение, возвращаемое для pe, всегда равно 0.

**Форма вызова [`nc_inq_base_pe`](../document.lm2#L70786):**

```lm2
document\netcdf\netcdf\nc_inq_base_pe(input_ncid input_pe)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1512) · [netcdf.h:1987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1987)


<a id="method-capi_02bd18884575dc28"></a>
## `nc_inq_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `name` | `@char` | Возвращен `object_name` составного type. \ref ignored_if_null. |
| `sizep` | `@size_t` | Возвращаемый размер составного type в byte. `ignored_if_null`. |
| `nfieldsp` | `@size_t` | Здесь будет размещено количество field составного type. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound ( int ncid , nc_type xtype , char * name , size_t * sizep , size_t * nfieldsp )
```

Получите имя, размер и количество field в составном type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound`](../document.lm2#L65805):**

```lm2
document\netcdf\netcdf\nc_inq_compound(input_ncid input_xtype input_name input_sizep input_nfieldsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L151) · [netcdf.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L753) · [netcdf.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L755)


<a id="method-capi_2c0a321b6a32f2cb"></a>
## `nc_inq_compound_field`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `name` | `@char` | Возвратил `object_name` field. \ref ignored_if_null. |
| `offsetp` | `@size_t` | pointer, который получит offset field. \ref ignored_if_null. |
| `field_typeidp` | `@c.nc_type` | pointer, который получит typeid field. `ignored_if_null`. |
| `ndimsp` | `@int` | pointer, который получит количество измерений field. `ignored_if_null`. |
| `dim_sizesp` | `@int` | pointer, который будет получать размеры field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_field ( int ncid , nc_type xtype , int fieldid , char * name , size_t * offsetp , nc_type * field_typeidp , int * ndimsp , int * dim_sizesp )
```

Учитывая xtype и fieldid, получите всю информацию об этом.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_field`](../document.lm2#L65501):**

```lm2
document\netcdf\netcdf\nc_inq_compound_field(input_ncid input_xtype input_fieldid input_name input_offsetp input_field_typeidp input_ndimsp input_dim_sizesp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L254) · [netcdf.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L770) · [netcdf.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L772)


<a id="method-capi_dbb5c725bbf61d55"></a>
## `nc_inq_compound_fielddim_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `dim_sizes` | `@int` | pointer, который будет получать размеры field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fielddim_sizes ( int ncid , nc_type xtype , int fieldid , int * dim_sizes )
```

Учитывая xtype и fieldid, получите размеры измерений для этого field. Пользователь должен выделить storage для dim_sizes.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fielddim_sizes`](../document.lm2#L65521):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fielddim_sizes(input_ncid input_xtype input_fieldid input_dim_sizes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L422) · [netcdf.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L802) · [netcdf.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L805)


<a id="method-capi_1932aab50827f7b0"></a>
## `nc_inq_compound_fieldindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` field. `ignored_if_null`. |
| `fieldidp` | `@int` | pointer, который получит index именованного field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldindex ( int ncid , nc_type xtype , const char * name , int * fieldidp )
```

Учитывая xtype и имя, получите fieldid.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fieldindex`](../document.lm2#L65308):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldindex(input_ncid input_xtype input_name input_fieldidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L454) · [netcdf.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L781) · [netcdf.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L783)


<a id="method-capi_284a4a419836baf3"></a>
## `nc_inq_compound_fieldname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `name` | `@char` | Возвратил `object_name` field. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_fieldname ( int ncid , nc_type xtype , int fieldid , char * name )
```

Учитывая typeid и fieldid, получите имя.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fieldname`](../document.lm2#L65409):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldname(input_ncid input_xtype input_fieldid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L300) · [netcdf.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L776) · [netcdf.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L778)


<a id="method-capi_5dd4fa198932f6e2"></a>
## `nc_inq_compound_fieldndims`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `ndimsp` | `@int` | pointer, который получит количество измерений field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldndims ( int ncid , nc_type xtype , int fieldid , int * ndimsp )
```

Учитывая xtype и fieldid, получите количество измерений для этого field (скаляры — 0).

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fieldndims`](../document.lm2#L65539):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldndims(input_ncid input_xtype input_fieldid input_ndimsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L392) · [netcdf.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L796) · [netcdf.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L799)


<a id="method-capi_84f872b9aab055e9"></a>
## `nc_inq_compound_fieldoffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `offsetp` | `@size_t` | pointer, который получит offset field. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_fieldoffset ( int ncid , nc_type xtype , int fieldid , size_t * offsetp )
```

Учитывая xtype и fieldid, получите offset.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fieldoffset`](../document.lm2#L65558):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldoffset(input_ncid input_xtype input_fieldid input_offsetp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L332) · [netcdf.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L786) · [netcdf.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L788)


<a id="method-capi_93b2711016c43f97"></a>
## `nc_inq_compound_fieldtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `fieldid` | `int` | Индексный номер, начинающийся с нуля, определяющий field составного type. |
| `field_typeidp` | `@c.nc_type` | pointer, который получит typeid field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldtype ( int ncid , nc_type xtype , int fieldid , nc_type * field_typeidp )
```

Учитывая xtype и fieldid, получите type этого field.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_fieldtype`](../document.lm2#L65390):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldtype(input_ncid input_xtype input_fieldid input_field_typeidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L362) · [netcdf.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L791) · [netcdf.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L793)


<a id="method-capi_8d039cb798dfd153"></a>
## `nc_inq_compound_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `name` | `@char` | Возвращен `object_name` составного type. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_name ( int ncid , nc_type xtype , char * name )
```

Получить имя составного type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_name`](../document.lm2#L65622):**

```lm2
document\netcdf\netcdf\nc_inq_compound_name(input_ncid input_xtype input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L185) · [netcdf.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L758) · [netcdf.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L760)


<a id="method-capi_450c277f1ebd0c3f"></a>
## `nc_inq_compound_nfields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `nfieldsp` | `@size_t` | Здесь будет размещено количество field составного type. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_nfields ( int ncid , nc_type xtype , size_t * nfieldsp )
```

Получите количество field в этом составном type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_nfields`](../document.lm2#L65822):**

```lm2
document\netcdf\netcdf\nc_inq_compound_nfields(input_ncid input_xtype input_nfieldsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L231) · [netcdf.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L766) · [netcdf.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L768)


<a id="method-capi_0ca9c5eb5fd63b37"></a>
## `nc_inq_compound_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `sizep` | `@size_t` | Возвращаемый размер составного type в byte. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_size ( int ncid , nc_type xtype , size_t * sizep )
```

Получите размер составного type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_compound_size`](../document.lm2#L65838):**

```lm2
document\netcdf\netcdf\nc_inq_compound_size(input_ncid input_xtype input_sizep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L208) · [netcdf.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L762) · [netcdf.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L764)


<a id="method-capi_1ff737fffd18c663"></a>
## `nc_inq_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `dimid` | `int` | Размерность ID из предыдущего вызова nc_inq_dimid() или nc_def_dim(). |
| `name` | `@char` | Возвращаемое имя измерения. Вызывающая сторона должна выделить место для возвращаемого имени. Максимально возможная длина имени измерения в символах задается предопределенной константой ::NC_MAX_NAME. (Здесь не учитывается нулевой терминатор, поэтому объявите размер вашего array NC_MAX_NAME+1). . Возвращаемый array символов будет завершаться нулем. |
| `lenp` | `@size_t` | pointer на местоположение возвращаемой длины размера. Для неограниченного измерения это количество записей, записанных на данный момент. |

```c
EXTERNL int nc_inq_dim ( int ncid , int dimid , char * name , size_t * lenp )
```

Найдите имя и длину измерения.

Длина неограниченного измерения, если таковое имеется, равна количеству записей, записанных на данный момент.

nc_inq_dim_example Пример

Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимый ID.
::NC_EBADDIM Недопустимый размер ID или имя.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_dim`](../document.lm2#L69985):**

```lm2
document\netcdf\netcdf\nc_inq_dim(input_ncid input_dimid input_name input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L161) · [netcdf.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1104)


<a id="method-capi_f95cea5fd37bbe92"></a>
## `nc_inq_dimid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя измерения. |
| `idp` | `@int` | pointer, в котором будет храниться размер ID. |

```c
EXTERNL int nc_inq_dimid ( int ncid , const char * name , int * idp )
```

Найдите ID размера по названию.

function nc_inq_dimid возвращает (в качестве argument) ID измерения netCDF, учитывая имя измерения. Если ndims — это количество измерений, определенных для dataset netCDF, каждое измерение имеет ID между 0 и ndims-1.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимый ID.
::NC_EBADDIM Недопустимый размер ID.

**Форма вызова [`nc_inq_dimid`](../document.lm2#L64971):**

```lm2
document\netcdf\netcdf\nc_inq_dimid(input_ncid input_name input_idp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L130) · [netcdf.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1101)


<a id="method-capi_acfc975fd2a3b7f1"></a>
## `nc_inq_dimids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid рассматриваемой группы. |
| `ndims` | `@int` | [out] pointer на memory, содержащую количество димидов, связанных с группой. |
| `dimids` | `@int` | [out] pointer на memory, содержащую количество измерений, связанных с группой. |
| `include_parents` | `int` | [in] Если ненулевое значение, также просматриваются родительские группы. |

```c
EXTERNL int nc_inq_dimids ( int ncid , int * ndims , int * dimids , int include_parents )
```

Найдите все димиды для локации. При этом будут найдены все измерения в группе или любом из ее родителей.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_dimids`](../document.lm2#L70953):**

```lm2
document\netcdf\netcdf\nc_inq_dimids(input_ncid input_ndims input_dimids input_include_parents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L215) · [netcdf.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L705) · [netcdf.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L708)


<a id="method-capi_23dfbdd1c1a18237"></a>
## `nc_inq_dimlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `dimid` | `int` | Размерность ID из предыдущего вызова nc_inq_dimid() или nc_def_dim(). |
| `lenp` | `@size_t` | pointer, в котором будет храниться длина. |

```c
EXTERNL int nc_inq_dimlen ( int ncid , int dimid , size_t * lenp )
```

Найдите длину измерения.

Длина неограниченного измерения, если таковое имеется, равна количеству записей, записанных на данный момент.

nc_inq_dim_example3 Пример

Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимый ID.
::NC_EBADDIM Недопустимый размер ID или имя.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_dimlen`](../document.lm2#L70353):**

```lm2
document\netcdf\netcdf\nc_inq_dimlen(input_ncid input_dimid input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L419) · [netcdf.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1110)


<a id="method-capi_b5ac0c795e290872"></a>
## `nc_inq_dimname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `dimid` | `int` | Размерность ID из предыдущего вызова nc_inq_dimid() или nc_def_dim(). |
| `name` | `@char` | Возвращаемое имя измерения. Вызывающая сторона должна выделить место для возвращаемого имени. Максимально возможная длина имени измерения в символах задается предопределенной константой ::NC_MAX_NAME. (Это не включает нулевой терминатор, поэтому объявите свой array размером NC_MAX_NAME+1). . Возвращаемый array символов будет завершаться нулем. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_dimname ( int ncid , int dimid , char * name )
```

Узнайте название измерения.

nc_inq_dim_example2 Пример

Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимый ID.
::NC_EBADDIM Недопустимый размер ID или имя.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_dimname`](../document.lm2#L69879):**

```lm2
document\netcdf\netcdf\nc_inq_dimname(input_ncid input_dimid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L359) · [netcdf.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1107)


<a id="method-capi_a7eb2eaed65a7fdd"></a>
## `nc_inq_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Введите идентификатор, о котором нужно узнать. |
| `name` | `@char` | Сюда будет скопировано значение type `object_name`. \ref ignored_if_null. |
| `base_nc_typep` | `@c.nc_type` | Typeid, если это базовый type перечисления.\ref ignored_if_null. |
| `base_sizep` | `@size_t` | pointer, который получит размер в byte базового type. `ignored_if_null`. |
| `num_membersp` | `@size_t` | pointer, который получит количество member, определенных для этого type перечисления. `ignored_if_null`. |

```c
EXTERNL int nc_inq_enum ( int ncid , nc_type xtype , char * name , nc_type * base_nc_typep , size_t * base_sizep , size_t * num_membersp )
```

Получите информацию о type перечисления: его имя, базовый type и количество определенных member.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_enum`](../document.lm2#L65646):**

```lm2
document\netcdf\netcdf\nc_inq_enum(input_ncid input_xtype input_name input_base_nc_typep input_base_sizep input_num_membersp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [denum.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L81) · [netcdf.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L866) · [netcdf.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L869)


<a id="method-capi_cfa299fabc452bd3"></a>
## `nc_inq_enum_ident`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid type перечисления. |
| `value` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | Стоимость интереса. |
| `identifier` | `@char` | Сюда будет скопирован идентификатор (`object_name`) этого значения; ignored_if_null. |

```c
EXTERNL int nc_inq_enum_ident ( int ncid , nc_type xtype , long long value , char * identifier )
```

Если значение равно нулю и соответствующий идентификатор отсутствует, верните _UNDEFINED.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_enum_ident`](../document.lm2#L65103):**

```lm2
document\netcdf\netcdf\nc_inq_enum_ident(input_ncid input_xtype input_value input_identifier)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [denum.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L149) · [netcdf.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L880) · [netcdf.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L884)


<a id="method-capi_49a95f21947059f5"></a>
## `nc_inq_enum_member`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid type перечисления. |
| `idx` | `int` | Указатель участника, о котором нужно узнать. |
| `name` | `@char` | Сюда будет скопирован идентификатор (`object_name`) этого участника. `ignored_if_null`. |
| `value` | `@` | Значение этого member будет скопировано сюда. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_enum_member ( int ncid , nc_type xtype , int idx , char * name , void * value )
```

Получите информацию об member перечисления: имя и значение. Размер имени будет <= NC_MAX_NAME.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_enum_member`](../document.lm2#L65449):**

```lm2
document\netcdf\netcdf\nc_inq_enum_member(input_ncid input_xtype input_idx input_name input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [denum.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L118) · [netcdf.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L872) · [netcdf.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L875)


<a id="method-capi_cff2cfe399a5d19a"></a>
## `nc_inq_filter_avail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | ID файла, для которого требуется список фильтров |
| `id` | `unsigned` | интересующий идентификатор фильтра |

```c
EXTERNL int nc_inq_filter_avail ( int ncid , unsigned id )
```

Посмотрите, доступен ли фильтр

Проверьте, доступен ли фильтр. Предпочел бы вернуть список всех доступных фильтров, но HDF5 не поддерживает такую ​​возможность.

**Результат:** NC_NOERR, если фильтр доступен. NC_EBADID, если ncid недействителен. NC_ENOFILTER, если фильтр недоступен.

**Форма вызова [`nc_inq_filter_avail`](../document.lm2#L71230):**

```lm2
document\netcdf\netcdf\nc_inq_filter_avail(input_ncid input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L195) · [netcdf_filter.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L97) · [netcdf_filter.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L98)


<a id="method-capi_f41b490b149467c2"></a>
## `nc_inq_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `formatp` | `@int` | pointer на местоположение возвращаемой версии format, одна из NC_FORMAT_CLASSIC, NC_FORMAT_64BIT_OFFSET, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, NC_FORMAT_NETCDF4_CLASSIC.. |

```c
EXTERNL int nc_inq_format ( int ncid , int * formatp )
```

Добавлен 3.6.1  для возврата format файла netCDF.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Передан неверный ncid.

**Форма вызова [`nc_inq_format`](../document.lm2#L70719):**

```lm2
document\netcdf\netcdf\nc_inq_format(input_ncid input_formatp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1559) · [netcdf.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1087) · [netcdf.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1089)


<a id="method-capi_e8920bac6d220f01"></a>
## `nc_inq_format_extended`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `formatp` | `@int` | pointer на местоположение возвращаемого истинного format. |
| `modep` | `@int` | pointer на расположение возвращаемых flag режима.  Обратитесь к фактическому списку в файле netcdf.h, чтобы увидеть текущий определенный набор. |

```c
EXTERNL int nc_inq_format_extended ( int ncid , int * formatp , int * modep )
```

Добавлен в 4.3.1  для возврата дополнительной информации о format.

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный ncid.

**Форма вызова [`nc_inq_format_extended`](../document.lm2#L70851):**

```lm2
document\netcdf\netcdf\nc_inq_format_extended(input_ncid input_formatp input_modep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1585) · [netcdf.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1091) · [netcdf.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1093)


<a id="method-capi_27ff7e229bf19c25"></a>
## `nc_inq_grp_full_ncid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid файла. |
| `full_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Полное название рассматриваемой группы. |
| `grp_ncid` | `@int` | [out] pointer на memory, содержащую идентификатор всей рассматриваемой группы. |

```c
EXTERNL int nc_inq_grp_full_ncid ( int ncid , const char * full_name , int * grp_ncid )
```

По полному имени и ncid найдите группу ncid.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOGRP Группа не найдена.
::NC_ENOMEM Недостаточно memory.
::NC_EINVAL Требуется имя.

**Форма вызова [`nc_inq_grp_full_ncid`](../document.lm2#L64923):**

```lm2
document\netcdf\netcdf\nc_inq_grp_full_ncid(input_ncid input_full_name input_grp_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L175) · [netcdf.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L697) · [netcdf.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L699)


<a id="method-capi_44e1c8ab7609fc43"></a>
## `nc_inq_grp_ncid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid файла. |
| `grp_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Имя рассматриваемой группы. |
| `grp_ncid` | `@int` | [out] pointer на memory, содержащую идентификатор рассматриваемой группы. |

```c
EXTERNL int nc_inq_grp_ncid ( int ncid , const char * grp_name , int * grp_ncid )
```

Учитывая имя и родительский ncid, найдите группу ncid.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_ENOGRP Группа не найдена.

примечание: {Это имеет ту же семантику, что и nc_inq_ncid}

**Форма вызова [`nc_inq_grp_ncid`](../document.lm2#L64939):**

```lm2
document\netcdf\netcdf\nc_inq_grp_ncid(input_ncid input_grp_name input_grp_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L155) · [netcdf.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L693) · [netcdf.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L695)


<a id="method-capi_d9ad510360e74f23"></a>
## `nc_inq_grp_parent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid рассматриваемой группы. |
| `parent_ncid` | `@int` | [out] pointer на memory, содержащую идентификатор родительского элемента рассматриваемой группы. |

```c
EXTERNL int nc_inq_grp_parent ( int ncid , int * parent_ncid )
```

Учитывая ncid, найдите ncid его родительской группы.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOGRP Родительская группа отсутствует (т. е. задана корневая группа).

**Форма вызова [`nc_inq_grp_parent`](../document.lm2#L70773):**

```lm2
document\netcdf\netcdf\nc_inq_grp_parent(input_ncid input_parent_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L137) · [netcdf.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L689) · [netcdf.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L691)


<a id="method-capi_ef1978ed25729772"></a>
## `nc_inq_grpname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid файла или родительской группы. |
| `name` | `@char` | [out] Имя группы, связанное с идентификатором. |

```c
EXTERNL int nc_inq_grpname ( int ncid , char * name )
```

Учитывая лоцид, найдите название группы. (Корневая группа называется "/".)

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_grpname`](../document.lm2#L70664):**

```lm2
document\netcdf\netcdf\nc_inq_grpname(input_ncid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L84) · [netcdf.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L676) · [netcdf.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L678)


<a id="method-capi_b1d5cb444dbbd452"></a>
## `nc_inq_grpname_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid файла или родительской группы. |
| `lenp` | `@size_t` | [out] pointer на memory для хранения длины полного имени. |
| `full_name` | `@char` | [out] pointer на memory для хранения полного имени группы, включая корневую/родительскую. |

```c
EXTERNL int nc_inq_grpname_full ( int ncid , size_t * lenp , char * full_name )
```

Учитывая ncid, найдите полное имя и длину полного имени. (Корневая группа называется "/" и имеет длину 1.)

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOMEM Недостаточно memory.

**Форма вызова [`nc_inq_grpname_full`](../document.lm2#L71090):**

```lm2
document\netcdf\netcdf\nc_inq_grpname_full(input_ncid input_lenp input_full_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L101) · [netcdf.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L680) · [netcdf.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L683)


<a id="method-capi_5907fcd5bdcf6aaa"></a>
## `nc_inq_grpname_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid рассматриваемой группы. |
| `lenp` | `@size_t` | [out] pointer на memory, содержащую длину имени рассматриваемой группы. |

```c
EXTERNL int nc_inq_grpname_len ( int ncid , size_t * lenp )
```

Учитывая ncid, найдите len полного имени.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOMEM Недостаточно memory.

**Форма вызова [`nc_inq_grpname_len`](../document.lm2#L71059):**

```lm2
document\netcdf\netcdf\nc_inq_grpname_len(input_ncid input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L121) · [netcdf.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L685) · [netcdf.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L687)


<a id="method-capi_d5e7218152d80b23"></a>
## `nc_inq_grps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid файла или родительской группы. |
| `numgrps` | `@int` | [out] pointer на memory для хранения количества групп. |
| `ncids` | `@int` | [out] pointer на memory для хранения ncid для каждой группы. |

```c
EXTERNL int nc_inq_grps ( int ncid , int * numgrps , int * ncids )
```

Учитывая идентификатор местоположения, верните количество содержащихся в нем групп и array их лоцидов.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_grps`](../document.lm2#L70881):**

```lm2
document\netcdf\netcdf\nc_inq_grps(input_ncid input_numgrps input_ncids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L66) · [netcdf.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L671) · [netcdf.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L674)


<a id="method-capi_9a20060c44cb1494"></a>
## `nc_inq_libvers`

### Аргументы

Без аргументов.

```c
EXTERNL const char * nc_inq_libvers ( void )
```

Верните версию библиотеки.

**Результат:** короткая string, содержащая информацию о версии библиотеки.

**Форма вызова [`nc_inq_libvers`](../document.lm2#L71512):**

```lm2
document\netcdf\netcdf\nc_inq_libvers()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [derror.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L20) · [netcdf.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L620)


<a id="method-capi_1f5b04e95649ad17"></a>
## `nc_inq_natts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `nattsp` | `@int` | pointer, куда будет записано количество глобальных или групповых атрибутов. `ignored_if_null`. |

```c
EXTERNL int nc_inq_natts ( int ncid , int * nattsp )
```

nc_inq_natts_example Пример

Вот пример из nc_test4/tst_vars.c:

**Результат:** ::NC_NOERR нет ошибок.
::NC_EBADID плохой NCID.
::NC_EBADGRPID плохая группа ID.

**Пример из документации:**

```c
     #include <netcdf.h>
     ...
int
check_4D_example(char *file_name, int expected_format)
{
   int ncid;
   int format, ndims_in, nvars_in, natts_in;
   ...

   if (nc_open(file_name, 0, &ncid)) ERR;
   ...
   if (nc_inq_natts(ncid, &natts_in)) ERR;
   if (natts_in != 0) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_natts`](../document.lm2#L70733):**

```lm2
document\netcdf\netcdf\nc_inq_natts(input_ncid input_nattsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattinq.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L263) · [netcdf.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1078)


<a id="method-capi_abfc6c2d0476f6b6"></a>
## `nc_inq_ncid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Действительный файл или группа ncid. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Имя запрашиваемой группы. |
| `grp_ncid` | `@int` | [out] pointer на memory для хранения группы ncid. |

```c
EXTERNL int nc_inq_ncid ( int ncid , const char * name , int * grp_ncid )
```

Учитывая ncid и имя группы (NULL получает корневую группу), верните locid.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_ENOGRP Группа не найдена.

**Форма вызова [`nc_inq_ncid`](../document.lm2#L64955):**

```lm2
document\netcdf\netcdf\nc_inq_ncid(input_ncid input_name input_grp_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L46) · [netcdf.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L666) · [netcdf.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L669)


<a id="method-capi_ce1e2b60932617d0"></a>
## `nc_inq_ndims`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `ndimsp` | `@int` | pointer, куда будет записано количество измерений. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_ndims ( int ncid , int * ndimsp )
```

Найдите количество измерений.

В файле классической модели netCDF эта function возвращает количество определенных измерений. В файле netCDF-4/HDF5  эта function возвращает количество измерений, доступных в группе, указанной ncid, которое может быть меньше общего количества измерений в файле. В файле netCDF-4/HDF5  размеры находятся во всех подгруппах, подподгруппах и т. д.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недействительный ID.

**Форма вызова [`nc_inq_ndims`](../document.lm2#L70747):**

```lm2
document\netcdf\netcdf\nc_inq_ndims(input_ncid input_ndimsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L294) · [netcdf.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1072)


<a id="method-capi_39d1e2b9b731cc3e"></a>
## `nc_inq_nvars`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл и группа ID. |
| `nvarsp` | `@int` | pointer, получающий количество переменных. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_nvars ( int ncid , int * nvarsp )
```

Узнайте количество переменных в файле или группе.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_nvars`](../document.lm2#L70760):**

```lm2
document\netcdf\netcdf\nc_inq_nvars(input_ncid input_nvarsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1673) · [netcdf.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1075)


<a id="method-capi_523bfb96cafe9a3d"></a>
## `nc_inq_opaque`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Введите идентификатор, о котором нужно узнать. |
| `name` | `@char` | Сюда будет скопирован `object_name` этого type. `ignored_if_null`. |
| `sizep` | `@size_t` | Сюда будет скопирован размер шрифта. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_opaque ( int ncid , nc_type xtype , char * name , size_t * sizep )
```

Получите информацию о непрозрачном type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_opaque`](../document.lm2#L65690):**

```lm2
document\netcdf\netcdf\nc_inq_opaque(input_ncid input_xtype input_name input_sizep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dopaque.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L41) · [netcdf.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L892) · [netcdf.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L894)


<a id="method-capi_29f5874b337031ef"></a>
## `nc_inq_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `pathlen` | `@size_t` | pointer, куда будет возвращена длина пути. Игнорируется, если NULL. |
| `path` | `@char` | pointer, куда будет скопировано имя пути. Место уже должно быть выделено. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_path ( int ncid , size_t * pathlen , char * path )
```

Узнайте путь, используемый для открытия/создания файла.

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный ncid.

**Форма вызова [`nc_inq_path`](../document.lm2#L71105):**

```lm2
document\netcdf\netcdf\nc_inq_path(input_ncid input_pathlen input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L910) · [netcdf.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L662) · [netcdf.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L664)


<a id="method-capi_6c2680747e67b709"></a>
## `nc_inq_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Ncid для группы, содержащей type (игнорируется для atomic type). |
| `xtype` | `c.nc_type` | Идентификатор type для этого type, возвращаемый nc_def_compound, nc_def_opaque, nc_def_enum, nc_def_vlen,  или nc_inq_var, или найденный в netcdf.h в списке atomic type (NC_CHAR, NC_INT, etc.). |
| `name` | `@char` | Если это не NULL, сюда будет скопировано имя определяемого пользователем type. Это будет NC_MAX_NAME byte или меньше. Для atomic type будет указано имя type CDL. |
| `size` | `@size_t` | Если это не NULL, сюда будет скопирован размер type в byte (в memory). Размер type VLEN соответствует размеру nc_vlen_t. Размер string возвращается как размер pointer символа. Размер может использоваться для выделения пространства для данных независимо от их type. |

```c
EXTERNL int nc_inq_type ( int ncid , nc_type xtype , char * name , size_t * size )
```

Получите имя и размер type.

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADTYPE Неверный type.

::NC_ENOTNC4 Поиск определяемого пользователем type в файле netCDF-3 .

::NC_ESTRICTNC3 Поиск определяемого пользователем type в файле netCDF-4 , для которого включена классическая модель.

::NC_EBADGRPID Плохая группа ID в ncid.

::NC_EBADID type ID не найден.

::NC_EHDFERR Уровень HDF5 сообщил об ошибке.

<h1>Пример</h1>

Этот пример взят из тестовой программы tst_enums.c и использует все возможные function запроса для type перечисления.

**Пример из документации:**

```c
   if (nc_inq_user_type(ncid, typeids[0], name_in, &base_size_in, &base_nc_type_in,
   &nfields_in, &class_in)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int) ||
   base_nc_type_in != NC_INT || nfields_in != NUM_MEMBERS || class_in != NC_ENUM) ERR;
   if (nc_inq_type(ncid, typeids[0], name_in, &base_size_in)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int)) ERR;
   if (nc_inq_enum(ncid, typeids[0], name_in, &base_nc_type, &base_size_in, &num_members)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_nc_type != NC_INT || num_members != NUM_MEMBERS) ERR;
   for (i = 0; i < NUM_MEMBERS; i++)
   {
   if (nc_inq_enum_member(ncid, typeid, i, name_in, &value_in)) ERR;
   if (strcmp(name_in, member_name[i]) || value_in != member_value[i]) ERR;
   if (nc_inq_enum_ident(ncid, typeid, member_value[i], name_in)) ERR;
   if (strcmp(name_in, member_name[i])) ERR;
   }

   if (nc_close(ncid)) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_type`](../document.lm2#L65672):**

```lm2
document\netcdf\netcdf\nc_inq_type(input_ncid input_xtype input_name input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1692) · [netcdf.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L745) · [netcdf.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L747)


<a id="method-capi_1eb69ffc8bc03653"></a>
## `nc_inq_type_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid1` | `int` | `ncid` первого типа. |
| `typeid1` | `c.nc_type` | Первый тип. |
| `ncid2` | `int` | `ncid` второго типа. |
| `typeid2` | `c.nc_type` | Второй типид. |
| `equal` | `@int` | pointer на int. Сюда будет скопировано ненулевое значение, если два type равны, и нулевое, если они не равны. |

```c
EXTERNL int nc_inq_type_equal ( int ncid1 , nc_type typeid1 , int ncid2 , nc_type typeid2 , int * equal )
```

Два type равны?

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5. Это произойдет, если какой-либо из type не был зафиксирован в файле (с помощью nc_enddef()).

**Форма вызова [`nc_inq_type_equal`](../document.lm2#L65371):**

```lm2
document\netcdf\netcdf\nc_inq_type_equal(input_ncid1 input_typeid1 input_ncid2 input_typeid2 input_equal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dtype.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L42) · [netcdf.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L715) · [netcdf.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L717)


<a id="method-capi_e24ec1da8e63afe6"></a>
## `nc_inq_typeid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` type для поиска. |
| `typeidp` | `@c.nc_type` | Сюда будет скопирован Typeid именованного type, если он будет найден. |

```c
EXTERNL int nc_inq_typeid ( int ncid , const char * name , nc_type * typeidp )
```

Получите идентификатор type по имени, которое может быть полным именем.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_typeid`](../document.lm2#L64873):**

```lm2
document\netcdf\netcdf\nc_inq_typeid(input_ncid input_name input_typeidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dtype.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L83) · [netcdf.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L749) · [netcdf.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L751)


<a id="method-capi_fa6751c816e4ec04"></a>
## `nc_inq_typeids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid рассматриваемой группы. |
| `ntypes` | `@int` | [out] pointer на memory, содержащую количество идентификаторов типов, содержащихся в рассматриваемой группе. |
| `typeids` | `@int` | [out] pointer на memory для хранения идентификаторов типов, содержащихся в рассматриваемой группе. |

```c
EXTERNL int nc_inq_typeids ( int ncid , int * ntypes , int * typeids )
```

Найдите все определяемые пользователем type для местоположения. При этом будут найдены все определяемые пользователем type в группе.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_typeids`](../document.lm2#L70866):**

```lm2
document\netcdf\netcdf\nc_inq_typeids(input_ncid input_ntypes input_typeids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L234) · [netcdf.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L710) · [netcdf.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L713)


<a id="method-capi_5a931a36b0346fd9"></a>
## `nc_inq_unlimdim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `unlimdimidp` | `@int` | pointer, в котором будет храниться неограниченный размер ID. Если неограниченного размера нет, здесь будет храниться -1. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_unlimdim ( int ncid , int * unlimdimidp )
```

Найдите ID неограниченного измерения.

Эта function находит ID неограниченного размера. Для файлов netCDF-4/HDF5  (которые могут иметь более одного неограниченного измерения) возвращается ID первого неограниченного измерения. Для этих файлов nc_inq_unlimdims() вернет все неограниченные идентификаторы измерений.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недействительный ID.

**Форма вызова [`nc_inq_unlimdim`](../document.lm2#L70801):**

```lm2
document\netcdf\netcdf\nc_inq_unlimdim(input_ncid input_unlimdimidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L327) · [netcdf.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1081)


<a id="method-capi_10452ccd88de5671"></a>
## `nc_inq_unlimdims`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл NetCDF и группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(), etc. |
| `nunlimdimsp` | `@int` | pointer на int, который получит количество видимых неограниченных измерений. Игнорируется, если NULL. |
| `unlimdimidsp` | `@int` | pointer на уже выделенный array int, который получит идентификаторы всех видимых неограниченных измерений. Игнорируется, если NULL. Чтобы выделить правильную длину для этого array, вызовите nc_inq_unlimdims с NULL для этого parameter и используйте parameter nunlimdimsp, чтобы получить количество видимых неограниченных измерений. |

```c
EXTERNL int nc_inq_unlimdims ( int ncid , int * nunlimdimsp , int * unlimdimidsp )
```

Следующая function предназначена только для NetCDF-4.

Номер возврата и список неограниченных размеров.

В файлах netCDF-4  возможно иметь несколько неограниченных размеров. Эта function возвращает список неограниченных идентификаторов измерений, видимых в группе.

Измерения видны в группе, если они были определены в этой группе или любой родительской группе.

nc_inq_unlimdims_example Пример

Вот пример из nc_test4/tst_dims.c. В этом примере мы создаем файл с двумя неограниченными размерами, а затем вызываем nc_inq_unlimdims(), чтобы проверить, что существуют неограниченные размеры 2 и что у них есть димиды 0 и 1.

Эта function вернет одно из следующих значений.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный идентификатор группы.
::NC_ENOTNC4 Попытка операции netCDF-4  с файлом netCDF-3
. Операции NetCDF-4 можно выполнять только с файлами, определенными в режиме создания, который включает flag HDF5. (см. nc_open).
::NC_ESTRICTNC3 . Этот файл был создан со строгим flag netcdf-3, поэтому операции netcdf-4 не разрешены. (см. nc_open).
::NC_EHDFERR . Уровень HDF5 сообщил об ошибке.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
#define ROMULUS "Romulus"
#define REMUS "Remus"
#define DIMS2 2
   printf("*** Testing file with two unlimited dimensions...");
   {
      int ncid, dimid[DIMS2];
      int unlimdimid_in[DIMS2];
      int nunlimdims_in;

      if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
      if (nc_def_dim(ncid, REMUS, NC_UNLIMITED, &dimid[0])) ERR;
      if (nc_def_dim(ncid, ROMULUS, NC_UNLIMITED, &dimid[1])) ERR;

      ...
      if (nc_inq_unlimdims(ncid, &nunlimdims_in, unlimdimid_in)) ERR;
      if (nunlimdims_in != 2 || unlimdimid_in[0] != 0 || unlimdimid_in[1] != 1) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_unlimdims`](../document.lm2#L70903):**

```lm2
document\netcdf\netcdf\nc_inq_unlimdims(input_ncid input_nunlimdimsp input_unlimdimidsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L608) · [netcdf.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1083) · [netcdf.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1085)


<a id="method-capi_d24db48542007b5d"></a>
## `nc_inq_user_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode_flag` | `int` | NC_UDF0 или NC_UDF1 |
| `dispatch_table` | `@@c.NC_Dispatch` | pointer, который получает pointer на таблицу отправки, которая будет использоваться для этого пользовательского format, или NULL, если этот пользовательский format не определен. Игнорируется, если NULL. |
| `magic_number` | `@char` | pointer, которому присваивается магический номер, используемый для идентификации файла, если он был установлен. Магическое число будет иметь максимальный размер NC_MAX_MAGIC_NUMBER_LEN. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_user_format ( int mode_flag , NC_Dispatch * * dispatch_table , char * magic_number )
```

Узнайте о пользовательском format.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Неверный ввод.

**Форма вызова [`nc_inq_user_format`](../document.lm2#L71034):**

```lm2
document\netcdf\netcdf\nc_inq_user_format(input_mode_flag input_dispatch_table input_magic_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L203) · [netcdf.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L630)


<a id="method-capi_14dea96e40318c1c"></a>
## `nc_inq_user_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Типид |
| `name` | `@char` | Сюда будет скопирован `object_name`. \ref ignored_if_null. |
| `size` | `@size_t` | Сюда будет скопирован (в memory) размер type в byte. Размер type VLEN соответствует размеру nc_vlen_t. Размер string возвращается как размер pointer символа. Размер может использоваться для выделения пространства для данных независимо от их type. `ignored_if_null`. |
| `base_nc_typep` | `@c.nc_type` | Сюда будет скопирован базовый type для type enum и VLEN. `ignored_if_null`. |
| `nfieldsp` | `@size_t` | Сюда будет скопировано количество field для перечислимых и составных type. `ignored_if_null`. |
| `classp` | `@int` | Возвращает class пользовательского type::NC_VLEN, ::NC_OPAQUE, ::NC_ENUM, or::NC_COMPOUND. `ignored_if_null`.. |

```c
EXTERNL int nc_inq_user_type ( int ncid , nc_type xtype , char * name , size_t * size , nc_type * base_nc_typep , size_t * nfieldsp , int * classp )
```

Узнайте о type, определяемом пользователем.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_user_type`](../document.lm2#L65784):**

```lm2
document\netcdf\netcdf\nc_inq_user_type(input_ncid input_xtype input_name input_size input_base_nc_typep input_nfieldsp input_classp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dtype.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L110) · [netcdf.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L838) · [netcdf.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L840)


<a id="method-capi_a3cc35a377878e4b"></a>
## `nc_inq_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `name` | `@char` | Возвращена переменная `object_name`. \ref ignored_if_null. |
| `xtypep` | `@c.nc_type` | pointer, в котором будет храниться typeid. `ignored_if_null`. |
| `ndimsp` | `@int` | pointer, в котором будет храниться количество измерений. `ignored_if_null`. |
| `dimidsp` | `@int` | pointer, в котором будет храниться array dimension IDs. `ignored_if_null`. |
| `nattsp` | `@int` | pointer, в котором будет храниться количество атрибутов. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )
```

Пример nc_inq_var_example_id_query_2 (найти ID переменной)

Вот пример использования nc_inq_var() для получения информации о переменной с именем rh в существующем dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status
     int  ncid;
     int  rh_id;
     nc_type rh_type;
     int rh_ndims;
     int  rh_dimids[NC_MAX_VAR_DIMS];
     int rh_natts
        ...
     status = nc_open ("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_var (ncid, rh_id, 0, &rh_type, &rh_ndims, rh_dimids,
                          &rh_natts);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_var`](../document.lm2#L69950):**

```lm2
document\netcdf\netcdf\nc_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L68) · [netcdf.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1246)


<a id="method-capi_2f6269c497998aeb"></a>
## `nc_inq_var_blosc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `hasfilterp` | `@int` | pointer, который получает 0, если blosc не используется для этой переменной, и 1, если он используется. Игнорируется, если NULL. |
| `subcompressorp` | `@unsigned` | pointer, который получает субкомпрессор, если используется blosc. Игнорируется, если NULL. |
| `levelp` | `@unsigned` | pointer, который получает настройку уровня, если используется blosc. Игнорируется, если NULL. |
| `blocksizep` | `@unsigned` | pointer, который получает размер блока, если blosc используется. Игнорируется, если NULL. |
| `addshufflep` | `@unsigned` | pointer, который получает ненулевое значение, если используется перемешивание или blosc. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_var_blosc ( int ncid , int varid , int * hasfilterp , unsigned * subcompressorp , unsigned * levelp , unsigned * blocksizep , unsigned * addshufflep )
```

Узнайте, включено ли сжатие Blosc для переменной, и если да, то какие настройки.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_inq_var_blosc`](../document.lm2#L70322):**

```lm2
document\netcdf\netcdf\nc_inq_var_blosc(input_ncid input_varid input_hasfilterp input_subcompressorp input_levelp input_blocksizep input_addshufflep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L419) · [netcdf_filter.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L111)


<a id="method-capi_5483fdcc1e1f077c"></a>
## `nc_inq_var_bzip2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `hasfilterp` | `@int` | pointer, который получает 0, если bzip2 не используется для этой переменной, и 1, если используется. Игнорируется, если NULL. |
| `levelp` | `@int` | pointer, который получает настройку уровня (от 1 до 9), если используется bzip2. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_var_bzip2 ( int ncid , int varid , int * hasfilterp , int * levelp )
```

Узнайте, включено ли сжатие bzip2 для переменной, и, если да, настройку уровня.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_inq_var_bzip2`](../document.lm2#L70196):**

```lm2
document\netcdf\netcdf\nc_inq_var_bzip2(input_ncid input_varid input_hasfilterp input_levelp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L254) · [netcdf_filter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L104)


<a id="method-capi_7ab8a83265040399"></a>
## `nc_inq_var_chunking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `storagep` | `@int` | Адрес возвращаемого свойства storage, возвращаемого как ::NC_CONTIGUOUS, если эта переменная использует непрерывное storage, ::NC_CHUNKED, если оно использует фрагментированное storage, или ::NC_COMPACT для компактного storage. `ignored_if_null`. |
| `chunksizesp` | `@size_t` | Размеры кусков будут скопированы сюда. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_var_chunking ( int ncid , int varid , int * storagep , size_t * chunksizesp )
```

Inq фрагментирование данных для var.

nc_inq_var_chunking_example Пример

**Результат:** ::NC_NOERR — ошибок нет.
::NC_EBADID — неверный ncid.
::NC_ENOTNC4 — файл не имеет формата netCDF-4.
::NC_ENOTVAR — недопустимый идентификатор переменной.

**Пример из документации:**

```c
        printf("**** testing contiguous storage...");
        {
     #define NDIMS6 1
     #define DIM6_NAME "D5"
     #define VAR_NAME6 "V5"
     #define DIM6_LEN 100

           int dimids[NDIMS6], dimids_in[NDIMS6];
           int varid;
           int ndims, nvars, natts, unlimdimid;
           nc_type xtype_in;
           char name_in[NC_MAX_NAME + 1];
           int data[DIM6_LEN], data_in[DIM6_LEN];
           size_t chunksize_in[NDIMS6];
           int storage_in;
           int i, d;

           for (i = 0; i < DIM6_LEN; i++)
              data[i] = i;


           if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
           if (nc_def_dim(ncid, DIM6_NAME, DIM6_LEN, &dimids[0])) ERR;
           if (dimids[0] != 0) ERR;
           if (nc_def_var(ncid, VAR_NAME6, NC_INT, NDIMS6, dimids, &varid)) ERR;
           if (nc_def_var_chunking(ncid, varid, NC_CONTIGUOUS, NULL)) ERR;
           if (nc_put_var_int(ncid, varid, data)) ERR;


           if (nc_inq_var_chunking(ncid, 0, &storage_in, chunksize_in)) ERR;
           if (storage_in != NC_CONTIGUOUS) ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_var_chunking`](../document.lm2#L70296):**

```lm2
document\netcdf\netcdf\nc_inq_var_chunking(input_ncid input_varid input_storagep input_chunksizesp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L404) · [netcdf.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L992) · [netcdf.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L994)


<a id="method-capi_4962ac6426ecf82f"></a>
## `nc_inq_var_deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `shufflep` | `@int` | Здесь будет записано 1, если для этой переменной включен фильтр перемешивания, и 0 в противном случае. `ignored_if_null`. |
| `deflatep` | `@int` | Если этот pointer не NULL, function nc_inq_var_deflate запишет 1, если для этой переменной включен фильтр дефляции, и 0 в противном случае. `ignored_if_null`. |
| `deflate_levelp` | `@int` | Если для этой переменной используется фильтр выкачивания, здесь будет записано deflate_level. Если deflate не используется и указан deflate_levelp, он получит ноль. (Такое поведение ожидается API-интерфейсами Fortran). `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_deflate ( int ncid , int varid , int * shufflep , int * deflatep , int * deflate_levelp )
```

Узнайте настройки сжатия var.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_var_deflate`](../document.lm2#L70274):**

```lm2
document\netcdf\netcdf\nc_inq_var_deflate(input_ncid input_varid input_shufflep input_deflatep input_deflate_levelp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L258) · [netcdf.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L965) · [netcdf.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L967)


<a id="method-capi_b3efe86c7cca5d43"></a>
## `nc_inq_var_endian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `endianp` | `@int` | storage, которое получит ::NC_ENDIAN_LITTLE, если эта переменная хранится в format с прямым byte order, ::NC_ENDIAN_BIG, если она хранится в format с прямым byte order, и ::NC_ENDIAN_NATIVE, если byte order не установлен и переменная еще не создана. |

```c
EXTERNL int nc_inq_var_endian ( int ncid , int varid , int * endianp )
```

Узнайте о byte order переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_var_endian`](../document.lm2#L70077):**

```lm2
document\netcdf\netcdf\nc_inq_var_endian(input_ncid input_varid input_endianp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L561) · [netcdf.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1009) · [netcdf.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1011)


<a id="method-capi_e0465e3ca14fbd46"></a>
## `nc_inq_var_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `no_fill` | `@int` | pointer на integer, которое получит 1, если для этой переменной установлен режим no_fill. `ignored_if_null`. |
| `fill_valuep` | `@` | pointer, который получит значение заполнения для этой переменной. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_fill ( int ncid , int varid , int * no_fill , void * fill_valuep )
```

Настройка значения заполнения Inq для переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_var_fill`](../document.lm2#L70160):**

```lm2
document\netcdf\netcdf\nc_inq_var_fill(input_ncid input_varid input_no_fill input_fill_valuep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L478) · [netcdf.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1001) · [netcdf.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1003)


<a id="method-capi_7d52961a8446bde3"></a>
## `nc_inq_var_filter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `idp` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | storage, которое получит идентификатор фильтра; нулевое return value означает, что переменная не имеет фильтров. |
| `nparams` | `@size_t` | storage, в которое будет передано количество parameter фильтра. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | storage, которое получит связанные parameter (вызов выделяет и освобождает).  Это избыточно по сравнению с мультифильтром API, поэтому его можно реализовать с помощью этих function. |

```c
EXTERNL int nc_inq_var_filter ( int ncid , int varid , unsigned int * idp , size_t * nparams , unsigned int * params )
```

Узнайте о первом фильтре по переменной.

Найдите первый фильтр (если есть), связанный с переменной.
Предполагается format HDF5 с использованием unsigned int.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_var_filter`](../document.lm2#L69577):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter(input_ncid input_varid input_idp input_nparams input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L139) · [netcdf.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1017) · [netcdf.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1019)


<a id="method-capi_98525674d546605c"></a>
## `nc_inq_var_filter_ids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `nfilters` | `@size_t` | pointer, получающий количество фильтров; может быть нулевым. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | вернуть идентификаторы фильтров (вызывающая сторона выделяет) |

```c
EXTERNL int nc_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

Как обычно, ожидается, что это будет вызвано дважды: один раз для получения количества фильтров, а затем второй раз для чтения идентификаторов.

Найдите набор фильтров (если есть), связанных с переменной.
Предполагается format HDF5 с использованием unsigned целых чисел.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_EBADID Неверный ncid ::NC_ENOTVAR Недопустимая переменная ID.
::NC_EINVAL Недопустимые argument

**Форма вызова [`nc_inq_var_filter_ids`](../document.lm2#L70408):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L39) · [netcdf_filter.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L84) · [netcdf_filter.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L86)


<a id="method-capi_e797dd2c9b42b6b6"></a>
## `nc_inq_var_filter_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `id` | `unsigned` | Идентификатор интересующего фильтра |
| `nparams` | `@size_t` | (Out) storage, в которое будет передано количество parameter фильтра. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | (Out) storage, которое получит связанные parameter. Примечание: вызывающий абонент должен выделить и освободить. |

```c
EXTERNL int nc_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

Узнайте о фильтре с указанным идентификатором по переменной.

Найдите информацию о параметрах фильтра (если есть), связанного с переменной и с указанным идентификатором.
Предполагается format HDF5 с использованием unsigned целых чисел.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная. ID.
::NC_ENOFILTER Для этой переменной не определен фильтр.

**Форма вызова [`nc_inq_var_filter_info`](../document.lm2#L70542):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L71) · [netcdf_filter.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L88) · [netcdf_filter.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L89)


<a id="method-capi_25fcc724a31ca07e"></a>
## `nc_inq_var_fletcher32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `fletcher32p` | `@int` | Будет установлено значение ::NC_FLETCHER32, если для этой переменной включен фильтр контрольной суммы fletcher32, и ::NC_NOCHECKSUM, если это не так. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_fletcher32 ( int ncid , int varid , int * fletcher32p )
```

Запросите контрольную сумму fletcher32 для переменной.

**Результат:** ::NC_NOERR — ошибок нет.
::NC_EBADID — неверный ncid.
::NC_ENOTNC4 — файл не имеет формата netCDF-4.
::NC_ENOTVAR — недопустимый идентификатор переменной.

**Форма вызова [`nc_inq_var_fletcher32`](../document.lm2#L70095):**

```lm2
document\netcdf\netcdf\nc_inq_var_fletcher32(input_ncid input_varid input_fletcher32p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L357) · [netcdf.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L983) · [netcdf.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L985)


<a id="method-capi_0e1e778d135fb414"></a>
## `nc_inq_var_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. Не должно быть NC_GLOBAL. |
| `quantize_modep` | `@int` | pointer, который получает 0, если квантование не используется для этой переменной, и 1, если оно используется. Игнорируется, если NULL. |
| `nsdp` | `@int` | pointer, который получает настройку NSD (от 1 до 15), если используется квантование. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_var_quantize ( int ncid , int varid , int * quantize_modep , int * nsdp )
```

Узнайте настройки квантования переменной.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_inq_var_quantize`](../document.lm2#L70249):**

```lm2
document\netcdf\netcdf\nc_inq_var_quantize(input_ncid input_varid input_quantize_modep input_nsdp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L530) · [netcdf.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L955) · [netcdf.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L957)


<a id="method-capi_4ef6730158b17e47"></a>
## `nc_inq_var_szip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `options_maskp` | `@int` | mask параметров szip будет скопирована в этот pointer. Обратите внимание, что слой HDF5 добавляется к options_mask, поэтому это значение может отличаться от значения, используемого при настройке сжатия szip, однако bit, установленный при настройке сжатия szip, все равно будет установлен в options_maskp и его можно проверить. Если возвращается ноль, для этой переменной не используется szip.`ignored_if_null`. |
| `pixels_per_blockp` | `@int` | Сюда будут скопированы szip-пиксели на блок. Слой HDF5 может изменить это значение, поэтому оно может не совпадать со значением, переданным при настройке сжатия szip. Если возвращается ноль, szip для этой переменной не используется. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_szip ( int ncid , int varid , int * options_maskp , int * pixels_per_blockp )
```

Узнайте настройки szip var.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.
::NC_EFILTER Filter, ошибка.

**Форма вызова [`nc_inq_var_szip`](../document.lm2#L70231):**

```lm2
document\netcdf\netcdf\nc_inq_var_szip(input_ncid input_varid input_options_maskp input_pixels_per_blockp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L687) · [netcdf.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L974) · [netcdf.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L976)


<a id="method-capi_33e3755842542838"></a>
## `nc_inq_var_zstandard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `varid` | `int` | Переменная ID. |
| `hasfilterp` | `@int` | pointer, который получает 0, если Zstandard не используется для этой переменной, и 1, если он используется. Игнорируется, если NULL. |
| `levelp` | `@int` | pointer, который получает настройку уровня (от -131072 до 22), если используется Zstandard. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_var_zstandard ( int ncid , int varid , int * hasfilterp , int * levelp )
```

Узнайте, включено ли сжатие Zstandard для переменной, и, если да, настройку уровня.

**Результат:** 0 в случае успеха, в противном случае — error code.

с: 4.9.0

**Форма вызова [`nc_inq_var_zstandard`](../document.lm2#L70208):**

```lm2
document\netcdf\netcdf\nc_inq_var_zstandard(input_ncid input_varid input_hasfilterp input_levelp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfilter.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L331) · [netcdf_filter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L108)


<a id="method-capi_d7116352207c3952"></a>
## `nc_inq_vardimid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `dimidsp` | `@int` | pointer, в котором будет храниться array dimension IDs. `ignored_if_null`. |

```c
EXTERNL int nc_inq_vardimid ( int ncid , int varid , int * dimidsp )
```

Узнайте dimension IDs, связанные с переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_vardimid`](../document.lm2#L70058):**

```lm2
document\netcdf\netcdf\nc_inq_vardimid(input_ncid input_varid input_dimidsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L207) · [netcdf.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1262)


<a id="method-capi_f5aee3a7923cf9c6"></a>
## `nc_inq_varid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя переменной. |
| `varidp` | `@int` | pointer на местоположение возвращаемой переменной ID.  \ref ignored_if_null. |

```c
EXTERNL int nc_inq_varid ( int ncid , const char * name , int * varidp )
```

Пример nc_inq_varid_example_id_query (найти ID переменной)

Вот пример использования nc_inq_varid для определения ID переменной с именем rh в существующем dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status, ncid, rh_id;
        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_inq_varid`](../document.lm2#L64987):**

```lm2
document\netcdf\netcdf\nc_inq_varid(input_ncid input_name input_varidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L22) · [netcdf.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1250)


<a id="method-capi_e6386adb2874c50f"></a>
## `nc_inq_varids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid рассматриваемой группы. |
| `nvars` | `@int` | [out] pointer на memory, содержащую количество переменных в рассматриваемой группе. |
| `varids` | `@int` | [out] pointer на memory для хранения идентификаторов переменных, содержащихся в рассматриваемой группе. |

```c
EXTERNL int nc_inq_varids ( int ncid , int * nvars , int * varids )
```

Получите список идентификаторов для всех переменных в группе.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_inq_varids`](../document.lm2#L70918):**

```lm2
document\netcdf\netcdf\nc_inq_varids(input_ncid input_nvars input_varids)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L197) · [netcdf.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L701) · [netcdf.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L703)


<a id="method-capi_5c55614b1020eda2"></a>
## `nc_inq_varname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `name` | `@char` | Возвращаемое имя переменной. Вызывающая сторона должна выделить место для возвращаемого имени. Максимальная длина:::NC_MAX_NAME. Игнорируется, если NULL. |

```c
EXTERNL int nc_inq_varname ( int ncid , int varid , char * name )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_varname`](../document.lm2#L69908):**

```lm2
document\netcdf\netcdf\nc_inq_varname(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L137) · [netcdf.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1253)


<a id="method-capi_1990d8bde4ea7808"></a>
## `nc_inq_varnatts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `nattsp` | `@int` | pointer, в котором будет храниться количество атрибутов. `ignored_if_null`. |

```c
EXTERNL int nc_inq_varnatts ( int ncid , int varid , int * nattsp )
```

Узнайте, сколько атрибутов связано с переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_varnatts`](../document.lm2#L70124):**

```lm2
document\netcdf\netcdf\nc_inq_varnatts(input_ncid input_varid input_nattsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L231) · [netcdf.h:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1265)


<a id="method-capi_04ab56fc199fc37d"></a>
## `nc_inq_varndims`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `ndimsp` | `@int` | pointer, в котором будет храниться количество измерений. `ignored_if_null`. |

```c
EXTERNL int nc_inq_varndims ( int ncid , int varid , int * ndimsp )
```

Узнайте, сколько измерений связано с переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_varndims`](../document.lm2#L70140):**

```lm2
document\netcdf\netcdf\nc_inq_varndims(input_ncid input_varid input_ndimsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L184) · [netcdf.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1259)


<a id="method-capi_0e95e65422892144"></a>
## `nc_inq_vartype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `xtypep` | `@c.nc_type` | pointer, в котором будет храниться typeid. `ignored_if_null`. |

```c
EXTERNL int nc_inq_vartype ( int ncid , int varid , nc_type * xtypep )
```

Узнайте type переменной.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.

**Форма вызова [`nc_inq_vartype`](../document.lm2#L69845):**

```lm2
document\netcdf\netcdf\nc_inq_vartype(input_ncid input_varid input_xtypep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvarinq.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L162) · [netcdf.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1256)


<a id="method-capi_5960b084bdc24380"></a>
## `nc_inq_vlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | type VLEN, о котором необходимо узнать. |
| `name` | `@char` | `object_name` type. `ignored_if_null`. |
| `datum_sizep` | `@size_t` | pointer на size_t, он получит размер одного элемента этого vlen. `ignored_if_null`. |
| `base_nc_typep` | `@c.nc_type` | pointer на получение базового type VLEN. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_vlen ( int ncid , nc_type xtype , char * name , size_t * datum_sizep , nc_type * base_nc_typep )
```

Узнайте о влене.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.

**Форма вызова [`nc_inq_vlen`](../document.lm2#L65712):**

```lm2
document\netcdf\netcdf\nc_inq_vlen(input_ncid input_xtype input_name input_datum_sizep input_base_nc_typep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L100) · [netcdf.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L824) · [netcdf.h:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L826)


<a id="method-capi_ddb5678aa282b3be"></a>
## `nc_insert_array_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` нового field. |
| `offset` | `size_t` | offset в byte от начала составного type для этого field. |
| `field_typeid` | `c.nc_type` | type field, которое необходимо вставить. |
| `ndims` | `int` | Количество измерений в array. |
| `dim_sizes` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | array размерных размеров. |

```c
EXTERNL int nc_insert_array_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid , int ndims , const int * dim_sizes )
```

Вставьте именованный array в составной type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_ESTRICTNC3 Попытка операции netCDF-4  над файлом netCDF-3 .
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Уровень HDF5 сообщил об ошибке.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_insert_array_compound`](../document.lm2#L65272):**

```lm2
document\netcdf\netcdf\nc_insert_array_compound(input_ncid input_xtype input_name input_offset input_field_typeid input_ndims input_dim_sizes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L109) · [netcdf.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L739) · [netcdf.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L741)


<a id="method-capi_b55ba291b249d9c0"></a>
## `nc_insert_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Идентификатор этого составного type, возвращаемый функцией nc_def_compound() или nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` нового field. |
| `offset` | `size_t` | offset в byte от начала составного type для этого field. |
| `field_typeid` | `c.nc_type` | type field, которое необходимо вставить. |

```c
EXTERNL int nc_insert_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid )
```

Вставьте именованное field в составной type.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Уровень HDF5 сообщил об ошибке.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_insert_compound`](../document.lm2#L65184):**

```lm2
document\netcdf\netcdf\nc_insert_compound(input_ncid input_xtype input_name input_offset input_field_typeid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dcompound.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L72) · [netcdf.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L734) · [netcdf.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L736)


<a id="method-capi_a4d3e31cc08e79af"></a>
## `nc_insert_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid type перечисления. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Идентификатор (`object_name`) нового участника. |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Значение, которое должно быть связано с этим элементом. |

```c
EXTERNL int nc_insert_enum ( int ncid , nc_type xtype , const char * name , const void * value )
```

Вставьте именованное значение в type перечисления. Значение должно соответствовать размеру type перечисления, размер имени должен быть <= NC_MAX_NAME.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.
::NC_ENAMEINUSE Это имя используется.
::NC_EMAXNAME Имя превышает максимальную длину. NC_MAX_NAME.
::NC_EBADNAME Name содержит недопустимые символы.
::NC_EPERM Попытка записи в файл, доступный read-only.
::NC_ENOTINDEFINE Не в режиме определения.

**Форма вызова [`nc_insert_enum`](../document.lm2#L65223):**

```lm2
document\netcdf\netcdf\nc_insert_enum(input_ncid input_xtype input_name input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [denum.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L51) · [netcdf.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L860) · [netcdf.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L863)


<a id="method-capi_64d4f869fd1f1cf2"></a>
## `nc_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла для dataset netCDF, который нужно открыть. Если dataset расположен на каком-либо удаленном сервере, путь может быть OPeNDAP URL, а не путем к файлу. |
| `mode` | `int` | flag открытого режима может включать NC_WRITE (для доступа для чтения/записи), NC_SHARE (см. ниже) и NC_DISKLESS (см. ниже). |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID .  <h2>Открытый режим</h2>  Нулевое значение (или ::NC_NOWRITE) определяет поведение по умолчанию: открытие dataset с доступом read-only, доступом к буферизации и кэшированию для повышения эффективности.  В противном случае режим открытия будет::NC_WRITE, ::NC_SHARE, или::NC_WRITE\|::NC_SHARE. . Установка flag ::NC_WRITE открывает dataset с доступом read-write. ("Writing" означает любое изменение dataset, включая добавление или изменение данных, добавление или переименование измерений, переменных и атрибутов или удаление атрибутов.)  flag NC_SHARE используется только для классических файлов netCDF. Это целесообразно, когда один процесс может записывать dataset, а один или несколько других процессов одновременно читают dataset; это означает, что доступ к dataset не буферизуется и кэширование ограничено. Поскольку схема буферизации оптимизирована для последовательного доступа, программы, которые не обращаются к данным последовательно, могут увидеть некоторое повышение производительности, установив flag NC_SHARE.  Эту процедуру также можно вызвать с flag NC_DISKLESS, установленным в argument omode, если открываемый файл имеет классический format.  Для nc_open() этот flag применяется только к файлам классического format.  Если файл имеет type NC_NETCDF4, то flag NC_DISKLESS будет игнорироваться.  Если указан NC_DISKLESS, то весь файл полностью считывается в memory. По сути, это создает cache файла в memory. Если flag omode также указывает NC_PERSIST, то cache в memory будет перезаписан в файл на диске при вызове nc_close().  Для некоторых видов манипуляций наличие cache в memory может ускорить обработку файлов. Но в простых случаях обработка без кэширования может оказаться быстрее, чем обработка с кэшированием.  Вам придется поэкспериментировать, чтобы определить, целесообразно ли кэширование в memory для вашего приложения.  Обычно NC_DISKLESS выделяет место в heap для хранения файла в memory. Однако если используются flag ./configure --enable-mmap и указан дополнительный flag omode NC_MMAP, то файл будет открыт с использованием средства операционной системы MMAP.  Этот flag применяется только к файлам в классическом format. Файлы расширенного format (netcdf-4) игнорируют flag NC_MMAP.  В большинстве случаев использование MMAP не дает преимуществ только для NC_DISKLESS. Единственный случай, когда использование MMAP является преимуществом, — это когда файл должен быть открыт и только небольшая часть его данных должна быть прочитана и/или записана.  В этом сценарии MMAP приведет к извлечению с диска только данных, к которым был осуществлен доступ. Без MMAP, NC_DISKLESS  прочитает весь файл в memory на nc_open. Таким образом, MMAP в этом случае обеспечит некоторое улучшение производительности.  Нет необходимости передавать какую-либо информацию о format открываемого файла. type файла будет определен автоматически библиотекой netCDF.  Если путь — DAP URL, , то режим открытия доступен read-only. Установка NC_WRITE будет игнорироваться.  Начиная с версии 4.3.1.2, , несколько вызовов nc_open по одному и тому же пути будут возвращать одно и то же значение ncid. |

```c
EXTERNL int nc_open ( const char * path , int mode , int * ncidp )
```

Откройте существующий файл netCDF.

Эта function открывает для доступа существующий dataset netCDF. Он автоматически определяет основной format файла. Используйте тот же вызов, чтобы открыть классический файл netCDF или файл netCDF-4 .

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EPERM Попытка создать файл netCDF в каталоге, где у вас нет разрешения на открытие файлов.
::NC_ENFILE Открыто слишком много файлов ::NC_ENOMEM Недостаточно memory.
::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

<h1>Примеры</h1>

Вот пример использования nc_open() для открытия существующего dataset netCDF.
назван foo.nc для закрытого доступа read-only:

Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

nc_open() возвращает значение NC_NOERR, если ошибок не произошло. В противном случае возвращаемый статус указывает на ошибку. Возможные причины ошибок:

Обратите внимание, что nc_open(path,omode,ncidp) эквивалентен вызову nc__open(path,omode,NC_SIZEHINT_DEFAULT,NULL,ncidp).

**Пример из документации:**

```c
#include <netcdf.h>
  ...
int status = NC_NOERR;
int ncid;
  ...
status = nc_open("foo.nc", 0, &ncid);
if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_open`](../document.lm2#L64354):**

```lm2
document\netcdf\netcdf\nc_open(input_path input_mode input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L580) · [netcdf.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L660)


<a id="method-capi_20de77c96a571ac0"></a>
## `nc_open_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Должно быть ненулевым, но в противном случае используется только для установки имени dataset. |
| `mode` | `int` | flag открытого режима; Обратите внимание, что эта процедура использует ограниченный набор flag, поскольку она принудительно устанавливает NC_INMEMORY. |
| `size` | `size_t` | Длина передаваемого блока memory. |
| `memory` | `@` | pointer на блок memory, содержащий содержимое файла netcdf. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc_open_mem ( const char * path , int mode , size_t size , void * memory , int * ncidp )
```

Рассматривайте блок memory как файл; read-only

**Результат:** ::NC_NOERR Нет ошибок.

::NC_ENOMEM Недостаточно memory.

::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

<h1>Examples</h1>

Вот пример использования nc_open_mem() для открытия существующего dataset netCDF с именем foo.nc для закрытого доступа read-only. Он отличается от примера nc_open() тем, что предполагает, что содержимое foo.nc было прочитано в memory.

**Пример из документации:**

```c
    #include <netcdf.h>
    #include <netcdf_mem.h>
    ...
    int status = NC_NOERR;
    int ncid;
    size_t size;
    void* memory;
    ...
    size = <compute file size of foo.nc in bytes>;
    memory = malloc(size);
    ...
    status = nc_open_mem("foo.nc", 0, size, memory, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_open_mem`](../document.lm2#L64492):**

```lm2
document\netcdf\netcdf\nc_open_mem(input_path input_mode input_size input_memory input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L760) · [netcdf_mem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L33) · [netcdf_mem.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L34)


<a id="method-capi_84d78c272ed4270f"></a>
## `nc_open_memio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Должно быть ненулевым, но в противном случае используется только для установки имени dataset. |
| `mode` | `int` | flag открытого режима; Обратите внимание, что эта процедура использует ограниченный набор flag, поскольку она принудительно устанавливает NC_INMEMORY. |
| `info` | `@c.NC_memio` | parameter управления |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID . |

```c
EXTERNL int nc_open_memio ( const char * path , int mode , NC_memio * info , int * ncidp )
```

Альтернатива nc_open_mem с расширенными возможностями См. docs/inmemory.md

**Результат:** ::NC_NOERR Нет ошибок.

::NC_ENOMEM Недостаточно memory.

::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

<h1>Examples</h1>

Вот пример использования nc_open_memio() для открытия существующего dataset netCDF с именем foo.nc для закрытого доступа read-only. Он отличается от примера nc_open_mem() тем, что использует блок parameter.

**Пример из документации:**

```c
    #include <netcdf.h>
    #include <netcdf_mem.h>
    ...
    int status = NC_NOERR;
    int ncid;
    NC_memio params;
    ...
    params.size = <compute file size of foo.nc in bytes>;
    params.memory = malloc(size);
    params.flags = <see netcdf_mem.h>
    ...
    status = nc_open_memio("foo.nc", 0, &params, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_open_memio`](../document.lm2#L64254):**

```lm2
document\netcdf\netcdf\nc_open_memio(input_path input_mode input_info input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L822) · [netcdf_mem.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L38) · [netcdf_mem.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L41)


<a id="method-capi_6a678172f828ae2e"></a>
## `nc_open_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла для dataset netCDF, который нужно открыть. |
| `mode` | `int` | flag открытого режима может быть NC_WRITE (для доступа для чтения/записи) или NC_NOWRITE (для доступа read-only). |
| `comm` | `c.MPI_Comm` | коммуникатор MPI, определяющий процессы, участвующие в параллельном вводе-выводе в этот файл. |
| `info` | `c.MPI_Info` | Информационный object MPI, содержащий подсказки ввода-вывода, или MPI_INFO_NULL. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID .  nc_open_par() возвращает значение NC_NOERR, если ошибок не произошло. В противном случае возвращаемый статус указывает на ошибку. Возможные причины ошибок: |

```c
EXTERNL int nc_open_par ( const char * path , int mode , MPI_Comm comm , MPI_Info info , int * ncidp )
```

Откройте файл и включите параллельный ввод-вывод.

Откройте существующий файл netCDF для параллельного ввода-вывода.

Эта function открывает существующий dataset netCDF для параллельного доступа к вводу/выводу. Он автоматически определяет основной format файла. Используйте тот же вызов, чтобы открыть классический netCDF, битовое offset 64, файл CDF-5,  или netCDF-4 .

Доступ к параллельному вводу-выводу доступен только в сборках библиотек, поддерживающих параллельный ввод-вывод. Для поддержки параллельного ввода-вывода netCDF должен быть собран с netCDF-4 enabled (настройте параметры --enable-netcdf-4 и --enable-parallel4) и с библиотекой HDF5, поддерживающей параллельный ввод-вывод, или с поддержкой библиотеки PnetCDF через параметр --enable-pnetcdf.
Эта function является коллективной, т.е. должна вызываться всеми процессами MPI, определенными в коммуникаторе MPI, argument comm. Кроме того, значения argument этой function должны быть одинаковыми для всех процессов MPI.

Нет необходимости передавать какую-либо информацию о format открываемого файла. type файла будет автоматически определен библиотекой netCDF.

Начиная с версии 4.3.1.2, , несколько вызовов nc_open_par() с одним и тем же путем будут возвращать одно и то же значение ncid.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
::NC_EPERM: попытка открыть файл netCDF, если у вас нет разрешения на запись в него.
:: Библиотека NC_ENOTBUILT не была собрана с помощью NETCDF4 или PnetCDF.
::NC_EINVAL Неверные parameter.
::NC_ENOTNC Не файл netCDF.
::NC_ENOMEM Недостаточно memory.
::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4  (только файлы NetCDF-4.)

<h1>Примеры</h1>

Вот пример использования nc_open_par() из example/C/parallel_vara.c.

Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

**Пример из документации:**

```c
#include <mpi.h>
#include <netcdf.h>
#include <netcdf_par.h>
   ...
    int ncid, omode;
    char filename[128];
   ...
    omode = NC_NOWRITE;
    err = nc_open_par(filename, omode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_open_par`](../document.lm2#L64162):**

```lm2
document\netcdf\netcdf\nc_open_par(input_path input_mode input_comm input_info input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dparallel.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L135) · [netcdf_par.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L39) · [netcdf_par.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L41)


<a id="method-capi_173bc46b24a3d575"></a>
## `nc_open_par_fortran`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Имя файла для dataset netCDF, который нужно открыть. |
| `mode` | `int` | flag открытого режима может быть NC_WRITE (для доступа для чтения/записи) или NC_NOWRITE (для доступа read-only). |
| `comm` | `int` | коммуникатор MPI, определяющий процессы, участвующие в параллельном вводе-выводе в этот файл. |
| `info` | `int` | Информационный object MPI, содержащий подсказки ввода-вывода, или MPI_INFO_NULL. |
| `ncidp` | `@int` | pointer на место, где будет сохранен возвращенный netCDF ID .  nc_open_par() возвращает значение NC_NOERR, если ошибок не произошло. В противном случае возвращаемый статус указывает на ошибку. Возможные причины ошибок: |

```c
EXTERNL int nc_open_par_fortran ( const char * path , int mode , int comm , int info , int * ncidp )
```

Это то же самое, что и nc_open_par(), но принимает данные связи/информации MPI как integer.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Неверные parameter.
::NC_ENOTNC Это не файл netCDF.
::NC_ENOMEM Недостаточно memory.
::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

**Форма вызова [`nc_open_par_fortran`](../document.lm2#L64232):**

```lm2
document\netcdf\netcdf\nc_open_par_fortran(input_path input_mode input_comm input_info input_ncidp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dparallel.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L228) · [netcdf_par.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L53)


<a id="method-capi_32e8f265188f9575"></a>
## `nc_plugin_path_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `@c.NCPluginList` | pointer на object NCPluginList |

```c
EXTERNL int nc_plugin_path_get ( NCPluginList * dirs )
```

Возвращает текущую последовательность каталогов во внутреннем глобальном списке путей плагина. Поскольку эта function не изменяет путь к плагину, ее можно вызвать в любое время.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`nc_plugin_path_get`](../document.lm2#L71583):**

```lm2
document\netcdf\netcdf\nc_plugin_path_get(input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_filter.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L144) · [netcdf_filter.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L158)


<a id="method-capi_ddc57a2346b53e77"></a>
## `nc_plugin_path_ndirs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndirsp` | `@size_t` | здесь возвращается длина |

```c
EXTERNL int nc_plugin_path_ndirs ( size_t * ndirsp )
```

Возвращает длину текущей последовательности каталогов во внутреннем глобальном списке путей плагина.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`nc_plugin_path_ndirs`](../document.lm2#L71688):**

```lm2
document\netcdf\netcdf\nc_plugin_path_ndirs(input_ndirsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_filter.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L134) · [netcdf_filter.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L142)


<a id="method-capi_1de7e09f1ec9d46a"></a>
## `nc_plugin_path_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `@c.NCPluginList` | pointer на object NCPluginList, содержащий количество и вектор путей к каталогам |

```c
EXTERNL int nc_plugin_path_set ( NCPluginList * dirs )
```

Очистите текущую последовательность внутренних путей и замените argument последовательности каталогов.

Использование argument paths NULL или argument npaths 0 очистит набор путей к плагинам.

Очистите текущую последовательность внутренних путей и замените argument последовательности каталогов.
Использование argument dirs->ndirs 0 очистит набор каталогов плагинов.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`nc_plugin_path_set`](../document.lm2#L71590):**

```lm2
document\netcdf\netcdf\nc_plugin_path_set(input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dplugins.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dplugins.c#L260) · [netcdf_filter.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L160) · [netcdf_filter.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L171)


<a id="method-capi_eebf060127c71c90"></a>
## `nc_put_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const void * op )
```

Напишите атрибут любого type.

nc_put_att_double_example Пример

Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     static double rh_range[] = {0.0, 100.0};
     static char title[] = "example netCDF dataset";
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_put_att_double (ncid, rh_id, "valid_range",
                                 NC_DOUBLE, 2, rh_range);
     if (status != NC_NOERR) handle_error(status);
     status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                               strlen(title), title)
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_put_att`](../document.lm2#L66250):**

```lm2
document\netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L163) · [netcdf.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L843) · [netcdf.h:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L845)


<a id="method-capi_dfbd7069f7a99e8a"></a>
## `nc_put_att_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_double ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const double * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_double`](../document.lm2#L65937):**

```lm2
document\netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L436) · [netcdf.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1202)


<a id="method-capi_66a0407552c51613"></a>
## `nc_put_att_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_float ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const float * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_float`](../document.lm2#L66010):**

```lm2
document\netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L402) · [netcdf.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1195)


<a id="method-capi_7ee46ba28cc7dcb6"></a>
## `nc_put_att_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_int ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const int * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_int`](../document.lm2#L66273):**

```lm2
document\netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L334) · [netcdf.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1181)


<a id="method-capi_605c14f0ea21384e"></a>
## `nc_put_att_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_long ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_long`](../document.lm2#L66076):**

```lm2
document\netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L368) · [netcdf.h:1188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1188)


<a id="method-capi_983b6ea09ddacccb"></a>
## `nc_put_att_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_longlong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long long * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_longlong`](../document.lm2#L66447):**

```lm2
document\netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L572) · [netcdf.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1223)


<a id="method-capi_036eaa37e78da882"></a>
## `nc_put_att_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_schar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const signed char * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_schar`](../document.lm2#L65987):**

```lm2
document\netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L232) · [netcdf.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1167)


<a id="method-capi_f20388807a49f1ee"></a>
## `nc_put_att_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_short ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const short * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_short`](../document.lm2#L66379):**

```lm2
document\netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L300) · [netcdf.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1174)


<a id="method-capi_aa640125aac65fd6"></a>
## `nc_put_att_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_string ( int ncid , int varid , const char * name , size_t len , const char * * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_string`](../document.lm2#L66317):**

```lm2
document\netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L48) · [netcdf.h:1153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1153)


<a id="method-capi_090a6d7088166c4a"></a>
## `nc_put_att_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `len` | `size_t` | Длина текстового array. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | pointer на начало array символов. |

```c
EXTERNL int nc_put_att_text ( int ncid , int varid , const char * name , size_t len , const char * op )
```

Начать {put,get}_att

nc_put_att_text_example Пример

Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     static double rh_range[] = {0.0, 100.0};
     static char title[] = "example netCDF dataset";
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_put_att_double (ncid, rh_id, "valid_range",
                                 NC_DOUBLE, 2, rh_range);
     if (status != NC_NOERR) handle_error(status);
     status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                               strlen(title), title)
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_put_att_text`](../document.lm2#L66226):**

```lm2
document\netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L85) · [netcdf.h:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1144) · [netcdf.h:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1146)


<a id="method-capi_7b5964304d38f6c4"></a>
## `nc_put_att_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_ubyte ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )
```

Начало устаревшего, то же, что и function с заменой "_ubyte" на "_uchar".

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_ubyte`](../document.lm2#L66191):**

```lm2
document\netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L470) · [netcdf.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1901) · [netcdf.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1903)


<a id="method-capi_329fa4ee191b3574"></a>
## `nc_put_att_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_uchar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_uchar`](../document.lm2#L66204):**

```lm2
document\netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L266) · [netcdf.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1160)


<a id="method-capi_87a553618a5233ab"></a>
## `nc_put_att_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_uint ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned int * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_uint`](../document.lm2#L66053):**

```lm2
document\netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L538) · [netcdf.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1216)


<a id="method-capi_6890c5a73bcbb01a"></a>
## `nc_put_att_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_ulonglong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned long long * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_ulonglong`](../document.lm2#L66137):**

```lm2
document\netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L607) · [netcdf.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1230)


<a id="method-capi_0f56d712779c364d"></a>
## `nc_put_att_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл или группа NetCDF ID. |
| `varid` | `int` | Переменная ID или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `xtype` | `c.nc_type` | type записываемого атрибута. Данные будут преобразованы в этот type. |
| `len` | `size_t` | Количество значений, предоставленных для атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | pointer на одно или несколько значений. |

```c
EXTERNL int nc_put_att_ushort ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned short * op )
```

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Недопустимое или глобальное значение _FillValue.
::NC_ENOTVAR Не удалось найти вариант.
::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

**Форма вызова [`nc_put_att_ushort`](../document.lm2#L66296):**

```lm2
document\netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dattput.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L504) · [netcdf.h:1209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1209)


<a id="method-capi_fbb74916c051a8c7"></a>
## `nc_put_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var ( int ncid , int varid , const void * op )
```

Напишите целую переменную любого type.

**Native result:** `int`.

**Форма вызова [`nc_put_var`](../document.lm2#L69465):**

```lm2
document\netcdf\netcdf\nc_put_var(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L896) · [netcdf.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L898) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0e65af8e3e8bb5d8"></a>
## `nc_put_var1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1 ( int ncid , int varid , const size_t * indexp , const void * op )
```

Напишите одно значение.

**Native result:** `int`.

**Форма вызова [`nc_put_var1`](../document.lm2#L67344):**

```lm2
document\netcdf\netcdf\nc_put_var1(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L904) · [netcdf.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L906) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_26c7b209d53cd3a6"></a>
## `nc_put_var1_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_double ( int ncid , int varid , const size_t * indexp , const double * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_double`](../document.lm2#L69179):**

```lm2
document\netcdf\netcdf\nc_put_var1_double(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1330) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0f3fb3be19ae7fba"></a>
## `nc_put_var1_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_float ( int ncid , int varid , const size_t * indexp , const float * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_float`](../document.lm2#L69237):**

```lm2
document\netcdf\netcdf\nc_put_var1_float(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1324) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7a60a4a0c99ebb1a"></a>
## `nc_put_var1_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_int ( int ncid , int varid , const size_t * indexp , const int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_int`](../document.lm2#L68698):**

```lm2
document\netcdf\netcdf\nc_put_var1_int(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1312) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_79325b498fb649ac"></a>
## `nc_put_var1_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_long ( int ncid , int varid , const size_t * indexp , const long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_long`](../document.lm2#L68930):**

```lm2
document\netcdf\netcdf\nc_put_var1_long(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1318) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f36296f0dde88893"></a>
## `nc_put_var1_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_longlong ( int ncid , int varid , const size_t * indexp , const long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_longlong`](../document.lm2#L68638):**

```lm2
document\netcdf\netcdf\nc_put_var1_longlong(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1352) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_72469a1f8411edef"></a>
## `nc_put_var1_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_schar ( int ncid , int varid , const size_t * indexp , const signed char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_schar`](../document.lm2#L68580):**

```lm2
document\netcdf\netcdf\nc_put_var1_schar(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1296) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9d02c41003ebfc26"></a>
## `nc_put_var1_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_short ( int ncid , int varid , const size_t * indexp , const short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_short`](../document.lm2#L68898):**

```lm2
document\netcdf\netcdf\nc_put_var1_short(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1304) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e498384723b9fabe"></a>
## `nc_put_var1_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_string ( int ncid , int varid , const size_t * indexp , const char * * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_string`](../document.lm2#L69253):**

```lm2
document\netcdf\netcdf\nc_put_var1_string(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1368) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7ef2193a767e418f"></a>
## `nc_put_var1_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_text ( int ncid , int varid , const size_t * indexp , const char * op )
```

Начать {put,get}_var1

**Native result:** `int`.

**Форма вызова [`nc_put_var1_text`](../document.lm2#L68274):**

```lm2
document\netcdf\netcdf\nc_put_var1_text(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1279) · [netcdf.h:1282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1282) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ad25bf415c38d35c"></a>
## `nc_put_var1_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_ubyte ( int ncid , int varid , const size_t * indexp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_ubyte`](../document.lm2#L67404):**

```lm2
document\netcdf\netcdf\nc_put_var1_ubyte(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1909) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c44ce604ae02b3f0"></a>
## `nc_put_var1_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_uchar ( int ncid , int varid , const size_t * indexp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_uchar`](../document.lm2#L67412):**

```lm2
document\netcdf\netcdf\nc_put_var1_uchar(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1288) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fd5505d3f5ae778d"></a>
## `nc_put_var1_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_uint ( int ncid , int varid , const size_t * indexp , const unsigned int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_uint`](../document.lm2#L68914):**

```lm2
document\netcdf\netcdf\nc_put_var1_uint(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1344) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_167dbf546830a2aa"></a>
## `nc_put_var1_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_ulonglong ( int ncid , int varid , const size_t * indexp , const unsigned long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_ulonglong`](../document.lm2#L68155):**

```lm2
document\netcdf\netcdf\nc_put_var1_ulonglong(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1360) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1be12ab7e20fbbab"></a>
## `nc_put_var1_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var1_ushort ( int ncid , int varid , const size_t * indexp , const unsigned short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var1_ushort`](../document.lm2#L68090):**

```lm2
document\netcdf\netcdf\nc_put_var1_ushort(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1336) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1242e5a89d5a12ff"></a>
## `nc_put_var_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_double ( int ncid , int varid , const double * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_double`](../document.lm2#L66854):**

```lm2
document\netcdf\netcdf\nc_put_var_double(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1794) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c0b6619bd583fc5b"></a>
## `nc_put_var_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_float ( int ncid , int varid , const float * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_float`](../document.lm2#L66868):**

```lm2
document\netcdf\netcdf\nc_put_var_float(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1788) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2efa108038890ad2"></a>
## `nc_put_var_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_int ( int ncid , int varid , const int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_int`](../document.lm2#L66882):**

```lm2
document\netcdf\netcdf\nc_put_var_int(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1776) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ecc50dd14c949114"></a>
## `nc_put_var_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_long ( int ncid , int varid , const long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_long`](../document.lm2#L67039):**

```lm2
document\netcdf\netcdf\nc_put_var_long(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1782) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7006effbc3cf1be1"></a>
## `nc_put_var_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_longlong ( int ncid , int varid , const long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_longlong`](../document.lm2#L67070):**

```lm2
document\netcdf\netcdf\nc_put_var_longlong(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1812) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_475a97cb4a6fdeaa"></a>
## `nc_put_var_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_schar ( int ncid , int varid , const signed char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_schar`](../document.lm2#L67098):**

```lm2
document\netcdf\netcdf\nc_put_var_schar(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1764) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ac76c64d3b9296dd"></a>
## `nc_put_var_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_short ( int ncid , int varid , const short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_short`](../document.lm2#L67084):**

```lm2
document\netcdf\netcdf\nc_put_var_short(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1770) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f740ee1176140d21"></a>
## `nc_put_var_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_string ( int ncid , int varid , const char * * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_string`](../document.lm2#L66840):**

```lm2
document\netcdf\netcdf\nc_put_var_string(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1824) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5890863367ed3b36"></a>
## `nc_put_var_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_text ( int ncid , int varid , const char * op )
```

Начать {put,get}_var

**Native result:** `int`.

**Форма вызова [`nc_put_var_text`](../document.lm2#L66568):**

```lm2
document\netcdf\netcdf\nc_put_var_text(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1749) · [netcdf.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1752) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c8b8bccd2667545f"></a>
## `nc_put_var_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_ubyte ( int ncid , int varid , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_ubyte`](../document.lm2#L69401):**

```lm2
document\netcdf\netcdf\nc_put_var_ubyte(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1937) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_35f6559489961d68"></a>
## `nc_put_var_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_uchar ( int ncid , int varid , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_uchar`](../document.lm2#L69408):**

```lm2
document\netcdf\netcdf\nc_put_var_uchar(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1758) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_090f058fefb61fd2"></a>
## `nc_put_var_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_uint ( int ncid , int varid , const unsigned int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_uint`](../document.lm2#L69422):**

```lm2
document\netcdf\netcdf\nc_put_var_uint(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1806) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ec372efccb0ca21b"></a>
## `nc_put_var_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_ulonglong ( int ncid , int varid , const unsigned long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_ulonglong`](../document.lm2#L69436):**

```lm2
document\netcdf\netcdf\nc_put_var_ulonglong(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1818) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b4c06a52b498625a"></a>
## `nc_put_var_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_var_ushort ( int ncid , int varid , const unsigned short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_var_ushort`](../document.lm2#L69450):**

```lm2
document\netcdf\netcdf\nc_put_var_ushort(input_ncid input_varid input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1800) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c839cd27849faf59"></a>
## `nc_put_vara`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , const void * op )
```

Напишите array значений.

**Native result:** `int`.

**Форма вызова [`nc_put_vara`](../document.lm2#L67449):**

```lm2
document\netcdf\netcdf\nc_put_vara(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L913) · [netcdf.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L915) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_db39e07f68c68dfa"></a>
## `nc_put_vara_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const double * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_double`](../document.lm2#L68990):**

```lm2
document\netcdf\netcdf\nc_put_vara_double(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1435) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2879f84372d9381a"></a>
## `nc_put_vara_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const float * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_float`](../document.lm2#L68257):**

```lm2
document\netcdf\netcdf\nc_put_vara_float(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1427) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_41e96f4e4d6a1f0c"></a>
## `nc_put_vara_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_int`](../document.lm2#L67430):**

```lm2
document\netcdf\netcdf\nc_put_vara_int(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1411) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_37698ac5061b2777"></a>
## `nc_put_vara_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_long`](../document.lm2#L68448):**

```lm2
document\netcdf\netcdf\nc_put_vara_long(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1419) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_bdcb7fab8a1299e1"></a>
## `nc_put_vara_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_longlong`](../document.lm2#L68506):**

```lm2
document\netcdf\netcdf\nc_put_vara_longlong(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1459) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_580e5594aefd24d9"></a>
## `nc_put_vara_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const signed char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_schar`](../document.lm2#L67327):**

```lm2
document\netcdf\netcdf\nc_put_vara_schar(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1395) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_04cf3ef355159d95"></a>
## `nc_put_vara_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_short`](../document.lm2#L69061):**

```lm2
document\netcdf\netcdf\nc_put_vara_short(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1403) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_07f58ba0a17c0142"></a>
## `nc_put_vara_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_string`](../document.lm2#L69163):**

```lm2
document\netcdf\netcdf\nc_put_vara_string(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1475) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e759c4be5d2e7508"></a>
## `nc_put_vara_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * op )
```

Начать {put,get}_vara

**Native result:** `int`.

**Форма вызова [`nc_put_vara_text`](../document.lm2#L67721):**

```lm2
document\netcdf\netcdf\nc_put_vara_text(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1376) · [netcdf.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1379) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_63fc7bedf91e7e6d"></a>
## `nc_put_vara_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_ubyte`](../document.lm2#L68130):**

```lm2
document\netcdf\netcdf\nc_put_vara_ubyte(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1915) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7456a781804fc3fe"></a>
## `nc_put_vara_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_uchar`](../document.lm2#L68139):**

```lm2
document\netcdf\netcdf\nc_put_vara_uchar(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1387) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e79a39c52e3c98a4"></a>
## `nc_put_vara_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_uint`](../document.lm2#L67497):**

```lm2
document\netcdf\netcdf\nc_put_vara_uint(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1451) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_16f535464358e122"></a>
## `nc_put_vara_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_ulonglong`](../document.lm2#L68406):**

```lm2
document\netcdf\netcdf\nc_put_vara_ulonglong(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1467) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_3c567c40cf6750d0"></a>
## `nc_put_vara_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vara_ushort`](../document.lm2#L67558):**

```lm2
document\netcdf\netcdf\nc_put_vara_ushort(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1443) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_6d48329350e69b9e"></a>
## `nc_put_varm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const void * op )
```

Запишите сопоставленные фрагменты array значений.

**Native result:** `int`.

**Форма вызова [`nc_put_varm`](../document.lm2#L67540):**

```lm2
document\netcdf\netcdf\nc_put_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L935) · [netcdf.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L937) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1427550fef33cabf"></a>
## `nc_put_varm_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const double * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_double`](../document.lm2#L67702):**

```lm2
document\netcdf\netcdf\nc_put_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1689) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_524bf85180a8e6d4"></a>
## `nc_put_varm_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const float * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_float`](../document.lm2#L67269):**

```lm2
document\netcdf\netcdf\nc_put_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1679) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_60016076b4bbc8a6"></a>
## `nc_put_varm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_int`](../document.lm2#L68112):**

```lm2
document\netcdf\netcdf\nc_put_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1659) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ffb52f692b54d4e0"></a>
## `nc_put_varm_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_long`](../document.lm2#L68195):**

```lm2
document\netcdf\netcdf\nc_put_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1669) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_58d8832afaedb96f"></a>
## `nc_put_varm_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_longlong`](../document.lm2#L69201):**

```lm2
document\netcdf\netcdf\nc_put_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1719) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_175f4b593dea77ad"></a>
## `nc_put_varm_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const signed char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_schar`](../document.lm2#L67961):**

```lm2
document\netcdf\netcdf\nc_put_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1639) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_31ae203d94245f99"></a>
## `nc_put_varm_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_short`](../document.lm2#L69145):**

```lm2
document\netcdf\netcdf\nc_put_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1649) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e6e62221957414c9"></a>
## `nc_put_varm_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_string`](../document.lm2#L68564):**

```lm2
document\netcdf\netcdf\nc_put_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1739) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_54c7354e2366437e"></a>
## `nc_put_varm_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * op )
```

Начать {put,get}_varm

**Native result:** `int`.

**Форма вызова [`nc_put_varm_text`](../document.lm2#L68370):**

```lm2
document\netcdf\netcdf\nc_put_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1616) · [netcdf.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1619) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_85a7c08085c194a3"></a>
## `nc_put_varm_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_ubyte`](../document.lm2#L67983):**

```lm2
document\netcdf\netcdf\nc_put_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1929) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f84c178b3dcc7273"></a>
## `nc_put_varm_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_uchar`](../document.lm2#L67994):**

```lm2
document\netcdf\netcdf\nc_put_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1629) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4561601d1b3a8a95"></a>
## `nc_put_varm_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_uint`](../document.lm2#L69123):**

```lm2
document\netcdf\netcdf\nc_put_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1709) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_260a51b0ca474002"></a>
## `nc_put_varm_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_ulonglong`](../document.lm2#L69311):**

```lm2
document\netcdf\netcdf\nc_put_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1729) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9e1dcccbf8c75443"></a>
## `nc_put_varm_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_varm_ushort`](../document.lm2#L67784):**

```lm2
document\netcdf\netcdf\nc_put_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1699) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_cbe044c35f1a5049"></a>
## `nc_put_vars`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const void * op )
```

Запишите фрагменты array значений.

**Native result:** `int`.

**Форма вызова [`nc_put_vars`](../document.lm2#L68331):**

```lm2
document\netcdf\netcdf\nc_put_vars(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L923) · [netcdf.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L925) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5d4cd1806a999c41"></a>
## `nc_put_vars_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const double * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_double`](../document.lm2#L67874):**

```lm2
document\netcdf\netcdf\nc_put_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1556) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1679ba527cf90511"></a>
## `nc_put_vars_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const float * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_float`](../document.lm2#L69371):**

```lm2
document\netcdf\netcdf\nc_put_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1546) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5eed9b0e07b8eebc"></a>
## `nc_put_vars_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_int`](../document.lm2#L68842):**

```lm2
document\netcdf\netcdf\nc_put_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1526) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_785bd341612e8110"></a>
## `nc_put_vars_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_long`](../document.lm2#L68074):**

```lm2
document\netcdf\netcdf\nc_put_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1536) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4a27ddb5070b4ab1"></a>
## `nc_put_vars_longlong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_longlong`](../document.lm2#L69081):**

```lm2
document\netcdf\netcdf\nc_put_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1586) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_55a7138402b39aed"></a>
## `nc_put_vars_schar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const signed char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_schar`](../document.lm2#L69273):**

```lm2
document\netcdf\netcdf\nc_put_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1506) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_37079110469ab295"></a>
## `nc_put_vars_short`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_short`](../document.lm2#L68488):**

```lm2
document\netcdf\netcdf\nc_put_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1516) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ab2d03b39bb6276f"></a>
## `nc_put_vars_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_string`](../document.lm2#L69010):**

```lm2
document\netcdf\netcdf\nc_put_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1606) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e7f60fbf9747d967"></a>
## `nc_put_vars_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * op )
```

Начать {put,get}_vars

**Native result:** `int`.

**Форма вызова [`nc_put_vars_text`](../document.lm2#L68719):**

```lm2
document\netcdf\netcdf\nc_put_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1483) · [netcdf.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1486) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b4e6abba1cea451b"></a>
## `nc_put_vars_ubyte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_ubyte`](../document.lm2#L67469):**

```lm2
document\netcdf\netcdf\nc_put_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1921) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ab18b33c1b4f2f53"></a>
## `nc_put_vars_uchar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_uchar`](../document.lm2#L67479):**

```lm2
document\netcdf\netcdf\nc_put_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1496) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_18b6ad228f421465"></a>
## `nc_put_vars_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned int * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_uint`](../document.lm2#L68468):**

```lm2
document\netcdf\netcdf\nc_put_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1576) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7ade7ed717bf1a98"></a>
## `nc_put_vars_ulonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned long long * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_ulonglong`](../document.lm2#L67517):**

```lm2
document\netcdf\netcdf\nc_put_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1596) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5a559ab4e30553f6"></a>
## `nc_put_vars_ushort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] ID открытого netCDF dataset или group, содержащего переменную. |
| `varid` | `int` | [in] ID переменной в этом netCDF dataset или group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Входной buffer со значениями переменной, записываемыми для выбранных элементов. |

```c
EXTERNL int nc_put_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned short * op )
```

**Native result:** `int`.

**Форма вызова [`nc_put_vars_ushort`](../document.lm2#L68542):**

```lm2
document\netcdf\netcdf\nc_put_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1566) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d846a8435725ec33"></a>
## `nc_put_vlen_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `typeid1` | `int` | Типовой идентификатор VLEN. |
| `vlen_element` | `@` | pointer на элемент VLEN. |
| `len` | `size_t` | Длина элемента VLEN. |
| `data` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Данные VLEN. |

```c
EXTERNL int nc_put_vlen_element ( int ncid , int typeid1 , void * vlen_element , size_t len , const void * data )
```

Поместите или получите один элемент в array vlen.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный `ncid`.
::NC_EBADTYPE Неверный идентификатор type.
::NC_ENOTNC4 Не включен файл netCDF-4  или классическая модель.
::NC_EHDFERR Об ошибке сообщил слой HDF5.
::NC_EPERM Попытка записи в файл, доступный read-only.

**Форма вызова [`nc_put_vlen_element`](../document.lm2#L69814):**

```lm2
document\netcdf\netcdf\nc_put_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvlen.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L130) · [netcdf.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L829) · [netcdf.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L831)


<a id="method-capi_d543c83e660c4612"></a>
## `nc_rc_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ключевое field записи таблицы |

```c
EXTERNL char * nc_rc_get ( const char * key )
```

Получите значение, соответствующее ключу | вернуть NULL; вызывающий абонент освобождает результат

Наиболее распространенным случаем является получение наиболее общего значения ключа, где наиболее общее означает, что URL-путь и порт хоста имеют значение null. Таким образом, эта function возвращает значение, связанное с ключом, где запись .rc имеет простую форму "key=value".
Если эта запись не найдена, верните NULL.

**Результат:** значение, соответствующее ключу - вызывающий объект освобождает NULL, если не существует записи в форме ключ=значение

**Форма вызова [`nc_rc_get`](../document.lm2#L63561):**

```lm2
document\netcdf\netcdf\nc_rc_get(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [drc.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L67) · [netcdf.h:2169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2169) · [netcdf.h:2170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2170)


<a id="method-capi_6f80f1824e2da9bf"></a>
## `nc_rc_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int nc_rc_set ( const char * key , const char * value )
```

Установить/перезаписать значение, соответствующее ключу

Установите простой ключ = значение в таблице .rc.
Перезапишет любое существующее значение.

**Результат:** NC_NOERR в случае успеха NC_EINVAL в случае неудачи

**Форма вызова [`nc_rc_set`](../document.lm2#L63574):**

```lm2
document\netcdf\netcdf\nc_rc_set(input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [drc.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L96) · [netcdf.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2172) · [netcdf.h:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2173)


<a id="method-capi_bfa47070e49547bd"></a>
## `nc_reclaim_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | корневой идентификатор |
| `xtypeid` | `c.nc_type` | type идентификатора |
| `memory` | `@` | ptr в memory верхнего уровня для восстановления |
| `nelems` | `size_t` | количество instance type в блоке memory |

```c
EXTERNL int nc_reclaim_data ( int ncid , nc_type xtypeid , void * memory , size_t nelems )
```

Восстановить array instance произвольного type. Эта function предназначена для использования, например. nc_get_vara или вход, например. nc_put_vara. Эта function рекурсивно обходит instance верхнего уровня, чтобы восстановить любые вложенные данные, такие как vlen, string и т. д.

предупреждение: nc_reclaim_data не освобождает memory верхнего уровня, поскольку мы не знаем, как она была выделена.  Однако nc_reclaim_data_all пытается вернуть memory верхнего уровня.

предупреждение: все блоки данных ниже верхнего уровня (например, instance string) будут восстановлены, поэтому не вызывайте, если в instance есть какие-либо статические данные.

Должно работать для любого format netcdf.

**Результат:** error code

**Форма вызова [`nc_reclaim_data`](../document.lm2#L65578):**

```lm2
document\netcdf\netcdf\nc_reclaim_data(input_ncid input_xtypeid input_memory input_nelems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dinstance.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L63) · [netcdf.h:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1862) · [netcdf.h:1880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1880)


<a id="method-capi_91b18bd7ff0dbd57"></a>
## `nc_reclaim_data_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | корневой идентификатор |
| `xtypeid` | `c.nc_type` | — |
| `memory` | `@` | ptr в memory верхнего уровня для восстановления |
| `nelems` | `size_t` | количество instance type в блоке memory |

```c
EXTERNL int nc_reclaim_data_all ( int ncid , nc_type xtypeid , void * memory , size_t nelems )
```

**Результат:** error code

**Форма вызова [`nc_reclaim_data_all`](../document.lm2#L65587):**

```lm2
document\netcdf\netcdf\nc_reclaim_data_all(input_ncid input_xtypeid input_memory input_nelems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dinstance.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L129) · [netcdf.h:1881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1881)


<a id="method-capi_c6b88487eb0d176d"></a>
## `nc_redef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |

```c
EXTERNL int nc_redef ( int ncid )
```

**Результат:** ::NC_NOERR — ошибок нет.

::NC_EBADID — неверный ncid.

::NC_EBADGRPID — ncid должен обозначать корневую группу файла, то есть группу, возвращённую nc_open() или nc_create().

::NC_EINDEFINE — режим определения уже включён.

::NC_EPERM — файл доступен read-only.

<h1>Пример</h1>

Пример использования nc_redef: открыть существующий dataset netCDF с именем foo.nc и перевести его в режим определения:

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_redef(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_redef`](../document.lm2#L63761):**

```lm2
document\netcdf\netcdf\nc_redef(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L944) · [netcdf.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1049)


<a id="method-capi_dafab09c9d2a89fb"></a>
## `nc_rename_att`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID переменной атрибута или ::NC_GLOBAL для глобального атрибута. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Атрибут `object_name`. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Новый атрибут `object_name`.  <h1>Example</h1>.  Вот пример использования nc_rename_att() для переименования единиц атрибута переменной в Units для переменной rh в существующем dataset netCDF с именем foo.nc: |

```c
EXTERNL int nc_rename_att ( int ncid , int varid , const char * name , const char * newname )
```

Переименуйте атрибут.

function nc_rename_att() изменяет имя атрибута. В классических format, если новое имя длиннее исходного, dataset netCDF должен находиться в режиме определения. В файлах netCDF-4/HDF5  атрибуты можно переименовать в любое время. Вы не можете переименовать атрибут, чтобы он имел то же имя, что и другой атрибут той же переменной.

**Результат:** ::NC_NOERR — ошибок нет.
::NC_EBADID — неверный ncid.
::NC_ENOTVAR — неверный varid.
::NC_EBADNAME — недопустимое имя.
::NC_EMAXNAME — новое имя слишком длинное.
::NC_EINVAL — имя или новое имя не указано.
::NC_ENAMEINUSE — имя уже используется.
::NC_EPERM — файл был открыт read-only.
::NC_ENOTINDEFINE — файл не находится в режиме определения.
::NC_ENOTATT — атрибут не найден.
::NC_EHDFERR — ошибка на уровне HDF5.
::NC_ENOMEM — недостаточно memory.

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_rename_att(ncid, rh_id, "units", "Units");
     if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_rename_att`](../document.lm2#L65905):**

```lm2
document\netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [datt.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L56) · [netcdf.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1138)


<a id="method-capi_340875e933582206"></a>
## `nc_rename_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `dimid` | `int` | Размерность ID из предыдущего вызова nc_inq_dimid() или nc_def_dim(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Новое имя измерения. Должна быть string с нулевым завершением и длиной меньше ::NC_MAX_NAME. |

```c
EXTERNL int nc_rename_dim ( int ncid , int dimid , const char * name )
```

Переименуйте измерение.

Эта function переименовывает существующее измерение в dataset netCDF, открытом для записи. Вы не можете переименовать измерение, чтобы оно имело то же имя, что и другое измерение.

Для файлов netCDF classic и 64-битового offset, если новое имя длиннее старого имени, которое было записано на диск, dataset netCDF должен находиться в режиме определения.

Для файлов netCDF-4  длина имени не сверяется с длиной старого имени, даже для файлов классической модели. Это связано со сложностью точного воспроизведения поведения классической библиотеки в данном случае.

nc_rename_dim_example Пример

Вот пример использования nc_rename_dim для переименования измерения от широты к широте в существующем dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Недопустимый ID.
::NC_EBADDIM Недопустимый размер ID или имя.
::NC_ENAMEINUSE string соответствует используемому имени ::NC_ENOMEM Ошибка memory allocation (malloc) ::NC_EPERM Запись read-only ::NC_ENOTINDEFINE Не в режиме определения, новое имя длиннее старого.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid;
   ...
   status = nc_open("foo.nc", NC_WRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_redef(ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_rename_dim(ncid, latid, "latitude");
   if (status != NC_NOERR) handle_error(status);
   status = nc_enddef(ncid);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_rename_dim`](../document.lm2#L66476):**

```lm2
document\netcdf\netcdf\nc_rename_dim(input_ncid input_dimid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddim.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L225) · [netcdf.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1113)


<a id="method-capi_fc3a4c535165e382"></a>
## `nc_rename_grp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grpid` | `int` | [in] ID для рассматриваемой группы. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Новое название группы. |

```c
EXTERNL int nc_rename_grp ( int grpid , const char * name )
```

Переименование группы

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTNC4 Это не файл netCDF-4 .
::NC_EPERM Запись read-only.
::NC_EBADNAME Плохое имя.
::NC_ENAMEINUSE Имя уже используется.

**Форма вызова [`nc_rename_grp`](../document.lm2#L64674):**

```lm2
document\netcdf\netcdf\nc_rename_grp(input_grpid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L304) · [netcdf.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L724) · [netcdf.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L726)


<a id="method-capi_8ed84bddddd0cca2"></a>
## `nc_rename_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Новое имя переменной. |

```c
EXTERNL int nc_rename_var ( int ncid , int varid , const char * name )
```

Переименуйте переменную.

Эта function изменяет имя переменной netCDF в открытом файле или группе netCDF. Вы не можете переименовать переменную, чтобы она имела имя любой существующей переменной.

Для классического format, format битового offset 64 и netCDF-4/HDF5  с классическим режимом, если новое имя длиннее старого, dataset netCDF должен находиться в режиме определения.

Для файлов netCDF-4/HDF5  переименование переменной изменяет порядок переменных в файле. Переименованная переменная становится последней переменной в файле.

nc_rename_var_example Пример

Вот пример использования nc_rename_var для переименования переменной rh в rel_hum в существующем dataset netCDF с именем foo.nc:

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Неверное имя переменной. ID.
::NC_EBADNAME Неверное имя.
::NC_EMAXNAME Имя слишком длинное.
::NC_ENAMEINUSE Имя используется.
::NC_ENOMEM Недостаточно memory.

**Пример из документации:**

```c
   #include <netcdf.h>
   ...
   int  status;
   int  ncid;
   int  rh_id;
   ...
   status = nc_open("foo.nc", NC_WRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_redef(ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_varid (ncid, "rh", &rh_id);
   if (status != NC_NOERR) handle_error(status);
   status = nc_rename_var (ncid, rh_id, "rel_hum");
   if (status != NC_NOERR) handle_error(status);
   status = nc_enddef(ncid);
   if (status != NC_NOERR) handle_error(status);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_rename_var`](../document.lm2#L66538):**

```lm2
document\netcdf\netcdf\nc_rename_var(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L890) · [netcdf.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1268)


<a id="method-capi_fac1dc020b16d9c4"></a>
## `nc_set_alignment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `threshold` | `int` | Минимальный размер, к которому применяется alignment. |
| `alignment` | `int` | Значение alignment. |

```c
EXTERNL int nc_set_alignment ( int threshold , int alignment )
```

Установите свойство глобального alignment

Предоставьте function для хранения информации о глобальном alignment данных.
Повторные вызовы nc_set_alignment перезапишут любые существующие значения.

Если определено, то для каждого файла, созданного или открытого после вызова nc_set_alignment, и для каждой новой переменной, добавленной в файл, к этой переменной будут применяться самые последние установленные пороговые значения и значения alignment.

function nc_set_alignment приводит к тому, что новые данные, записанные в файл netCDF-4 , выравниваются на диске по указанному размеру блока. Чтобы быть эффективным, alignment должно соответствовать размеру блока системного диска или кратному ему. Этот параметр эффективен для MPI ввода-вывода и других параллельных систем.

Это компромисс между скоростью записи и размером файла. alignment оставляет пробелы между object файла. По умолчанию без alignment object файла записываются последовательно, без дыр. alignment не влияет на читаемость файла.

Настройки alignment применяются только косвенно, через function открытия файла. Сначала вызовите nc_set_alignment, затем nc_create или nc_open для одного или нескольких файлов. Текущие настройки alignment фиксируются при открытии каждого файла, а затем забываются при закрытии того же файла. Например, можно одновременно записывать разные файлы с разным alignment, чередуя вызовы nc_set_alignment и nc_open.

alignment применяется ко всем вновь записанным низкоуровневым файловым object порогового размера или выше, включая фрагменты переменных, атрибуты и внутреннюю инфраструктуру. alignment не привязано к переменной данных. Он может меняться между фрагментами данных одной и той же переменной в зависимости от истории файла.

Обратитесь к H5Pset_alignment в документации HDF5 для получения более подробной информации, взаимодействий и дополнительных правил.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Неверный ввод.

**Форма вызова [`nc_set_alignment`](../document.lm2#L64032):**

```lm2
document\netcdf\netcdf\nc_set_alignment(input_threshold input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddispatch.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L312) · [netcdf.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L632) · [netcdf.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L634)


<a id="method-capi_24a55a77eead9bfb"></a>
## `nc_set_base_pe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | Файл ID. |
| `pe` | `int` | База PE. |

```c
EXTERNL int nc_set_base_pe ( int ncid , int pe )
```

Устанавливает базовый элемент обработки (игнорируется).

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Передан неверный ncid.

устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости.

**Форма вызова [`nc_set_base_pe`](../document.lm2#L63846):**

```lm2
document\netcdf\netcdf\nc_set_base_pe(input_ncid input_pe)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1536) · [netcdf.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1984)


<a id="method-capi_a5e31e3fae1c95fd"></a>
## `nc_set_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Размер в byte для установки cache. Значение по умолчанию — 64 MB; . Значение по умолчанию можно изменить с помощью параметра настройки. --with-chunk-cache-size. |
| `nelems` | `size_t` | Количество элементов, которые будут храниться в cache. Это передается в parameter nslots function HDF5 H5Pset_cache(). Это должно быть простое число, по крайней мере в десять раз превышающее максимальное количество фрагментов, установленных в cache. Значение по умолчанию — 4133; значение по умолчанию может быть установлено с помощью опции настройки --with-chunk-cache-nelems. |
| `preemption` | `float` | Стратегия вытеснения, float между 0 и 1 включительно, указывает вес, в соответствии с которым фрагменты, которые были полностью прочитаны или записаны, наказываются при определении того, какие фрагменты следует сбросить из cache. Значение 0 означает, что полностью прочитанные или записанные фрагменты обрабатываются так же, как и другие фрагменты (вытеснение строго LRU), а значение 1 означает, что полностью прочитанные или записанные фрагменты всегда вытесняются перед другими фрагментами. Если ваше приложение читает или записывает данные только один раз, для него можно безопасно установить 1. В противном случае следует установить меньшее значение в зависимости от того, как часто вы перечитываете или перезаписываете одни и те же данные. Значение по умолчанию — 0.75; значение по умолчанию может быть установлено с помощью опции настройки --with-chunk-cache-preemption. |

```c
EXTERNL int nc_set_chunk_cache ( size_t size , size_t nelems , float preemption )
```

Установите размер cache, нелемы и политику вытеснения.

Установите размер cache фрагментов. Влияет только на файлы netCDF-4/HDF5 , открытые/созданные *после* его вызова.

cache фрагментов HDF5 для каждого dataset используется HDF5 при чтении и записи файлов. Размер cache фрагментов можно установить с помощью этой function (для всех переменных в файле) или на основе переменных с помощью nc_set_var_chunk_cache().

Увеличение размера cache помогает только в том случае, если шаблоны доступа к данным поддерживают это. Если данные читаются за один последовательный проход через файл, то cache особо не поможет. Если данные считываются из одного и того же файла несколько раз, cache фрагментов может повысить производительность.

Текущие настройки cache фрагментов на уровне файла можно получить с помощью nc_get_chunk_cache().

Дополнительную информацию о кэшировании HDF5 см. в разделе https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetCache..

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EINVAL Плохое упреждение.

**Форма вызова [`nc_set_chunk_cache`](../document.lm2#L71501):**

```lm2
document\netcdf\netcdf\nc_set_chunk_cache(input_size input_nelems input_preemption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nc4cache.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L16) · [netcdf.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1030) · [netcdf.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1032)


<a id="method-capi_e6289c52e78f81f8"></a>
## `nc_set_default_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `int` | Формат, который должен стать default. |
| `old_formatp` | `@int` | Pointer для получения предыдущего default. При NULL игнорируется. |

```c
EXTERNL int nc_set_default_format ( int format , int * old_formatp )
```

Установите format nc_create по умолчанию на NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4,  или NC_FORMAT_NETCDF4_CLASSIC.

**Native result:** `int`.

**Форма вызова [`nc_set_default_format`](../document.lm2#L70705):**

```lm2
document\netcdf\netcdf\nc_set_default_format(input_format input_old_formatp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1025) · [netcdf.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1028) · [nc.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/nc.c#L110) · [nc.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/nc.c#L111)


<a id="method-capi_575abd1be018824e"></a>
## `nc_set_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |
| `fillmode` | `int` | Желаемый режим заполнения dataset:::NC_NOFILL или ::NC_FILL. |
| `old_modep` | `@int` | pointer на местоположение возвращаемого текущего режима заполнения dataset перед этим вызовом:::NC_NOFILL или ::NC_FILL. |

```c
EXTERNL int nc_set_fill ( int ncid , int fillmode , int * old_modep )
```

Установите режим заполнения (только классический или файлы offset с bit 64).

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Указанный netCDF ID  не относится к открытому dataset netCDF.

::NC_EPERM Указанный netCDF ID  относится к dataset, открытому для доступа read-only.

::NC_EINVAL argument режима заполнения не является ни ::NC_NOFILL, ни ::NC_FILL.

<h1>Example</h1>.

Вот пример использования nc_set_fill() для установки режима nofill для последующих записей dataset netCDF с именем foo.nc:

**Пример из документации:**

```c
    #include <netcdf.h>
    ...
    int ncid, status, old_fill_mode;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...     write data with default prefilling behavior

    status = nc_set_fill(ncid, ::NC_NOFILL, &old_fill_mode);
    if (status != NC_NOERR) handle_error(status);

    ...    write data with no prefilling
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_set_fill`](../document.lm2#L70042):**

```lm2
document\netcdf\netcdf\nc_set_fill(input_ncid input_fillmode input_old_modep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1405) · [netcdf.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1021) · [netcdf.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1023)


<a id="method-capi_f1e5f414577b454d"></a>
## `nc_set_log_level`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_level` | `int` | Новый уровень логирования. |

```c
EXTERNL int nc_set_log_level ( int new_level )
```

Установите уровень журнала. 0 показывает только ошибки, 1 — только основные сообщения и т. д., а 5 показывает слишком много информации.

Используйте это, чтобы установить глобальный уровень журнала.

Установите для него значение NC_TURN_OFF_LOGGING (-1) , чтобы отключить ведение журнала. Установите значение 0, чтобы отображались только ошибки, и более высокие значения, чтобы отображать все больше и больше деталей журнала. Если ведение журнала не включено при сборке netCDF, эта function ничего не сделает.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_set_log_level`](../document.lm2#L64019):**

```lm2
document\netcdf\netcdf\nc_set_log_level(input_new_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nc4internal.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4internal.c#L1802) · [netcdf.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1944) · [netcdf.h:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1947)


<a id="method-capi_9d464f50b7e6f1ea"></a>
## `nc_set_meta_block_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Минимальный размер блока метаданных в byte или 0, чтобы использовать значение HDF5 по умолчанию (2048 byte). |

```c
EXTERNL int nc_set_meta_block_size ( size_t size )
```

Установите свойство глобального минимального размера блока метаданных HDF5.

Установите глобальный минимальный размер блока метаданных HDF5.

Если определено (размер > 0), это значение передается в качестве argument FAPL meta_block_size
 в H5Pset_meta_block_size для каждого файла netCDF-4/HDF5 , созданного или открытого после этого вызова. Установка размера 0 отключает переопределение и позволяет HDF5 использовать встроенное значение по умолчанию (byte 2048).

HDF5 записывает метаданные — B-деревья index фрагментов, заголовки атрибутов и другие structure бухгалтерского учета — в непрерывный блок в начале файла. Когда блок исчерпан, HDF5 добавляет новый блок после текущих данных и записывает его адрес в конец предыдущего блока, создавая связанную цепочку. Читатель должен выдать один дополнительный запрос ввода-вывода на каждое звено цепочки, что требует больших затрат по сравнению с удаленным storage. Достаточно большой meta_block_size сохраняет все метаданные в одном месте и устраняет накладные расходы на обход.

Повторные вызовы перезаписывают предыдущее значение. Эта настройка является глобальной, а не индивидуальной для каждого файла; оно применяется ко всем файлам, созданным или открытым после этого вызова, пока процесс не завершится или настройка не будет изменена.

Вызовите nc_set_meta_block_size перед nc_create или nc_open. Настройка фиксируется при открытии файла и забывается при его закрытии.
Несколько файлов с разными значениями могут сосуществовать, чередуя вызовы nc_set_meta_block_size и nc_create/nc_open .

Обратитесь к H5Pset_meta_block_size в документации HDF5 для получения информации об особенностях реализации, значениях по умолчанию и взаимодействии с другими свойствами FAPL.

**Результат:** ::NC_NOERR Нет ошибок.

**Форма вызова [`nc_set_meta_block_size`](../document.lm2#L71712):**

```lm2
document\netcdf\netcdf\nc_set_meta_block_size(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ddispatch.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L405) · [netcdf.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L640) · [netcdf.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L642)


<a id="method-capi_da8bfe0e26c036f7"></a>
## `nc_set_var_chunk_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open(), nc_create(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `size` | `size_t` | Общий размер cache фрагментов необработанных данных в byte. |
| `nelems` | `size_t` | Количество слотов фрагментов в cache фрагментов необработанных данных. |
| `preemption` | `float` | Вытеснение — значение между 0 и 1 включительно, которое указывает, сколько фрагментов, которые были полностью прочитаны, предпочтительны для вытеснения. Значение 0 означает, что полностью прочитанные фрагменты обрабатываются так же, как и другие фрагменты (вытеснение строго соответствует LRU), а значение единицы означает, что полностью прочитанные фрагменты всегда вытесняются раньше других фрагментов. |

```c
EXTERNL int nc_set_var_chunk_cache ( int ncid , int varid , size_t size , size_t nelems , float preemption )
```

Установите размер cache для каждой переменной, нелемы и политику вытеснения.

Измените настройки cache для фрагментированной переменной. Эта function позволяет пользователям контролировать объем memory, используемой в cache фрагментов для каждой переменной на уровне HDF5. Изменение cache фрагментов действует только до тех пор, пока файл не будет закрыт. После повторного открытия cache переменных фрагментов возвращается к значению по умолчанию.

Текущие настройки cache для каждой переменной можно получить с помощью nc_get_var_chunk_cache().

Значения по умолчанию для этих параметров можно изменить для всего файла с помощью nc_set_chunk_cache().

nc_def_var_chunk_cache_example Example.

В этом примере из nc_test4/tst_coords.c определена переменная, и для этой переменной изменяются настройки cache фрагментов.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.
::NC_ENOTVAR Недопустимая переменная ID.
::NC_ESTRICTNC3 Попытка операции netcdf-4 со строгим файлом nc3 netcdf-4.
::NC_EINVAL Неверный ввод

**Пример из документации:**

```c
   printf("**** testing setting cache values for coordinate variables...");
   {
   #define RANK_1 1
   #define DIM0_NAME "d0"
   #define CACHE_SIZE 1000000
   #define CACHE_NELEMS 1009
   #define CACHE_PREEMPTION .90

   int ncid, dimid, varid;
   char name_in[NC_MAX_NAME + 1];

   if (nc_create(FILE_NAME, NC_CLASSIC_MODEL|NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM0_NAME, NC_UNLIMITED, &dimid)) ERR;
   if (nc_def_var(ncid, DIM0_NAME, NC_DOUBLE, 1, &dimid, &varid)) ERR;
   if (nc_set_var_chunk_cache(ncid, varid, CACHE_SIZE, CACHE_NELEMS, CACHE_PREEMPTION)) ERR;
   if (nc_close(ncid)) ERR;

   ...
   }
   SUMMARIZE_ERR;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_set_var_chunk_cache`](../document.lm2#L70497):**

```lm2
document\netcdf\netcdf\nc_set_var_chunk_cache(input_ncid input_varid input_size input_nelems input_preemption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1335) · [netcdf.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1038) · [netcdf.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1040)


<a id="method-capi_c4d7a645dd224365"></a>
## `nc_show_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | [in] Ncid открытого файла. |

```c
EXTERNL int nc_show_metadata ( int ncid )
```

Показать метаданные библиотеки netCDF для файла в memory.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Неверный NCID.

**Форма вызова [`nc_show_metadata`](../document.lm2#L63768):**

```lm2
document\netcdf\netcdf\nc_show_metadata(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dgroup.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L325) · [netcdf.h:1953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1953) · [netcdf.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1955)


<a id="method-capi_9c6330ec89bf90b7"></a>
## `nc_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncerr` | `int` | номер ошибки |

```c
EXTERNL const char * nc_strerror ( int ncerr )
```

Учитывая номер ошибки, вернуть сообщение об ошибке.

Эта function возвращает статическую ссылку на string сообщения об ошибке, соответствующую integer статусу ошибки netCDF или номеру системной ошибки, предположительно возвращенному предыдущим вызовом какой-либо другой function netCDF. error code определены в netcdf.h.

**Результат:** короткая string, содержащая сообщение об ошибке.

Вот пример простой function обработки ошибок, которая использует nc_strerror() для печати сообщения об ошибке, соответствующего статусу ошибки netCDF, возвращенного из любого вызова function netCDF, а затем завершает работу:

**Пример из документации:**

```c
     #include <netcdf.h>
        ...
     void handle_error(int status) {
     if (status != NC_NOERR) {
        fprintf(stderr, "%s\n", nc_strerror(status));
        exit(-1);
        }
     }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_strerror`](../document.lm2#L63710):**

```lm2
document\netcdf\netcdf\nc_strerror(input_ncerr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [derror.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L61) · [netcdf.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L623)


<a id="method-capi_af9b767d51e2f314"></a>
## `nc_sync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF ID, из предыдущего вызова nc_open() или nc_create(). |

```c
EXTERNL int nc_sync ( int ncid )
```

**Результат:** ::NC_NOERR Нет ошибок.

::NC_EBADID Передан неверный ncid.

**Форма вызова [`nc_sync`](../document.lm2#L63774):**

```lm2
document\netcdf\netcdf\nc_sync(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dfile.c:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1157) · [netcdf.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1060)


<a id="method-capi_611929f078aaa144"></a>
## `nc_var_par_access`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | NetCDF или группа ID из предыдущего вызова nc_open_par(), nc_create_par(), nc_def_grp(),  или связанных function запроса, таких как nc_inq_ncid(). |
| `varid` | `int` | Переменная ID |
| `par_access` | `int` | NC_COLLECTIVE или NC_INDEPENDENT. |

```c
EXTERNL int nc_var_par_access ( int ncid , int varid , int par_access )
```

Измените переменную с независимого (по умолчанию) на коллективный доступ.

nc_var_par_access_example Пример

Вот пример из example/C/parallel_vara.c, который меняет параллельный доступ к переменной и затем записывает в нее.

**Результат:** ::NC_NOERR Нет ошибок.
::NC_EBADID Передан неверный ncid.
::NC_ENOTVAR Передан неверный вариант.
::NC_ENOPAR Файл не был открыт с помощью nc_open_par/nc_create_par.
::NC_EINVAL . Указан недопустимый par_access или попытка установить для фильтруемой переменной независимый доступ.

**Пример из документации:**

```c
#define NY 10
#define NX 4

    #include <mpi.h>
    #include <netcdf.h>
    #include <netcdf_par.h>
        ...
    char filename[128];
    int err, ncid, cmode, varid, dimid, dimid[2], buf[NY][NX];
    size_t global_ny, global_nx, start[2], count[2];
        ...
    global_ny = NY;
    global_nx = NX * nprocs;
        ...
    cmode = NC_CLOBBER;
    err = nc_create_par(filename, cmode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
        ...
    err = nc_def_dim(ncid, "Y", global_ny, &dimid[0]); ERR
    err = nc_def_dim(ncid, "X", global_nx, &dimid[1]); ERR
    err = nc_def_var(ncid, "var", NC_INT, 2, dimid, &varid); ERR
        ...
        ... set collective I/O globally (for all variables)
    err = nc_var_par_access(ncid, NC_GLOBAL, NC_COLLECTIVE); ERR

    err = nc_enddef(ncid); ERR
        ...
    start[0] = 0;
    start[1] = NX * rank;
    count[0] = NY;
    count[1] = NX;

    err = nc_put_vara_int(ncid, varid, start, count, &buf[0][0]); ERR

```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`nc_var_par_access`](../document.lm2#L63954):**

```lm2
document\netcdf\netcdf\nc_var_par_access(input_ncid input_varid input_par_access)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dparallel.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L292) · [netcdf_par.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L44) · [netcdf_par.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L47)


<a id="method-capi_b335966267a3c2e3"></a>
## `ncabort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |

```c
EXTERNL int ncabort ( int ncid )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncabort`](../document.lm2#L63780):**

```lm2
document\netcdf\netcdf\ncabort(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L689) · [netcdf.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2060)


<a id="method-capi_8e9783c87486e1a2"></a>
## `ncattcopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid_in` | `int` | файл ID для копирования. |
| `varid_in` | `int` | переменная ID или NC_GLOBAL для копирования. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |
| `ncid_out` | `int` | файл ID, в который нужно скопировать. |
| `varid_out` | `int` | переменная ID или NC_GLOBAL для копирования. |

```c
EXTERNL int ncattcopy ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncattcopy`](../document.lm2#L66598):**

```lm2
document\netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1495) · [netcdf.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2091)


<a id="method-capi_9d2a5e2658d08006"></a>
## `ncattdel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |

```c
EXTERNL int ncattdel ( int ncid , int varid , const char * name )
```

**Результат:** 1 для успеха или -1 для неудачи.

**Форма вызова [`ncattdel`](../document.lm2#L66546):**

```lm2
document\netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1590) · [netcdf.h:2101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2101)


<a id="method-capi_b57e992ea353a4f4"></a>
## `ncattget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID. |
| `varid` | `int` | переменная ID или NC_GLOBAL. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |
| `ip` | `@` | pointer, который получит данные атрибута. |

```c
EXTERNL int ncattget ( int ncid , int varid , const char * name , void * ip )
```

**Результат:** 1 для успеха или -1 для неудачи.

**Форма вызова [`ncattget`](../document.lm2#L66627):**

```lm2
document\netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1464) · [netcdf.h:2088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2088)


<a id="method-capi_39f60bce86f569df"></a>
## `ncattinq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |
| `xtypep` | `@c.nc_type` | pointer, который получит datatype. |
| `lenp` | `@int` | pointer, который получит длину. |

```c
EXTERNL int ncattinq ( int ncid , int varid , const char * name , nc_type * xtypep , int * lenp )
```

**Результат:** 1 для успеха или -1 для неудачи. (Это восхитительный артефакт ушедшей эпохи программирования на C, не так ли?)

**Форма вызова [`ncattinq`](../document.lm2#L66337):**

```lm2
document\netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1423) · [netcdf.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2085)


<a id="method-capi_7197bf271aee6b6a"></a>
## `ncattname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `attnum` | `int` | номер атрибута. |
| `name` | `@char` | имя атрибута. |

```c
EXTERNL int ncattname ( int ncid , int varid , int attnum , char * name )
```

**Результат:** attnum в случае успеха или -1 в случае неудачи.

**Форма вызова [`ncattname`](../document.lm2#L69728):**

```lm2
document\netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1528) · [netcdf.h:2095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2095)


<a id="method-capi_33cbc6002fe23da1"></a>
## `ncattput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID или NC_GLOBAL. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |
| `xtype` | `c.nc_type` | type атрибута. |
| `len` | `int` | длина атрибута. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | значение атрибута. |

```c
EXTERNL int ncattput ( int ncid , int varid , const char * name , nc_type xtype , int len , const void * op )
```

**Результат:** dimid или -1 в случае сбоя.

**Форма вызова [`ncattput`](../document.lm2#L66400):**

```lm2
document\netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1388) · [netcdf.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2081)


<a id="method-capi_2aabf8533281692c"></a>
## `ncattrename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя атрибута. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | новое имя. |

```c
EXTERNL int ncattrename ( int ncid , int varid , const char * name , const char * newname )
```

**Результат:** 1 для успеха или -1 для неудачи.

**Форма вызова [`ncattrename`](../document.lm2#L65914):**

```lm2
document\netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1559) · [netcdf.h:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2098)


<a id="method-capi_3f018a55c4a7a61b"></a>
## `ncaux_abort_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@` | — |

```c
EXTERNL int ncaux_abort_compound ( void * tag )
```

**Native result:** `int`.

**Форма вызова [`ncaux_abort_compound`](../document.lm2#L71570):**

```lm2
document\netcdf\netcdf\ncaux_abort_compound(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19e39dddf48a17da"></a>
## `ncaux_add_field`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@` | — |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `field_type` | `c.nc_type` | — |
| `ndims` | `int` | — |
| `dimsizes` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | — |

```c
EXTERNL int ncaux_add_field ( void * tag , const char * name , nc_type field_type , int ndims , const int * dimsizes )
```

**Native result:** `int`.

**Форма вызова [`ncaux_add_field`](../document.lm2#L71248):**

```lm2
document\netcdf\netcdf\ncaux_add_field(input_tag input_name input_field_type input_ndims input_dimsizes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f1f0a9d2b089e33"></a>
## `ncaux_begin_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `alignmode` | `int` | — |
| `tag` | `@@` | — |

```c
EXTERNL int ncaux_begin_compound ( int ncid , const char * name , int alignmode , void * * tag )
```

Этот код является вариантом кода H5detect.c из HDF5. Автор: Д. Хаймбигнер 10/7/2008

**Native result:** `int`.

**Форма вызова [`ncaux_begin_compound`](../document.lm2#L64841):**

```lm2
document\netcdf\netcdf\ncaux_begin_compound(input_ncid input_name input_alignmode input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L66) · [netcdf_aux.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L93)


<a id="method-capi_72273e0825b2e34f"></a>
## `ncaux_class_alignment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncclass` | `int` | - class type, для которого запрашивается alignment; исключает ENUM\|COMPOUND |
| `alignp` | `@size_t` | — |

```c
EXTERNL int ncaux_class_alignment ( int ncclass , size_t * alignp )
```

**Native result:** `int`.

**Форма вызова [`ncaux_class_alignment`](../document.lm2#L71046):**

```lm2
document\netcdf\netcdf\ncaux_class_alignment(input_ncclass input_alignp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L204) · [netcdf_aux.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L85)


<a id="method-capi_ecfbcbfadedf9650"></a>
## `ncaux_copy_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `xtype` | `int` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `copy` | `@` | — |

```c
EXTERNL int ncaux_copy_data ( int ncid , int xtype , void * memory , size_t count , void * copy )
```

**Native result:** `int`.

**Форма вызова `ncaux_copy_data`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [netcdf_aux.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fddf07b7e34051e8"></a>
## `ncaux_copy_data_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `xtype` | `int` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `copyp` | `@@` | — |

```c
EXTERNL int ncaux_copy_data_all ( int ncid , int xtype , void * memory , size_t count , void * * copyp )
```

**Native result:** `int`.

**Форма вызова `ncaux_copy_data_all`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [netcdf_aux.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5f90b7e05bef961"></a>
## `ncaux_dump_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `xtypeid` | `c.nc_type` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `buf` | `@@char` | — |

```c
EXTERNL int ncaux_dump_data ( int ncid , nc_type xtypeid , void * memory , size_t count , char * * buf )
```

**Native result:** `int`.

**Форма вызова [`ncaux_dump_data`](../document.lm2#L65605):**

```lm2
document\netcdf\netcdf\ncaux_dump_data(input_ncid input_xtypeid input_memory input_count input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb68850278fc5773"></a>
## `ncaux_end_compound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@` | — |
| `xtypeid` | `@c.nc_type` | — |

```c
EXTERNL int ncaux_end_compound ( void * tag , nc_type * xtypeid )
```

**Native result:** `int`.

**Форма вызова [`ncaux_end_compound`](../document.lm2#L71260):**

```lm2
document\netcdf\netcdf\ncaux_end_compound(input_tag input_xtypeid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42104e179737e248"></a>
## `ncaux_h5filterspec_fix8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | — |
| `decode` | `int` | — |

```c
EXTERNL void ncaux_h5filterspec_fix8 ( unsigned char * mem , int decode )
```

Эта function реализует алгоритмы преобразования byte 8 для HDF5. Перед вызовом *nc_def_var_filter* (если не использовалось *NC_parsefilterspec*) клиент должен вызвать эту function с argument декодирования, установленным в 0. Внутри кода фильтра эту function следует вызывать с argument декодирования, установленным на 1.

mem8 — это pointer на значение byte 8, которое необходимо исправить.
decode — 1, если function должна применять алгоритм декодирования byte 8, иначе применяется алгоритм кодирования.

**Native result:** `void`.

**Форма вызова [`ncaux_h5filterspec_fix8`](../document.lm2#L64646):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_fix8(input_mem input_decode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L388) · [netcdf_aux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L73)


<a id="method-capi_738a2f517956e1e0"></a>
## `ncaux_h5filterspec_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `c.lmx_scientific_formats_netcdf_struct_NC_H5_Filterspec_11693fb165` | — |

```c
EXTERNL void ncaux_h5filterspec_free ( struct NC_H5_Filterspec * f )
```

**Native result:** `void`.

**Форма вызова [`ncaux_h5filterspec_free`](../document.lm2#L63615):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_free(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6fd62d8451795de"></a>
## `ncaux_h5filterspec_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `txt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — string, содержащая спецификацию в виде последовательности констант, разделенных запятыми, где первая константа — это идентификатор фильтра, а остальные — parameter. |
| `idp` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | - сохраните здесь идентификатор проанализированного фильтра |
| `nparamsp` | `@size_t` | - хранить здесь количество parameter |
| `paramsp` | `c.lmx_scientific_formats_netcdf_unsigned_int_e81c80e7c7` | - хранить здесь вектор parameter; звонящий освобождается. |

```c
EXTERNL int ncaux_h5filterspec_parse ( const char * txt , unsigned int * idp , size_t * nparamsp , unsigned int * * paramsp )
```

Разобрать string спецификации фильтра в NC_FILTER_SPEC*. Обратите внимание, что это отличается от обычного случая тем, что function вызывается один раз, чтобы получить как количество parameter, так и сами parameter (отсюда и unsigned parameter int**).

**Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

**Форма вызова [`ncaux_h5filterspec_parse`](../document.lm2#L64053):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parse(input_txt input_idp input_nparamsp input_paramsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L418) · [netcdf_aux.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L69)


<a id="method-capi_215c11ea1bcdc4d6"></a>
## `ncaux_h5filterspec_parse_parameter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `txt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | - string, содержащая string parameter. |
| `nuiparamsp` | `@size_t` | - хранить здесь количество unsigned целых чисел |
| `uiparams` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | — |

```c
EXTERNL int ncaux_h5filterspec_parse_parameter ( const char * txt , size_t * nuiparamsp , unsigned int * uiparams )
```

Разберите string parameter фильтра на последовательность целых чисел без знака.

**Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

**Форма вызова [`ncaux_h5filterspec_parse_parameter`](../document.lm2#L64558):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(input_txt input_nuiparamsp input_uiparams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L507) · [netcdf_aux.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L71)


<a id="method-capi_b30e0d5384cd0b1e"></a>
## `ncaux_h5filterspec_parselist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `txt0` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `formatp` | `@int` | — |
| `nspecsp` | `@size_t` | — |
| `vectorp` | `c.lmx_scientific_formats_netcdf_struct_NC_H5_Filterspec_41d9c24a6d` | — |

```c
EXTERNL int ncaux_h5filterspec_parselist ( const char * txt0 , int * formatp , size_t * nspecsp , struct NC_H5_Filterspec * * * vectorp )
```

**Native result:** `int`.

**Форма вызова [`ncaux_h5filterspec_parselist`](../document.lm2#L64528):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parselist(input_txt0 input_formatp input_nspecsp input_vectorp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c44967fa4688704"></a>
## `ncaux_inq_any_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | — |
| `typeid` | `c.nc_type` | — |
| `name` | `@char` | — |
| `size` | `@size_t` | — |
| `basetypep` | `@c.nc_type` | — |
| `nfieldsp` | `@size_t` | — |
| `classp` | `@int` | — |

```c
EXTERNL int ncaux_inq_any_type ( int ncid , nc_type typeid , char * name , size_t * size , nc_type * basetypep , size_t * nfieldsp , int * classp )
```

**Native result:** `int`.

**Форма вызова [`ncaux_inq_any_type`](../document.lm2#L65757):**

```lm2
document\netcdf\netcdf\ncaux_inq_any_type(input_ncid input_typeid input_name input_size input_basetypep input_nfieldsp input_classp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efdddc69cc41b8fd"></a>
## `ncaux_parse_provenance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncprop` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | содержимое атрибута _NCProperties. |
| `pairsp` | `@@@char` | выделить и вернуть pointer на завершаемый вектор NULL пар (ключ, значение). |

```c
EXTERNL int ncaux_parse_provenance ( const char * ncprop , char * * * pairsp )
```

Предоставьте анализатор атрибута _NCProperties.

Создайте проанализированную информацию о происхождении. Предоставьте анализатор для атрибута _NCProperties.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`ncaux_parse_provenance`](../document.lm2#L64542):**

```lm2
document\netcdf\netcdf\ncaux_parse_provenance(input_ncprop input_pairsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1307) · [netcdf_aux.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L248) · [netcdf_aux.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L253)


<a id="method-capi_201c4d43a5a744e1"></a>
## `ncaux_plugin_path_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginList, указывающий количество и вектор каталогов, к которым добавляется argument 'dir'. |
| `dir` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int ncaux_plugin_path_append ( struct NCPluginList * dirs , const char * dir )
```

Измените набор путей плагина, чтобы добавить в конец новый каталог.

**Результат:** ::NC_NOERR
::NC_EINVAL  за незаконные argument

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_append`](../document.lm2#L64622):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_append(input_dirs input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L187) · [netcdf_aux.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L195)


<a id="method-capi_e515e7ece6d394b3"></a>
## `ncaux_plugin_path_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginList, указывающий количество и вектор каталогов для восстановления |

```c
EXTERNL int ncaux_plugin_path_clear ( struct NCPluginList * dirs )
```

Очистите содержимое object NCPluginList.

**Результат:** ::NC_NOERR
::NC_EINVAL  за незаконные argument

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_clear`](../document.lm2#L63597):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_clear(input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L166) · [netcdf_aux.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L174)


<a id="method-capi_beffc9ebcf54b58a"></a>
## `ncaux_plugin_path_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathlist` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | string, кодирующая список каталогов |
| `sep` | `char` | один из ';' \| ':' \| '\0' , где '\0' означает использование разделителя платформы по умолчанию. |
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginPath для возврата количества и вектора каталогов из анализа. |

```c
EXTERNL int ncaux_plugin_path_parse ( const char * pathlist , char sep , struct NCPluginList * dirs )
```

Разберите string, завершающуюся нулем, в последовательность каталогов путей.

**Результат:** ::NC_NOERR | NC_EXXX
Смотрите также комментарии к ncaux_plugin_path_parsen
Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_parse`](../document.lm2#L64070):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_parse(input_pathlist input_sep input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L129) · [netcdf_aux.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L138)


<a id="method-capi_437aad0891875a8a"></a>
## `ncaux_plugin_path_parsen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathlen` | `size_t` | длина списка путей arg |
| `pathlist` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | string, кодирующая список каталогов |
| `sep` | `char` | один из ';' \| ':' \| '\0' , где '\0' означает использование разделителя платформы по умолчанию. |
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginPath для возврата количества и вектора каталогов из анализа. |

```c
EXTERNL int ncaux_plugin_path_parsen ( size_t pathlen , const char * pathlist , char sep , struct NCPluginList * dirs )
```

Разберите посчитанную string в последовательность каталогов путей.

argument списка путей имеет следующий синтаксис:
пути := | список каталогов список каталогов := каталог | разделитель списка каталогов разделитель каталогов := ';' | ':'
dir := <OS specific directory path>

**Результат:** ::NC_NOERR | NC_EXXX

Примечание: Если dirs->dirs не NULL, то эта function выделит место для вектора пути к каталогу.
Затем пользователь несет ответственность за освобождение этого вектора (или вызовите ncaux_plugin_path_reclaim).

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_parsen`](../document.lm2#L71458):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_parsen(input_pathlen input_pathlist input_sep input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L105) · [netcdf_aux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L127)


<a id="method-capi_6f5c4a664aa2cc0b"></a>
## `ncaux_plugin_path_prepend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginList, указывающий количество и вектор каталогов, к которым добавляется argument 'dir'. |
| `dir` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int ncaux_plugin_path_prepend ( struct NCPluginList * dirs , const char * dir )
```

Измените набор путей плагина, чтобы добавить новый каталог вперед.

**Результат:** ::NC_NOERR
::NC_EINVAL за незаконные argument

Автор: Деннис Хаймбигнер

::NC_NOERR
::NC_EINVAL  за незаконные argument

предупреждение: каталоги->каталоги могут быть перераспределены.

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_prepend`](../document.lm2#L64632):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_prepend(input_dirs input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1160) · [netcdf_aux.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L197) · [netcdf_aux.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L205)


<a id="method-capi_c967ac9f980ee3d7"></a>
## `ncaux_plugin_path_reclaim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | pointer на object NCPluginList, указывающий количество и вектор каталогов для восстановления |

```c
EXTERNL int ncaux_plugin_path_reclaim ( struct NCPluginList * dirs )
```

Восстановите object NCPluginList, возможно, созданный function ncaux_plugin_parse. предупреждение: не вызывайте статический object или object, выделенный в stack.

**Результат:** ::NC_NOERR
::NC_EINVAL  за незаконные argument

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_reclaim`](../document.lm2#L63606):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_reclaim(input_dirs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L176) · [netcdf_aux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L185)


<a id="method-capi_a77d01cf8e3b8ba1"></a>
## `ncaux_plugin_path_stringget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathlen` | `int` | длина argument пути. |
| `path` | `@char` | string, в которой закодированы текущие пути плагинов. |

```c
EXTERNL int ncaux_plugin_path_stringget ( int pathlen , char * path )
```

Возвращает текущую последовательность каталогов во внутреннем глобальном списке путей плагина, закодированную как строковый путь, используя ';' в качестве разделителя путей.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`ncaux_plugin_path_stringget`](../document.lm2#L70678):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringget(input_pathlen input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L223) · [netcdf_aux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L233)


<a id="method-capi_0a93cb48c4b246cc"></a>
## `ncaux_plugin_path_stringlen`

### Аргументы

Без аргументов.

```c
EXTERNL int ncaux_plugin_path_stringlen ( void )
```

Возвращает длину (как в strlen) текущих каталогов пути плагина, закодированную в виде string.

**Результат:** длина пути к плагину в строковом кодировании.

длина пути к плагину в строковом кодировании или -1 в случае неудачи.

**Форма вызова [`ncaux_plugin_path_stringlen`](../document.lm2#L71536):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringlen()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [daux.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1196) · [netcdf_aux.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L214) · [netcdf_aux.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L221)


<a id="method-capi_4ee186aa57537b40"></a>
## `ncaux_plugin_path_stringset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathlen` | `int` | длина argument пути. |
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | string, кодирующая последовательность каталогов и использующая ';' для их разделения. |

```c
EXTERNL int ncaux_plugin_path_stringset ( int pathlen , const char * path )
```

Установите текущую последовательность каталогов во внутреннем глобальном списке путей плагина на последовательность каталогов, закодированную как строковый путь, используя ';' в качестве разделителя путей.

**Результат:** NC_NOERR | NC_EXXX

**Форма вызова [`ncaux_plugin_path_stringset`](../document.lm2#L64707):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringset(input_pathlen input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L235) · [netcdf_aux.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L246)


<a id="method-capi_f3f41bd215d6c6b1"></a>
## `ncaux_plugin_path_tostring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_readonly_struct_NCPluginList_9213f4284f` | pointer на object NCPluginList, указывающий количество и вектор каталогов для объединения. |
| `sep` | `char` | один из ';', ':',  или '\0' |
| `catp` | `@@char` | — |

```c
EXTERNL int ncaux_plugin_path_tostring ( const struct NCPluginList * dirs , char sep , char * * catp )
```

Объедините вектор каталогов с разделителем между ними. Это более или менее обратная function ncaux_plugin_path_parse.

Результирующая string имеет следующий синтаксис:
пути := | список каталогов список каталогов := каталог | разделитель списка каталогов разделитель каталогов := ';' | ':'
dir := <OS specific directory path>

**Результат:** ::NC_NOERR
::NC_EINVAL за незаконные argument

Примечание. Если dirs->dirs не NULL, эта function выделит место для вектора пути к каталогу.
Затем пользователь несет ответственность за освобождение этого вектора (или вызовите ncaux_plugin_path_reclaim).

Автор: Деннис Хаймбигнер

**Форма вызова [`ncaux_plugin_path_tostring`](../document.lm2#L64607):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_tostring(input_dirs input_sep input_catp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L140) · [netcdf_aux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L164)


<a id="method-capi_14f2615eb49721b1"></a>
## `ncaux_readfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `sizep` | `@size_t` | — |
| `content` | `@@` | — |

```c
EXTERNL int ncaux_readfile ( const char * filename , size_t * sizep , void * * content )
```

Обертки для экспорта выбранных function из libnetcdf

**Native result:** `int`.

**Форма вызова [`ncaux_readfile`](../document.lm2#L64573):**

```lm2
document\netcdf\netcdf\ncaux_readfile(input_filename input_sizep input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L863) · [netcdf_aux.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L76) · [netcdf_aux.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L78)


<a id="method-capi_a0bd1a559e17595b"></a>
## `ncaux_reclaim_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл NCID |
| `xtype` | `int` | type идентификатора |
| `memory` | `@` | вернуть себе |
| `count` | `size_t` | количество instance type в memory |

```c
EXTERNL int ncaux_reclaim_data ( int ncid , int xtype , void * memory , size_t count )
```

Восстановить вектор instance произвольного type. Предназначен для использования, напр. nc_get_vara или вход, например. nc_put_vara. Это рекурсивно обходит instance верхнего уровня, чтобы вернуть любые вложенные данные, такие как vlen, string и т. д.

Предполагается, что ему передан pointer для подсчета instance xtype.
Восстанавливает любые вложенные данные.
предупреждение: ncaux_reclaim_data не освобождает memory верхнего уровня, поскольку мы не знаем, как она была выделена.
Однако ncaux_reclaim_data_all освобождает memory верхнего уровня.

предупреждение: все блоки данных ниже верхнего уровня (например, instance string) будут восстановлены, поэтому не вызывайте, если в instance есть какие-либо статические данные.

Должно работать для любого format netcdf.

предупреждение: устарело в пользу соответствующей function в netcdf.h.
Это всего лишь оболочки для nc_reclaim_data, nc_reclaim_data_all, nc_copy_data и nc_copy_data_all и они здесь для обратной совместимости.

Восстановите выходное дерево данных из вызова, например. nc_get_vara или вход, например. nc_put_vara.
Это рекурсивно обходит instance верхнего уровня, чтобы вернуть любые вложенные данные, такие как vlen, string и т. д.

Эта function является просто оберткой nc_reclaim_data.

**Результат:** error code

**Форма вызова [`ncaux_reclaim_data`](../document.lm2#L69763):**

```lm2
document\netcdf\netcdf\ncaux_reclaim_data(input_ncid input_xtype input_memory input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L886) · [netcdf_aux.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L26) · [netcdf_aux.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L49)


<a id="method-capi_124bb3b7c0b7ec98"></a>
## `ncaux_reclaim_data_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл NCID |
| `xtype` | `int` | type идентификатора |
| `memory` | `@` | вернуть себе |
| `count` | `size_t` | количество instance type в memory |

```c
EXTERNL int ncaux_reclaim_data_all ( int ncid , int xtype , void * memory , size_t count )
```

Эта function является просто оберткой nc_reclaim_data_all.

**Результат:** error code

**Форма вызова [`ncaux_reclaim_data_all`](../document.lm2#L69773):**

```lm2
document\netcdf\netcdf\ncaux_reclaim_data_all(input_ncid input_xtype input_memory input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L908) · [netcdf_aux.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L50)


<a id="method-capi_fc506059e074e545"></a>
## `ncaux_type_alignment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xtype` | `int` | - type, для которого запрашивается alignment |
| `ncid` | `int` | - нужен только для составного type |
| `alignp` | `@size_t` | — |

```c
EXTERNL int ncaux_type_alignment ( int xtype , int ncid , size_t * alignp )
```

Берет любой type

**Native result:** `int`.

**Форма вызова [`ncaux_type_alignment`](../document.lm2#L70367):**

```lm2
document\netcdf\netcdf\ncaux_type_alignment(input_xtype input_ncid input_alignp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [daux.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L933) · [netcdf_aux.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L83) · [netcdf_aux.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L84)


<a id="method-capi_c76db778a1f93c33"></a>
## `ncaux_writefile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `size` | `size_t` | — |
| `content` | `@` | — |

```c
EXTERNL int ncaux_writefile ( const char * filename , size_t size , void * content )
```

**Native result:** `int`.

**Форма вызова [`ncaux_writefile`](../document.lm2#L64587):**

```lm2
document\netcdf\netcdf\ncaux_writefile(input_filename input_size input_content)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_aux.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8ca283c58604453"></a>
## `ncclose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |

```c
EXTERNL int ncclose ( int ncid )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncclose`](../document.lm2#L63786):**

```lm2
document\netcdf\netcdf\ncclose(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L594) · [netcdf.h:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2063)


<a id="method-capi_ab9dd7cc6b30b010"></a>
## `nccreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | путь и имя создаваемого файла. |
| `cmode` | `int` | см. nc_create() для полного обсуждения режима создания. |

```c
EXTERNL int nccreate ( const char * path , int cmode )
```

**Результат:** ncid созданного файла.

**Форма вызова [`nccreate`](../document.lm2#L64096):**

```lm2
document\netcdf\netcdf\nccreate(input_path input_cmode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L498) · [netcdf.h:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2042)


<a id="method-capi_76001eb823c0d983"></a>
## `ncdimdef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | название измерения. |
| `len` | `c.long` | длина измерения, NC_UNLIMITED для рекордного измерения. |

```c
EXTERNL int ncdimdef ( int ncid , const char * name , long len )
```

**Результат:** dimid или -1 в случае сбоя.

**Форма вызова [`ncdimdef`](../document.lm2#L64824):**

```lm2
document\netcdf\netcdf\ncdimdef(input_ncid input_name input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L711) · [netcdf.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2069)


<a id="method-capi_da7b0194b430fe69"></a>
## `ncdimid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | название измерения. |

```c
EXTERNL int ncdimid ( int ncid , const char * name )
```

**Результат:** dimid или -1 в случае сбоя.

**Форма вызова [`ncdimid`](../document.lm2#L64686):**

```lm2
document\netcdf\netcdf\ncdimid(input_ncid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L748) · [netcdf.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2072)


<a id="method-capi_db0ec307a8912372"></a>
## `ncdiminq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `dimid` | `int` | размер ID, чтобы узнать о нем |
| `name` | `@char` | pointer, который получит имя измерения. |
| `lenp` | `@c.long` | pointer, который получит длину измерения. |

```c
EXTERNL int ncdiminq ( int ncid , int dimid , char * name , long * lenp )
```

**Результат:** dimid или -1 в случае сбоя.

**Форма вызова [`ncdiminq`](../document.lm2#L69925):**

```lm2
document\netcdf\netcdf\ncdiminq(input_ncid input_dimid input_name input_lenp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L773) · [netcdf.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2075)


<a id="method-capi_f899902f4a83870e"></a>
## `ncdimrename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `dimid` | `int` | размер ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | новое имя. |

```c
EXTERNL int ncdimrename ( int ncid , int dimid , const char * name )
```

**Результат:** dimid или -1 в случае сбоя.

**Форма вызова [`ncdimrename`](../document.lm2#L66484):**

```lm2
document\netcdf\netcdf\ncdimrename(input_ncid input_dimid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L811) · [netcdf.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2078)


<a id="method-capi_6b48f5eeb584e14c"></a>
## `ncendef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |

```c
EXTERNL int ncendef ( int ncid )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncendef`](../document.lm2#L63792):**

```lm2
document\netcdf\netcdf\ncendef(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L571) · [netcdf.h:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2054)


<a id="method-capi_02c910be073afcca"></a>
## `ncinquire`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `ndimsp` | `@int` | pointer, который получит количество измерений. |
| `nvarsp` | `@int` | pointer, который получит количество переменных. |
| `nattsp` | `@int` | pointer, который получит количество глобальных атрибутов. |
| `unlimdimp` | `@int` | pointer, который получит измерение ID измерения record или -1, если измерения record нет. |

```c
EXTERNL int ncinquire ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimp )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncinquire`](../document.lm2#L71016):**

```lm2
document\netcdf\netcdf\ncinquire(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L618) · [netcdf.h:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2066)


<a id="method-capi_20b4cd0583b3b357"></a>
## `ncopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | путь и имя создаваемого файла. |
| `mode` | `int` | см. nc_open() для полного обсуждения открытого режима. |

```c
EXTERNL int ncopen ( const char * path , int mode )
```

**Результат:** ncid созданного файла.

**Форма вызова [`ncopen`](../document.lm2#L64108):**

```lm2
document\netcdf\netcdf\ncopen(input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L523) · [netcdf.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2045)


<a id="method-capi_131c08cf61302f81"></a>
## `ncproplistadd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plist` | `@c.NCproplist` | в который будет вставлено значение. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.uintptr_t` | — |

```c
OPTEXPORT int ncproplistadd ( NCproplist * plist , const char * key , uintptr_t value )
```

Вставить свойства

Добавьте запись NCP_CONST в список свойств.

**Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`ncproplistadd`](../seq.lm2#L4225):**

```lm2
seq\netcdf\ncproplistadd(input_plist input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L134) · [ncproplist.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L103) · [ncproplist.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L104)


<a id="method-capi_e69dc69d7ab0bd27"></a>
## `ncproplistaddbytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plist` | `@c.NCproplist` | в который будет вставлено значение. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@` | PTR в фрагмент memory |
| `size` | `c.uintptr_t` | \|значение\| |

```c
OPTEXPORT int ncproplistaddbytes ( NCproplist * plist , const char * key , void * value , uintptr_t size )
```

Вставьте instance type NCP_BYTES.

Добавьте байтовую string в список свойств.
Проплист берет на себя управление значением => не освобождать.

**Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`ncproplistaddbytes`](../seq.lm2#L4171):**

```lm2
seq\netcdf\ncproplistaddbytes(input_plist input_key input_value input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L161) · [ncproplist.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L107) · [ncproplist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L108)


<a id="method-capi_efb2ed75be6c2790"></a>
## `ncproplistaddstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plist` | `@c.NCproplist` | в который будет вставлено значение. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `str` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int ncproplistaddstring ( NCproplist * plist , const char * key , const char * str )
```

использовать, когда значение представляет собой простую string (char*)

Добавьте string, завершающуюся нулем, в список свойств.
Обертывает ncproplistaddbytes.
Проплист берет на себя управление значением => не освобождать.

**Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`ncproplistaddstring`](../seq.lm2#L4209):**

```lm2
seq\netcdf\ncproplistaddstring(input_plist input_key input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L192) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105)


<a id="method-capi_4479b77529462f0c"></a>
## `ncproplistaddx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plist` | `@c.NCproplist` | в который будет вставлено значение. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@` | — |
| `size` | `c.uintptr_t` | — |
| `userdata` | `c.uintptr_t` | дополнительные данные среды для function восстановления. |
| `typefcn` | `c.NCPtypefcn` | function операций с type |

```c
OPTEXPORT int ncproplistaddx ( NCproplist * plist , const char * key , void * value , uintptr_t size , uintptr_t userdata , NCPtypefcn typefcn )
```

Добавить instance сложного type

Самый общий случай добавления свойства.
Значение всегда является указателем некоторой произвольной сложной structure.
Проплист берет на себя управление значением => не освобождать.

**Результат:** >= 0 в случае успеха, < 0 в противном случае.

**Форма вызова [`ncproplistaddx`](../seq.lm2#L4193):**

```lm2
seq\netcdf\ncproplistaddx(input_plist input_key input_value input_size input_userdata input_typefcn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L210) · [ncproplist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L110) · [ncproplist.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L111)


<a id="method-capi_d95d211b6bf80eba"></a>
## `ncproplistclone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | — |
| `clone` | `@c.NCproplist` | — |

```c
OPTEXPORT int ncproplistclone ( const NCproplist * src , NCproplist * clone )
```

клон; ключи являются копиями, а значения копируются с использованием NCPtypefcn.

Клонирование с использованием NCtypefcn для копирования значений

**Native result:** `int`.

**Форма вызова [`ncproplistclone`](../seq.lm2#L4153):**

```lm2
seq\netcdf\ncproplistclone(input_src input_clone)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L245) · [ncproplist.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L113) · [ncproplist.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L114)


<a id="method-capi_2cbf45b1a479efe5"></a>
## `ncproplistfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@c.NCproplist` | вернуть себе |

```c
OPTEXPORT int ncproplistfree ( NCproplist * )
```

Освободить memory, используемую списком свойств

**Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`ncproplistfree`](../seq.lm2#L4248):**

```lm2
seq\netcdf\ncproplistfree(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L117) · [ncproplist.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L101)


<a id="method-capi_ee0fd6dc1ce5c0a1"></a>
## `ncproplistget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | искать |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | для чего искать |
| `datap` | `@c.uintptr_t` | возвращаемое значение |
| `sizep` | `@c.uintptr_t` | возвращаемый размер |

```c
OPTEXPORT int ncproplistget ( const NCproplist * , const char * key , uintptr_t * datap , uintptr_t * sizep )
```

Ключ поиска и return value.

Ключ поиска и return value и размер

**Результат:** ::NC_NOERR, если найден ::NC_EINVAL в противном случае; возвращает данные в datap, если !null

NC_NOERR, если ключ найден, NC_ENOOBJECT, если ключ не найден; NC_EXXX иначе

**Форма вызова [`ncproplistget`](../seq.lm2#L4120):**

```lm2
seq\netcdf\ncproplistget(input_arg1 input_key input_datap input_sizep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L300) · [ncproplist.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L116) · [ncproplist.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L120)


<a id="method-capi_20e5392d6fbe37a6"></a>
## `ncproplistith`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | искать |
| `i` | `size_t` | какое имущество получить. |
| `keyp` | `c.lmx_scientific_formats_netcdf_char_const_7780f7913f` | верните ключ |
| `valuep` | `c.lmx_scientific_formats_netcdf_uintptr_t_const_b8bdc65d8f` | вернуть i-е значение вернуть i-й размер |
| `sizep` | `@c.uintptr_t` | — |

```c
OPTEXPORT int ncproplistith ( const NCproplist * , size_t i , char * const * keyp , uintptr_t const * valuep , uintptr_t * sizep )
```

получить i-й ключ+значение

Получить i-й ключ+значение.a

**Результат:** NC_NOERR в случае успеха, NC_EINVAL в противном случае.

**Форма вызова [`ncproplistith`](../seq.lm2#L4140):**

```lm2
seq\netcdf\ncproplistith(input_arg1 input_i input_keyp input_valuep input_sizep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ncproplist.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L333) · [ncproplist.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L127) · [ncproplist.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L128)


<a id="method-capi_f41262d052a68150"></a>
## `ncproplistnew`

### Аргументы

Без аргументов.

```c
OPTEXPORT NCproplist * ncproplistnew ( void )
```

Создать, бесплатно и т. д.

Создать новый пустой список свойств

**Результат:** pointer на созданный список свойств.

**Форма вызова [`ncproplistnew`](../seq.lm2#L4236):**

```lm2
seq\netcdf\ncproplistnew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ncproplist.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L69) · [ncproplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L99) · [ncproplist.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L100)


<a id="method-capi_8c40be87d49f1d65"></a>
## `ncrecget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `recnum` | `c.long` | номер record для чтения. |
| `datap` | `@@` | memory pointer для хранения одной record данных для всех переменных. |

```c
EXTERNL int ncrecget ( int ncid , long recnum , void * * datap )
```

**Результат:** 0 — успех, -1 — ошибка.

**Форма вызова [`ncrecget`](../document.lm2#L65067):**

```lm2
document\netcdf\netcdf\ncrecget(input_ncid input_recnum input_datap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1706) · [netcdf.h:2151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2151)


<a id="method-capi_8d3813c95704c0f5"></a>
## `ncrecinq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `nrecvarsp` | `@int` | pointer, который получит количество переменных record. |
| `recvaridsp` | `@int` | pointer, который получит array идентификаторов переменных record. |
| `recsizesp` | `@c.long` | pointer, который получит array длины измерения record. |

```c
EXTERNL int ncrecinq ( int ncid , int * nrecvarsp , int * recvaridsp , long * recsizesp )
```

**Результат:** oldmode для успеха или -1 для неудачи.

**Форма вызова [`ncrecinq`](../document.lm2#L70970):**

```lm2
document\netcdf\netcdf\ncrecinq(input_ncid input_nrecvarsp input_recvaridsp input_recsizesp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1651) · [netcdf.h:2148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2148)


<a id="method-capi_ff7c2f6b919d93f9"></a>
## `ncrecput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `recnum` | `c.long` | номер записи для записи. |
| `datap` | `c.lmx_scientific_formats_netcdf_void_const_0fcde481e9` | pointer на данные одной record для всех переменных. |

```c
EXTERNL int ncrecput ( int ncid , long recnum , void * const * datap )
```

**Результат:** 0 — успех, -1 — ошибка.

**Форма вызова [`ncrecput`](../document.lm2#L65052):**

```lm2
document\netcdf\netcdf\ncrecput(input_ncid input_recnum input_datap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1738) · [netcdf.h:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2154)


<a id="method-capi_118e895dd40cf210"></a>
## `ncredef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |

```c
EXTERNL int ncredef ( int ncid )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncredef`](../document.lm2#L63798):**

```lm2
document\netcdf\netcdf\ncredef(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L548) · [netcdf.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2051)


<a id="method-capi_b1bc7d42896f665e"></a>
## `ncsetfill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `fillmode` | `int` | NC_FILL или NC_NOFILL. |

```c
EXTERNL int ncsetfill ( int ncid , int fillmode )
```

**Результат:** oldmode для успеха или -1 для неудачи.

**Форма вызова [`ncsetfill`](../document.lm2#L63816):**

```lm2
document\netcdf\netcdf\ncsetfill(input_ncid input_fillmode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1623) · [netcdf.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2048)


<a id="method-capi_c0e9b3ce4e55df32"></a>
## `ncsync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |

```c
EXTERNL int ncsync ( int ncid )
```

**Результат:** 0 для успеха, -1 для неудачи.

**Форма вызова [`ncsync`](../document.lm2#L63804):**

```lm2
document\netcdf\netcdf\ncsync(input_ncid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L665) · [netcdf.h:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2057)


<a id="method-capi_4df8717902fc9622"></a>
## `nctypelen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `datatype` | `c.nc_type` | Атомный type netCDF. |

```c
EXTERNL int nctypelen ( nc_type datatype )
```

Эта function v2 используется в программе nc_test.

Найдите длину type. Это то, сколько места требуется в memory для хранения одного элемента этого type.

**Результат:** Длина type в byte или -1, если type не найден.

**Форма вызова [`nctypelen`](../document.lm2#L63627):**

```lm2
document\netcdf\netcdf\nctypelen(input_datatype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dvar.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1080) · [netcdf.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1989) · [netcdf.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1991)


<a id="method-capi_ecce0d206bc512e6"></a>
## `ncvardef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя переменной. |
| `xtype` | `c.nc_type` | datatype переменной. |
| `ndims` | `int` | количество измерений. |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | array ID измерений. |

```c
EXTERNL int ncvardef ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp )
```

**Результат:** varid или -1 в случае сбоя.

**Форма вызова [`ncvardef`](../document.lm2#L64726):**

```lm2
document\netcdf\netcdf\ncvardef(input_ncid input_name input_xtype input_ndims input_dimidsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L840) · [netcdf.h:2104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2104)


<a id="method-capi_105cb237ef9768d9"></a>
## `ncvarget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `ip` | `@` | pointer на данные. |

```c
EXTERNL int ncvarget ( int ncid , int varid , const long * startp , const long * countp , void * ip )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarget`](../document.lm2#L67004):**

```lm2
document\netcdf\netcdf\ncvarget(input_ncid input_varid input_startp input_countp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1066) · [netcdf.h:2125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2125)


<a id="method-capi_0c865f69cbc75cca"></a>
## `ncvarget1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений index. |
| `ip` | `@` | pointer, который будет получать данные. |

```c
EXTERNL int ncvarget1 ( int ncid , int varid , const long * indexp , void * ip )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarget1`](../document.lm2#L67056):**

```lm2
document\netcdf\netcdf\ncvarget1(input_ncid input_varid input_indexp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L987) · [netcdf.h:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2118)


<a id="method-capi_42ecfed0dd66b69f"></a>
## `ncvargetg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений stride. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений карты. |
| `ip` | `@` | pointer на данные. |

```c
EXTERNL int ncvargetg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , void * ip )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvargetg`](../document.lm2#L66985):**

```lm2
document\netcdf\netcdf\ncvargetg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1286) · [netcdf.h:2141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2141)


<a id="method-capi_8a87ec1117a76e56"></a>
## `ncvargets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений stride. |
| `ip` | `@` | pointer на данные. |

```c
EXTERNL int ncvargets ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , void * ip )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvargets`](../document.lm2#L67025):**

```lm2
document\netcdf\netcdf\ncvargets(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1161) · [netcdf.h:2133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2133)


<a id="method-capi_a2be2aa83bb08293"></a>
## `ncvarid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | имя переменной. |

```c
EXTERNL int ncvarid ( int ncid , const char * name )
```

**Результат:** varid или -1 в случае сбоя.

**Форма вызова [`ncvarid`](../document.lm2#L64693):**

```lm2
document\netcdf\netcdf\ncvarid(input_ncid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L874) · [netcdf.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2108)


<a id="method-capi_bd9405dc21467ce6"></a>
## `ncvarinq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `name` | `@char` | pointer на array char, который получит имя переменной. |
| `xtypep` | `@c.nc_type` | pointer, который получит переменный datatype. |
| `ndimsp` | `@int` | pointer, который получит количество измерений. |
| `dimidsp` | `@int` | pointer на array, в который будут записаны ID измерений. |
| `nattsp` | `@int` | pointer, который получит количество атрибутов переменных. |

```c
EXTERNL int ncvarinq ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )
```

**Результат:** varid или -1 в случае сбоя.

**Форма вызова [`ncvarinq`](../document.lm2#L69962):**

```lm2
document\netcdf\netcdf\ncvarinq(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L902) · [netcdf.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2111)


<a id="method-capi_94d1e29f5b1d09b7"></a>
## `ncvarput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на данные. |

```c
EXTERNL int ncvarput ( int ncid , int varid , const long * startp , const long * countp , const void * op )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarput`](../document.lm2#L66962):**

```lm2
document\netcdf\netcdf\ncvarput(input_ncid input_varid input_startp input_countp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1024) · [netcdf.h:2121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2121)


<a id="method-capi_39b1f2ce5d6fc5f9"></a>
## `ncvarput1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений index. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на данные. |

```c
EXTERNL int ncvarput1 ( int ncid , int varid , const long * indexp , const void * op )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarput1`](../document.lm2#L66899):**

```lm2
document\netcdf\netcdf\ncvarput1(input_ncid input_varid input_indexp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L950) · [netcdf.h:2115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2115)


<a id="method-capi_5eb529f3dbea9c4e"></a>
## `ncvarputg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений stride. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений карты. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на данные. |

```c
EXTERNL int ncvarputg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , const void * op )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarputg`](../document.lm2#L66922):**

```lm2
document\netcdf\netcdf\ncvarputg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1213) · [netcdf.h:2137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2137)


<a id="method-capi_7dee1f9aa8798747"></a>
## `ncvarputs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array начальных значений. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений счетчика. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer на array значений stride. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer на данные. |

```c
EXTERNL int ncvarputs ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const void * op )
```

**Результат:** 0 для успеха или -1 для неудачи.

**Форма вызова [`ncvarputs`](../document.lm2#L66943):**

```lm2
document\netcdf\netcdf\ncvarputs(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1108) · [netcdf.h:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2129)


<a id="method-capi_7bcfe96656534401"></a>
## `ncvarrename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ncid` | `int` | файл ID |
| `varid` | `int` | переменная ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | новое имя. |

```c
EXTERNL int ncvarrename ( int ncid , int varid , const char * name )
```

**Результат:** varid или -1 в случае сбоя.

**Форма вызова [`ncvarrename`](../document.lm2#L66554):**

```lm2
document\netcdf\netcdf\ncvarrename(input_ncid input_varid input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dv2i.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1359) · [netcdf.h:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2145)


<a id="method-capi_ff5310808baab0d2"></a>
## `util_initialize`

### Аргументы

Без аргументов.

```c
static void util_initialize ( void )
```

**Native result:** `void`.

**Форма вызова [`util_initialize`](../document.lm2#L71560):**

```lm2
document\netcdf\netcdf\util_initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netcdf_vutils.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5719671dd8dbbeed"></a>
## `vlistexpand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistexpand ( VList * l )
```

**Native result:** `void`.

**Форма вызова [`vlistexpand`](../document.lm2#L71608):**

```lm2
document\netcdf\netcdf\vlistexpand(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6c2856cbdb1fcd5"></a>
## `vlistfirst`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void * vlistfirst ( VList * l )
```

**Native result:** `void *`.

**Форма вызова [`vlistfirst`](../document.lm2#L71600):**

```lm2
document\netcdf\netcdf\vlistfirst(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b8583f265ae9656"></a>
## `vlistfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistfree ( VList * l )
```

**Native result:** `void`.

**Форма вызова [`vlistfree`](../document.lm2#L71613):**

```lm2
document\netcdf\netcdf\vlistfree(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9a04dabbb2dc566"></a>
## `vlistfreeall`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistfreeall ( VList * l )
```

**Native result:** `void`.

**Форма вызова [`vlistfreeall`](../document.lm2#L71618):**

```lm2
document\netcdf\netcdf\vlistfreeall(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3dc5c0526ad8445"></a>
## `vlistget`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |
| `index` | `size_t` | — |

```c
static void * vlistget ( VList * l , size_t index )
```

**Native result:** `void *`.

**Форма вызова [`vlistget`](../document.lm2#L71283):**

```lm2
document\netcdf\netcdf\vlistget(input_l input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea16cc0be2a84f21"></a>
## `vlistinsert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |
| `pos` | `size_t` | — |
| `elem` | `@` | — |

```c
static void vlistinsert ( VList * l , size_t pos , void * elem )
```

**Native result:** `void`.

**Форма вызова [`vlistinsert`](../document.lm2#L71307):**

```lm2
document\netcdf\netcdf\vlistinsert(input_l input_pos input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24dd40c8bff6cc62"></a>
## `vlistnew`

### Аргументы

Без аргументов.

```c
static VList * vlistnew ( void )
```

Вперед

**Native result:** `VList *`.

**Форма вызова [`vlistnew`](../document.lm2#L71545):**

```lm2
document\netcdf\netcdf\vlistnew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netcdf_vutils.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L37) · [netcdf_vutils.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L38)


<a id="method-capi_926620eb57bfc2e1"></a>
## `vlistpush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |
| `elem` | `@` | — |

```c
static void vlistpush ( VList * l , void * elem )
```

**Native result:** `void`.

**Форма вызова [`vlistpush`](../document.lm2#L71271):**

```lm2
document\netcdf\netcdf\vlistpush(input_l input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13977f82cee124a3"></a>
## `vlistremove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@c.VList` | — |
| `pos` | `size_t` | — |

```c
static void * vlistremove ( VList * l , size_t pos )
```

**Native result:** `void *`.

**Форма вызова [`vlistremove`](../document.lm2#L71294):**

```lm2
document\netcdf\netcdf\vlistremove(input_l input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd9e4e78ff86de1e"></a>
## `vsappend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `elem` | `c.lmx_scientific_formats_netcdf_readonly_char_939cac4f77` | — |

```c
static void vsappend ( VString * vs , const char elem )
```

**Native result:** `void`.

**Форма вызова [`vsappend`](../document.lm2#L71331):**

```lm2
document\netcdf\netcdf\vsappend(input_vs input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87ea651f35fc039f"></a>
## `vsappendn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `elem` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `n` | `size_t` | — |

```c
static void vsappendn ( VString * vs , const char * elem , size_t n )
```

**Native result:** `void`.

**Форма вызова [`vsappendn`](../document.lm2#L71320):**

```lm2
document\netcdf\netcdf\vsappendn(input_vs input_elem input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6270f0a19da664c1"></a>
## `vsclone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static VString * vsclone ( VString * vs )
```

**Native result:** `VString *`.

**Форма вызова [`vsclone`](../document.lm2#L71628):**

```lm2
document\netcdf\netcdf\vsclone(input_vs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_882244810747fdac"></a>
## `vsexpand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static void vsexpand ( VString * vs )
```

**Native result:** `void`.

**Форма вызова [`vsexpand`](../document.lm2#L71645):**

```lm2
document\netcdf\netcdf\vsexpand(input_vs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d8a083a160de61b"></a>
## `vsextract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static char * vsextract ( VString * vs )
```

**Native result:** `char *`.

**Форма вызова [`vsextract`](../document.lm2#L71637):**

```lm2
document\netcdf\netcdf\vsextract(input_vs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180b42b8c2548ae1"></a>
## `vsfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static void vsfree ( VString * vs )
```

**Native result:** `void`.

**Форма вызова [`vsfree`](../document.lm2#L71650):**

```lm2
document\netcdf\netcdf\vsfree(input_vs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db764dd8d4e55a47"></a>
## `vsgetp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `index` | `size_t` | — |

```c
static char * vsgetp ( VString * vs , size_t index )
```

**Native result:** `char *`.

**Форма вызова [`vsgetp`](../document.lm2#L71356):**

```lm2
document\netcdf\netcdf\vsgetp(input_vs input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ac1f4db248178f0"></a>
## `vsinsertn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `pos` | `size_t` | Позиция вставки; если pos > \|vs->content\|, расширяет vs. |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | — |
| `slen` | `size_t` | — |

```c
static void vsinsertn ( VString * vs , size_t pos , const void * s , size_t slen )
```

**Native result:** `void`.

**Форма вызова [`vsinsertn`](../document.lm2#L71391):**

```lm2
document\netcdf\netcdf\vsinsertn(input_vs input_pos input_s input_slen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L52) · [netcdf_vutils.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L253)


<a id="method-capi_373ec333ed3118bf"></a>
## `vsnew`

### Аргументы

Без аргументов.

```c
static VString * vsnew ( void )
```

**Native result:** `VString *`.

**Форма вызова [`vsnew`](../document.lm2#L71553):**

```lm2
document\netcdf\netcdf\vsnew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netcdf_vutils.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc7e778c59af9dc7"></a>
## `vsremoven`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `pos` | `size_t` | Позиция удаления; если pos > \|vs->content\|, ничего не делает. |
| `elide` | `size_t` | Число удаляемых элементов. |

```c
static void vsremoven ( VString * vs , size_t pos , size_t elide )
```

**Native result:** `void`.

**Форма вызова [`vsremoven`](../document.lm2#L71404):**

```lm2
document\netcdf\netcdf\vsremoven(input_vs input_pos input_elide)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L53) · [netcdf_vutils.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L305) · [netcdf_vutils.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L304)


<a id="method-capi_8f4e0e45c56aebfe"></a>
## `vssetalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | Расширяемый array. |
| `newalloc` | `size_t` | Минимальный требуемый размер alloc. |

```c
static void vssetalloc ( VString * vs , size_t newalloc )
```

**Native result:** `void`.

**Форма вызова [`vssetalloc`](../document.lm2#L71366):**

```lm2
document\netcdf\netcdf\vssetalloc(input_vs input_newalloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L54) · [netcdf_vutils.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L335) · [netcdf_vutils.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L334)


<a id="method-capi_fb4d22ed06793bf1"></a>
## `vssetcontents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `contents` | `@char` | — |
| `length` | `size_t` | — |

```c
static void vssetcontents ( VString * vs , char * contents , size_t length )
```

**Native result:** `void`.

**Форма вызова [`vssetcontents`](../document.lm2#L71344):**

```lm2
document\netcdf\netcdf\vssetcontents(input_vs input_contents input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8767810bf7c623a"></a>
## `vssetlength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vs` | `@c.VString` | — |
| `newlen` | `size_t` | — |

```c
static void vssetlength ( VString * vs , size_t newlen )
```

**Native result:** `void`.

**Форма вызова [`vssetlength`](../document.lm2#L71376):**

```lm2
document\netcdf\netcdf\vssetlength(input_vs input_newlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netcdf_vutils.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
