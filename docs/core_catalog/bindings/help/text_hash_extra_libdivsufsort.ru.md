# text_hash_extra:libdivsufsort — справка по методам

Закреплённая версия исходников: `2.0.2-1; pinned upstream commit`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_af48fd6d7626511a"></a>
## `bw_transform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `saidx_t *` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |
| `idx` | `saidx_t *` | Выходной первичный index. |

```c
DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )
```

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

Преобразование Берроуза-Уиллера.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\bw_transform(T := input_T; U := input_U; SA := input_SA; n := input_n; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:51](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L51) · [divsufsort.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L101) · [divsufsort.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L112)


<a id="method-capi_2957d5a498a53626"></a>
## `bw_transform64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `saidx64_t *` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |
| `idx` | `saidx64_t *` | Выходной первичный index. |

```c
DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )
```

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\bw_transform64(T := input_T; U := input_U; SA := input_SA; n := input_n; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L101) · [divsufsort64.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L112)


<a id="method-capi_1a7b6b762be13f3c"></a>
## `divbwt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `saidx_t *` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |

```c
DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )
```

Создает преобразованную string Берроуза-Уиллера для заданной string.

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\divbwt(T := input_T; U := input_U; A := input_A; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L80) · [divsufsort.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L90)


<a id="method-capi_9648ae06163225a7"></a>
## `divbwt64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `saidx64_t *` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |

```c
DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )
```

Создает преобразованную string Берроуза-Уиллера для заданной string.

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\divbwt64(T := input_T; U := input_U; A := input_A; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L80) · [divsufsort64.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L90)


<a id="method-capi_f6d85bd795f8a2c5"></a>
## `divsufsort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `SA` | `saidx_t *` | [0..n-1] Выходной array суффиксов. |
| `n` | `saidx_t` | Длина заданной string. |

```c
DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )
```

Создает array суффиксов заданной string.

- function -

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\divsufsort(T := input_T; SA := input_SA; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort.c:329](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/divsufsort.c#L329) · [divsufsort.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L69) · [divsufsort.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L78)


<a id="method-capi_f5d2f2b48925b702"></a>
## `divsufsort64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `SA` | `saidx64_t *` | [0..n-1] Выходной array суффиксов. |
| `n` | `saidx64_t` | Длина заданной string. |

```c
DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )
```

Создает array суффиксов заданной string.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\divsufsort64(T := input_T; SA := input_SA; n := input_n)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
text\search\libdivsufsort\divsufsort_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [divsufsort.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L92) · [divsufsort.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L98)


<a id="method-capi_4738d10ac93df67e"></a>
## `inverse_bw_transform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `saidx_t *` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |
| `idx` | `saidx_t` | Первичный index. |

```c
DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )
```

Inverse BW — преобразует заданную string BWTed.

Обратное преобразование Берроуза-Уиллера.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\inverse_bw_transform(T := input_T; U := input_U; A := input_A; n := input_n; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:110](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L110) · [divsufsort.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L116) · [divsufsort.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L127)


<a id="method-capi_4f695560a8afe151"></a>
## `inverse_bw_transform64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `U` | `sauchar_t *` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `saidx64_t *` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |
| `idx` | `saidx64_t` | Первичный index. |

```c
DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )
```

Inverse BW — преобразует заданную string BWTed.

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова:**

```lm2
text\search\libdivsufsort\inverse_bw_transform64(T := input_T; U := input_U; A := input_A; n := input_n; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L116) · [divsufsort64.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L127)


<a id="method-capi_c8c7c525f1a33517"></a>
## `sa_search`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx_t` | Длина заданной string. |
| `P` | `const sauchar_t *` | [0..Psize-1] string входного шаблона. |
| `Psize` | `saidx_t` | Длина данной string шаблона. |
| `SA` | `const saidx_t *` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx_t` | Длина данного array суффиксов. |
| `left` | `saidx_t *` | Параметр исходного C-объявления. |

```c
DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )
```

Найдите шаблон P в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sa_search(T := input_T; Tsize := input_Tsize; P := input_P; Psize := input_Psize; SA := input_SA; SAsize := input_SAsize; left := input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:257](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L257) · [divsufsort.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L143) · [divsufsort.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L156)


<a id="method-capi_83779f30125c1d5e"></a>
## `sa_search64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx64_t` | Длина заданной string. |
| `P` | `const sauchar_t *` | [0..Psize-1] string входного шаблона. |
| `Psize` | `saidx64_t` | Длина данной string шаблона. |
| `SA` | `const saidx64_t *` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx64_t` | Длина данного array суффиксов. |
| `left` | `saidx64_t *` | Параметр исходного C-объявления. |

```c
DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )
```

Найдите шаблон P в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sa_search64(T := input_T; Tsize := input_Tsize; P := input_P; Psize := input_Psize; SA := input_SA; SAsize := input_SAsize; left := input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L143) · [divsufsort64.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L156)


<a id="method-capi_c2391992e9bd7f39"></a>
## `sa_simplesearch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx_t` | Длина заданной string. |
| `SA` | `const saidx_t *` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx_t` | Длина данного array суффиксов. |
| `c` | `saint_t` | Входной символ. |
| `left` | `saidx_t *` | Параметр исходного C-объявления. |

```c
DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )
```

Найдите символ c в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sa_simplesearch(T := input_T; Tsize := input_Tsize; SA := input_SA; SAsize := input_SAsize; c := input_c; left := input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:327](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L327) · [divsufsort.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L161) · [divsufsort.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L173)


<a id="method-capi_f6362690546d82d9"></a>
## `sa_simplesearch64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx64_t` | Длина заданной string. |
| `SA` | `const saidx64_t *` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx64_t` | Длина данного array суффиксов. |
| `c` | `saint_t` | Входной символ. |
| `left` | `saidx64_t *` | Параметр исходного C-объявления. |

```c
DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )
```

Найдите символ c в string T.

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sa_simplesearch64(T := input_T; Tsize := input_Tsize; SA := input_SA; SAsize := input_SAsize; c := input_c; left := input_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L161) · [divsufsort64.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L173)


<a id="method-capi_7ac751ca212a143e"></a>
## `sufcheck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `SA` | `const saidx_t *` | [0..n-1] array входных суффиксов. |
| `n` | `saidx_t` | Длина заданной string. |
| `verbose` | `saint_t` | Подробный режим. |

```c
DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )
```

Проверяет правильность данного array суффиксов.

Проверяет array суффиксов SA string T.

**Результат:** 0, если ошибок не произошло.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sufcheck(T := input_T; SA := input_SA; n := input_n; verbose := input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:159](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L159) · [divsufsort.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L131) · [divsufsort.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L141)


<a id="method-capi_4307fdc3ed19ce63"></a>
## `sufcheck64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `const sauchar_t *` | [0..n-1] Входная string. |
| `SA` | `const saidx64_t *` | [0..n-1] array входных суффиксов. |
| `n` | `saidx64_t` | Длина заданной string. |
| `verbose` | `saint_t` | Подробный режим. |

```c
DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )
```

Проверяет правильность данного array суффиксов.

**Результат:** 0, если ошибок не произошло.

**Форма вызова:**

```lm2
text\search\libdivsufsort\sufcheck64(T := input_T; SA := input_SA; n := input_n; verbose := input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [divsufsort64.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L131) · [divsufsort64.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L141)
