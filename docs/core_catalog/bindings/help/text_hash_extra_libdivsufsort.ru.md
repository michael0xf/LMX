# text_hash_extra:libdivsufsort — справка по методам

Закреплённая версия исходников: `2.0.2-1; pinned upstream commit`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_af48fd6d7626511a"></a>
## `bw_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `@c.saidx_t` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `c.saidx_t` | Длина заданной string. |
| `idx` | `@c.saidx_t` | Выходной первичный index. |

```c
DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )
```

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

Преобразование Берроуза-Уиллера.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`bw_transform`](../text.lm2#L8146):**

```lm2
text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:51](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L51) · [divsufsort.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L101) · [divsufsort.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L112)


<a id="method-capi_2957d5a498a53626"></a>
## `bw_transform64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `@c.saidx64_t` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `c.saidx64_t` | Длина заданной string. |
| `idx` | `@c.saidx64_t` | Выходной первичный index. |

```c
DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )
```

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`bw_transform64`](../text.lm2#L8166):**

```lm2
text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L101) · [divsufsort64.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L112)


<a id="method-capi_1a7b6b762be13f3c"></a>
## `divbwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@c.saidx_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `c.saidx_t` | Длина заданной string. |

```c
DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )
```

Создает преобразованную string Берроуза-Уиллера для заданной string.

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divbwt`](../text.lm2#L8048):**

```lm2
text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L80) · [divsufsort.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L90)


<a id="method-capi_9648ae06163225a7"></a>
## `divbwt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@c.saidx64_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `c.saidx64_t` | Длина заданной string. |

```c
DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )
```

Создает преобразованную string Берроуза-Уиллера для заданной string.

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divbwt64`](../text.lm2#L7928):**

```lm2
text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L80) · [divsufsort64.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L90)


<a id="method-capi_f6d85bd795f8a2c5"></a>
## `divsufsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `SA` | `@c.saidx_t` | [0..n-1] Выходной array суффиксов. |
| `n` | `c.saidx_t` | Длина заданной string. |

```c
DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )
```

Создает array суффиксов заданной string.

- function -

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divsufsort`](../text.lm2#L8030):**

```lm2
text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort.c:329](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/divsufsort.c#L329) · [divsufsort.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L69) · [divsufsort.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L78)


<a id="method-capi_f5d2f2b48925b702"></a>
## `divsufsort64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `SA` | `@c.saidx64_t` | [0..n-1] Выходной array суффиксов. |
| `n` | `c.saidx64_t` | Длина заданной string. |

```c
DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )
```

Создает array суффиксов заданной string.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divsufsort64`](../text.lm2#L8106):**

```lm2
text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L69) · [divsufsort64.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L78)


<a id="method-capi_0866815a9cada866"></a>
## `divsufsort64_version`

### Аргументы

Без аргументов.

```c
DIVSUFSORT_API const char * divsufsort64_version ( void )
```

Возвращает версию библиотеки divsufsort.

**Результат:** string номера версии.

**Форма вызова [`divsufsort64_version`](../text.lm2#L8177):**

```lm2
text\search\libdivsufsort\divsufsort64_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [divsufsort64.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L92) · [divsufsort64.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L98)


<a id="method-capi_9125061f60b06864"></a>
## `divsufsort_version`

### Аргументы

Без аргументов.

```c
DIVSUFSORT_API const char * divsufsort_version ( void )
```

Возвращает версию библиотеки divsufsort.

**Результат:** string номера версии.

**Форма вызова [`divsufsort_version`](../text.lm2#L8184):**

```lm2
text\search\libdivsufsort\divsufsort_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [divsufsort.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L92) · [divsufsort.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L98)


<a id="method-capi_4738d10ac93df67e"></a>
## `inverse_bw_transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@c.saidx_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `c.saidx_t` | Длина заданной string. |
| `idx` | `c.saidx_t` | Первичный index. |

```c
DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )
```

Inverse BW — преобразует заданную string BWTed.

Обратное преобразование Берроуза-Уиллера.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`inverse_bw_transform`](../text.lm2#L7910):**

```lm2
text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:110](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L110) · [divsufsort.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L116) · [divsufsort.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L127)


<a id="method-capi_4f695560a8afe151"></a>
## `inverse_bw_transform64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `U` | `@c.sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@c.saidx64_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `c.saidx64_t` | Длина заданной string. |
| `idx` | `c.saidx64_t` | Первичный index. |

```c
DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )
```

Inverse BW — преобразует заданную string BWTed.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`inverse_bw_transform64`](../text.lm2#L8126):**

```lm2
text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L116) · [divsufsort64.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L127)


<a id="method-capi_c8c7c525f1a33517"></a>
## `sa_search`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Tsize-1] Входная string. |
| `Tsize` | `c.saidx_t` | Длина заданной string. |
| `P` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Psize-1] string входного шаблона. |
| `Psize` | `c.saidx_t` | Длина данной string шаблона. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx_t_c23691767d` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `c.saidx_t` | Длина данного array суффиксов. |
| `left` | `@c.saidx_t` | — |

```c
DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )
```

Найдите шаблон P в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_search`](../text.lm2#L8014):**

```lm2
text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:257](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L257) · [divsufsort.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L143) · [divsufsort.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L156)


<a id="method-capi_83779f30125c1d5e"></a>
## `sa_search64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Tsize-1] Входная string. |
| `Tsize` | `c.saidx64_t` | Длина заданной string. |
| `P` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Psize-1] string входного шаблона. |
| `Psize` | `c.saidx64_t` | Длина данной string шаблона. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx64_t_43688129e6` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `c.saidx64_t` | Длина данного array суффиксов. |
| `left` | `@c.saidx64_t` | — |

```c
DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )
```

Найдите шаблон P в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_search64`](../text.lm2#L8090):**

```lm2
text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L143) · [divsufsort64.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L156)


<a id="method-capi_c2391992e9bd7f39"></a>
## `sa_simplesearch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Tsize-1] Входная string. |
| `Tsize` | `c.saidx_t` | Длина заданной string. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx_t_c23691767d` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `c.saidx_t` | Длина данного array суффиксов. |
| `c` | `c.saint_t` | Входной символ. |
| `left` | `@c.saidx_t` | — |

```c
DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )
```

Найдите символ c в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_simplesearch`](../text.lm2#L7972):**

```lm2
text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:327](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L327) · [divsufsort.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L161) · [divsufsort.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L173)


<a id="method-capi_f6362690546d82d9"></a>
## `sa_simplesearch64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..Tsize-1] Входная string. |
| `Tsize` | `c.saidx64_t` | Длина заданной string. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx64_t_43688129e6` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `c.saidx64_t` | Длина данного array суффиксов. |
| `c` | `c.saint_t` | Входной символ. |
| `left` | `@c.saidx64_t` | — |

```c
DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )
```

Найдите символ c в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_simplesearch64`](../text.lm2#L7950):**

```lm2
text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L161) · [divsufsort64.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L173)


<a id="method-capi_7ac751ca212a143e"></a>
## `sufcheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx_t_c23691767d` | [0..n-1] array входных суффиксов. |
| `n` | `c.saidx_t` | Длина заданной string. |
| `verbose` | `c.saint_t` | Подробный режим. |

```c
DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )
```

Проверяет правильность данного array суффиксов.

Проверяет array суффиксов SA string T.

**Результат:** 0, если ошибок не произошло.

**Форма вызова [`sufcheck`](../text.lm2#L7990):**

```lm2
text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:159](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L159) · [divsufsort.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L131) · [divsufsort.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L141)


<a id="method-capi_4307fdc3ed19ce63"></a>
## `sufcheck64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `c.lmx_text_hash_extra_libdivsufsort_readonly_sauchar_t_081d36696a` | [0..n-1] Входная string. |
| `SA` | `c.lmx_text_hash_extra_libdivsufsort_readonly_saidx64_t_43688129e6` | [0..n-1] array входных суффиксов. |
| `n` | `c.saidx64_t` | Длина заданной string. |
| `verbose` | `c.saint_t` | Подробный режим. |

```c
DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )
```

Проверяет правильность данного array суффиксов.

**Результат:** 0, если ошибок не произошло.

**Форма вызова [`sufcheck64`](../text.lm2#L8066):**

```lm2
text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L131) · [divsufsort64.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L141)
