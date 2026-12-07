# text_hash_extra:xxhash_modern — справка по методам

Закреплённая версия исходников: `0.8.4`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_7da40c924800d3bd"></a>
## `XXH128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `seed` | `c.XXH64_hash_t` | Битовое начальное значение 64 для предсказуемого изменения вывода хеша. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128 ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

Вычисляет битовый хеш 128 для `data` с помощью XXH3.

**Результат:** Вычисленное значение 128-bit XXH3.

предварительно:
memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `len` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH128`](../hash.lm2#L1186):**

```lm2
hash\xxhash_modern\XXH128(input_data input_len input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1815](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1815) · [xxhash.h:1831](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)


<a id="method-capi_a977de4c77947022"></a>
## `XXH128_canonicalFromHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH128_canonical_t_1b52ffc280` | pointer `XXH128_canonical_t`, который необходимо сохранить. |
| `hash` | `c.XXH128_hash_t` | `XXH128_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )
```

Преобразует `XXH128_hash_t` в `XXH128_canonical_t` с прямым порядком байтов.

dst не должен быть `NULL`.

**Native result:** `void`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH128_canonicalFromHash`](../hash.lm2#L892):**

```lm2
hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1601](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1601) · [xxhash.h:1611](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)


<a id="method-capi_82050e4386a73973"></a>
## `XXH128_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h128_1` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Левое значение |
| `h128_2` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Значение правой стороны |

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )
```

Сравнивает два `XXH128_hash_t`

Этот компаратор совместим с `qsort()`/`bsearch()`. стандартной библиотеки stdlib.

**Результат:** >0, если `h128_1`  > `h128_2`
=0 if `h128_1` == `h128_2`
<0 if `h128_1`  < `h128_2`

**Форма вызова [`XXH128_cmp`](../hash.lm2#L683):**

```lm2
hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1582](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1582) · [xxhash.h:1594](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)


<a id="method-capi_f83924b708b24616"></a>
## `XXH128_hashFromCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH128_canonical_t_e5ecab91e8` | `XXH128_canonical_t` для конвертации. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )
```

Преобразует `XXH128_canonical_t` в собственный `XXH128_hash_t`.

src не должен быть `NULL`.

**Результат:** Преобразованный хеш.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH128_hashFromCanonical`](../hash.lm2#L622):**

```lm2
hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1613](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1613) · [xxhash.h:1624](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)


<a id="method-capi_b00a50d9054b3b6e"></a>
## `XXH128_isEqual`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h1` | `c.XXH128_hash_t` | Битовое хеш-значение 128. |
| `h2` | `c.XXH128_hash_t` | Еще одно битовое хеш-значение 128. |

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )
```

Проверьте равенство двух значений XXH128_hash_t.

**Результат:** `1`, если `h1` и `h2` равны.
`0`, если это не так.

**Форма вызова [`XXH128_isEqual`](../hash.lm2#L591):**

```lm2
hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1571](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1571) · [xxhash.h:1580](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)


<a id="method-capi_53d980204113a47b"></a>
## `XXH128_mix32B`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.XXH128_hash_t` | — |
| `input_1` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `input_2` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )
```

Немного медленнее, чем XXH3_mix16B, но лучше обрабатывает умножение на ноль.

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH128_mix32B`](../hash.lm2#L859):**

```lm2
hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7060](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7060) · [xxhash.h:7064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)


<a id="method-capi_327485432ae5d732"></a>
## `XXH32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `c.XXH32_hash_t` | Битовое начальное значение 32 для предсказуемого изменения вывода хеша. |

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32 ( const void * input , size_t length , XXH32_hash_t seed )
```

Вычисляет битовый хэш 32 для `input` с помощью xxHash32.

**Результат:** Вычисленное значение 32-bit xxHash32.

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH32`](../hash.lm2#L1563):**

```lm2
hash\xxhash_modern\XXH32(input_input input_length input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:628](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L628) · [xxhash.h:644](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)


<a id="method-capi_f930caf481ee0e13"></a>
## `XXH32_canonicalFromHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@c.XXH32_canonical_t` | pointer `XXH32_canonical_t`, который необходимо сохранить. |
| `hash` | `c.XXH32_hash_t` | `XXH32_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

Преобразует `XXH32_hash_t` в `XXH32_canonical_t` с прямым порядком байтов.

dst не должен быть `NULL`.

**Native result:** `void`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH32_canonicalFromHash`](../hash.lm2#L2140):**

```lm2
hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:759](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L759) · [xxhash.h:770](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)


<a id="method-capi_5218d1d4ff9231ce"></a>
## `XXH32_consumeLong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u32_XXH_RESTRICT_7bbe9339e4` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u8_readonly_XXH_RESTRICT_525552151e` | — |
| `len` | `size_t` | — |
| `align` | `c.XXH_alignment` | — |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Потребляет блок данных для XXH32().

**Результат:** конечный pointer ввода.

**Форма вызова [`XXH32_consumeLong`](../hash.lm2#L1970):**

```lm2
hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3030](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3030) · [xxhash.h:3037](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)


<a id="method-capi_f0ff099a1bef78b9"></a>
## `XXH32_copyState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@c.XXH32_state_t` | Состояние, в которое необходимо скопировать. |
| `src_state` | `c.lmx_text_hash_extra_xxhash_modern_readonly_XXH32_state_t_6c4eefc4cf` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

Копирует один `XXH32_state_t` в другой.

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

**Native result:** `void`.

предварительно:

**Форма вызова [`XXH32_copyState`](../hash.lm2#L2182):**

```lm2
hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:680](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L680) · [xxhash.h:688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)


<a id="method-capi_5f5baa759e6ce78c"></a>
## `XXH32_createState`

### Аргументы

Без аргументов.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )
```

Выделяет `XXH32_state_t`.

**Результат:** Выделенный pointer `XXH32_state_t` в случае успеха.
`NULL` при сбое.

примечание: необходимо освободить с помощью XXH32_freeState().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH32_createState`](../hash.lm2#L2240):**

```lm2
hash\xxhash_modern\XXH32_createState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [xxhash.h:656](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L656) · [xxhash.h:666](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)


<a id="method-capi_b75898e006e14d91"></a>
## `XXH32_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_XXH32_state_t_6c4eefc4cf` | Структура состояния, на основе которой вычисляется хэш. |

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

Возвращает рассчитанное значение хеш-функции из `XXH32_state_t`.

statePtr не должен быть `NULL`.

**Результат:** Вычисленное значение 32-bit xxHash32 из этого состояния.

предварительно:
примечание:
Вызов XXH32_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH32_digest`](../hash.lm2#L707):**

```lm2
hash\xxhash_modern\XXH32_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:731](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L731) · [xxhash.h:747](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)


<a id="method-capi_4857118e968f6b43"></a>
## `XXH32_endian_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `seed` | `c.xxh_u32` | — |
| `align` | `c.XXH_alignment` | — |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Форма вызова [`XXH32_endian_align`](../hash.lm2#L1681):**

```lm2
hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3181](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07a17da11114e842"></a>
## `XXH32_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@c.XXH32_state_t` | pointer на `XXH32_state_t`, выделенный с помощью `XXH32_createState`(). |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

Освобождает `XXH32_state_t`.

**Результат:** `XXH_OK`.

примечание: `statePtr` должен быть выделен с помощью XXH32_createState().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH32_freeState`](../hash.lm2#L2270):**

```lm2
hash\xxhash_modern\XXH32_freeState(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:667](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L667) · [xxhash.h:679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)


<a id="method-capi_1a816a8a97e669ae"></a>
## `XXH32_hashFromCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_text_hash_extra_xxhash_modern_readonly_XXH32_canonical_t_eb204a1660` | `XXH32_canonical_t` для конвертации. |

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

Преобразует `XXH32_canonical_t` в собственный `XXH32_hash_t`.

src не должен быть `NULL`.

**Результат:** Преобразованный хеш.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH32_hashFromCanonical`](../hash.lm2#L695):**

```lm2
hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:772](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L772) · [xxhash.h:784](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)


<a id="method-capi_2ee85297ab4566e6"></a>
## `XXH32_initAccs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@c.xxh_u32` | — |
| `seed` | `c.xxh_u32` | — |

```c
XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )
```

Устанавливает начальное состояние аккумулятора для XXH32().

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH32_initAccs`](../hash.lm2#L2207):**

```lm2
hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3016](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3016) · [xxhash.h:3021](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)


<a id="method-capi_e6443bdf92ae6edc"></a>
## `XXH32_mergeAccs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u32_a178787333` | — |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )
```

Объединяет дорожки аккумулятора для XXH32().

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Форма вызова [`XXH32_mergeAccs`](../hash.lm2#L759):**

```lm2
hash\xxhash_modern\XXH32_mergeAccs(input_acc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3059](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3059) · [xxhash.h:3064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)


<a id="method-capi_7ed9c99e4054dc25"></a>
## `XXH32_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@c.XXH32_state_t` | Структура состояния для сброса. |
| `seed` | `c.XXH32_hash_t` | Начальное значение 32 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , XXH32_hash_t seed )
```

Сбрасывает `XXH32_state_t`, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH32_update`().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH32_reset`](../hash.lm2#L2154):**

```lm2
hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:690](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L690) · [xxhash.h:706](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)


<a id="method-capi_afd807ac54ad629a"></a>
## `XXH32_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@c.XXH32_state_t` | Структура состояния, которую необходимо обновить. |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

Потребляет блок от `input` до `XXH32_state_t`.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH32_update`](../hash.lm2#L2170):**

```lm2
hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L708) · [xxhash.h:729](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)


<a id="method-capi_43c05cb1f434a727"></a>
## `XXH3_128bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `len` | `size_t` | Длина `data` в byte. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits ( XXH_NOESCAPE const void * data , size_t len )
```

Вычисляет 128-битовый вариант без начального значения XXH3 из `data.`.

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

Битовый вариант 128 XXH3 имеет большую надежность, но имеет некоторые накладные расходы для более коротких входных данных.

Это эквивалентно `XXH3_128bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

см.: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_128bits`](../hash.lm2#L1235):**

```lm2
hash\xxhash_modern\XXH3_128bits(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1380](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1380) · [xxhash.h:1398](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)


<a id="method-capi_9cd0c73b7a01d08f"></a>
## `XXH3_128bits_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH3_state_t_e8b68b75df` | Структура состояния, на основе которой вычисляется хэш. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

Возвращает вычисленное хеш-значение XXH3 128-bit из `XXH3_state_t`.

statePtr не должен быть `NULL`.

**Результат:** Вычисленное хэш-значение XXH3 128-bit для этого состояния.

предварительно:
примечание:
Вызов XXH3_128bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

**Форма вызова [`XXH3_128bits_digest`](../hash.lm2#L634):**

```lm2
hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1549](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1549) · [xxhash.h:1564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)


<a id="method-capi_20769341237e24ab"></a>
## `XXH3_128bits_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretLen` | `size_t` | — |
| `f_hl128` | `c.XXH3_hashLong128_f` | — |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_128bits_internal ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong128_f f_hl128 )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_128bits_internal`](../hash.lm2#L1547):**

```lm2
hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7268](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c295a4eb7bfa9f71"></a>
## `XXH3_128bits_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
- Вызовите его перед `XXH3_128bits_update`().
- Дайджест будет эквивалентен `XXH3_128bits()`.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_128bits_reset`](../hash.lm2#L603):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1462) · [xxhash.h:1480](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)


<a id="method-capi_32669b2540cba4e5"></a>
## `XXH3_128bits_reset_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.
Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

предварительно:
см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_128bits_reset_withSecret`](../hash.lm2#L998):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1502](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1502) · [xxhash.h:1524](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)


<a id="method-capi_beda811d0ec6b580"></a>
## `XXH3_128bits_reset_withSecretandSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed64` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

Примечание. В более ранней версии этой function (<= v0.8.2) была ошибка, из-за которой она генерировала неправильное значение хеш-function, если `seed` == 0  и `length` < XXH3_MIDSIZE_MAX
 и `secret` отличаются от XXH3_generateSecret_fromSeed().
Как указано в контракте, правильный результат хэширования должен быть таким же, как у XXH3_128bits_withSeed(), если результаты `length` <= XXH3_MIDSIZE_MAX.
, сгенерированные этой старой версией, неверны и, следовательно, несопоставимы.

**Форма вызова [`XXH3_128bits_reset_withSecretandSeed`](../hash.lm2#L922):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:2019](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2019) · [xxhash.h:2041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)


<a id="method-capi_c950430659a45a49"></a>
## `XXH3_128bits_reset_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
- Вызовите его перед `XXH3_128bits_update`().
- Дайджест будет эквивалентен `XXH3_128bits_withSeed()`.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_128bits_reset_withSeed`](../hash.lm2#L946):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1482](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1482) · [xxhash.h:1501](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)


<a id="method-capi_4eda636f720c2859"></a>
## `XXH3_128bits_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния, которую необходимо обновить. |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

Потребляет блок от `input` до `XXH3_state_t`.

Вызовите это, чтобы постепенно использовать блоки данных.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

**Форма вызова [`XXH3_128bits_update`](../hash.lm2#L970):**

```lm2
hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1526](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1526) · [xxhash.h:1547](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)


<a id="method-capi_4795460fc2bc5511"></a>
## `XXH3_128bits_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

Вычисляет 128-битный вариант XXH3 с помощью специального "secret".

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

Для генерации хеша можно предоставить любой блок byte в виде "secret".
Это затрудняет подготовку преднамеренного столкновения внешнему субъекту.
Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).
Однако качество секрета влияет на дисперсию алгоритма хеширования.
Поэтому секрет _must_ выглядит как набор случайных byte.
Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.
Всякий раз, когда у вас есть сомнения относительно "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже).
Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte.
Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.
Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_128bits_withSecret`](../hash.lm2#L1170):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1419](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1419) · [xxhash.h:1446](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)


<a id="method-capi_25f409cf9aed049c"></a>
## `XXH3_128bits_withSecretandSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Сегмент memory, подлежащий хешированию, размером не менее `len` byte. |
| `length` | `size_t` | Длина `data` в byte. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секрет, используемый для предсказуемого изменения результата хеширования. |
| `secretSize` | `size_t` | Длина `secret` в byte (должна быть >= XXH3_SECRET_SIZE_MIN) |
| `seed64` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecretandSeed ( XXH_NOESCAPE const void * input , size_t length , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

Вычисляет 128-битовый вариант хэша XXH3 `data.`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

см.: XXH3_64bits_withSecretandSeed(): контракт тот же.

**Форма вызова [`XXH3_128bits_withSecretandSeed`](../hash.lm2#L1126):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1981](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1981) · [xxhash.h:1996](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)


<a id="method-capi_c6ef21c21ae38a99"></a>
## `XXH3_128bits_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSeed ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

Вычисляет 128-битовый вариант хэша XXH3 `data.`.

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

примечание:
семя == 0 дает те же результаты, что и `XXH3_64bits`().

Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

см.: XXH3_128bits(), XXH3_128bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_128bits_withSeed`](../hash.lm2#L1195):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1399](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1399) · [xxhash.h:1418](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)


<a id="method-capi_ef396c0b182c0973"></a>
## `XXH3_64bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits ( XXH_NOESCAPE const void * input , size_t length )
```

Вычисляет 64-битный вариант без начального значения XXH3 хэша `input.`.

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

примечание:
Это эквивалентно `XXH3_64bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

см.:
XXH3_64bits_withSeed(), XXH3_64bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_64bits`](../hash.lm2#L1248):**

```lm2
hash\xxhash_modern\XXH3_64bits(input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1127](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1127) · [xxhash.h:1149](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)


<a id="method-capi_51e31110af40536b"></a>
## `XXH3_64bits_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH3_state_t_e8b68b75df` | Структура состояния, на основе которой вычисляется хэш. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

Возвращает вычисленное хеш-значение XXH3 64-bit из `XXH3_state_t`.

statePtr не должен быть `NULL`.

**Результат:** Вычисленное хеш-значение XXH3 64-bit для этого состояния.

предварительно:
примечание:
Вызов XXH3_64bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_64bits_digest`](../hash.lm2#L645):**

```lm2
hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1342](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1342) · [xxhash.h:1358](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)


<a id="method-capi_e9ee42fa35beceed"></a>
## `XXH3_64bits_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretLen` | `size_t` | — |
| `f_hashLong` | `c.XXH3_hashLong64_f` | — |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_64bits_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong64_f f_hashLong )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_64bits_internal`](../hash.lm2#L1305):**

```lm2
hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6444](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1a146a1d437ea73"></a>
## `XXH3_64bits_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
- Вызовите эту function перед `XXH3_64bits_update`().
- Дайджест будет эквивалентен `XXH3_64bits()`.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_64bits_reset`](../hash.lm2#L610):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1250](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1250) · [xxhash.h:1269](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)


<a id="method-capi_9d193616e3617606"></a>
## `XXH3_64bits_reset_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.

Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_64bits_reset_withSecret`](../hash.lm2#L1007):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1293](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1293) · [xxhash.h:1317](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)


<a id="method-capi_9ee0059ba486dbb0"></a>
## `XXH3_64bits_reset_withSecretandSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed64` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

**Форма вызова [`XXH3_64bits_reset_withSecretandSeed`](../hash.lm2#L932):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:2001](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2001) · [xxhash.h:2015](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)


<a id="method-capi_7275c9571c507885"></a>
## `XXH3_64bits_reset_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния для сброса. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
- Вызовите эту function перед `XXH3_64bits_update`().
- Дайджест будет эквивалентен `XXH3_64bits_withSeed()`.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_64bits_reset_withSeed`](../hash.lm2#L954):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1271](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1271) · [xxhash.h:1291](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)


<a id="method-capi_9e4f9a416fc81057"></a>
## `XXH3_64bits_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Структура состояния, которую необходимо обновить. |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

Потребляет блок от `input` до `XXH3_state_t`.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH3_64bits_update`](../hash.lm2#L979):**

```lm2
hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1319](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1319) · [xxhash.h:1340](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)


<a id="method-capi_31b006cbd328e87a"></a>
## `XXH3_64bits_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

Вычисляет 64-битовый вариант XXH3 с помощью специального "secret".

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

предварительно:
memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Для генерации хеша можно предоставить любой блок byte в виде "secret".
Это затрудняет подготовку преднамеренного столкновения внешнему субъекту.
Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).
Однако качество секрета влияет на дисперсию алгоритма хеширования.
Поэтому секрет _must_ выглядит как набор случайных byte.
Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.
Если у вас есть сомнения по поводу "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже).
Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte.
Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.
Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_64bits_withSecret`](../hash.lm2#L1144):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1186](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1186) · [xxhash.h:1218](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)


<a id="method-capi_310372fd73f87f1f"></a>
## `XXH3_64bits_withSecretandSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования.  Эти варианты генерируют хеш-значения, используя: - `seed` для ключей "short" (< `XXH3_MIDSIZE_MAX` = 240 bytes) - `secret` для ключей "large" (>= `XXH3_MIDSIZE_MAX`).  Как правило, это повышает скорость по сравнению с `_withSeed()` или `_withSecret()`. `_withSeed()` , которые генерируют секрет на лету для ключей "large". Это быстро, но может быть заметно для ключей "not so large" (< 1 KB). `_withSecret()`  должен генерировать mask на лету для ключей "small", что требует больше инструкций, чем варианты _withSeed(). Таким образом, вариант _withSecretandSeed сочетает в себе лучшее из обоих миров.  Когда `secret` был сгенерирован с помощью XXH3_generateSecret_fromSeed(), этот вариант дает *точно* те же результаты, что и вариант `_withSeed()`, следовательно, предлагая только чистое преимущество в скорости на входе "large", пропуская необходимость заново генерировать секрет для каждого большого ввода.  Другой сценарий использования — хэшировать секрет с битовым хэш-значением 64, например, с помощью XXH3_64bits(), который затем становится начальным значением, а затем использовать как начальное значение, так и секрет в _withSecretandSeed(). Помимо скорости, дополнительным преимуществом является то, что каждый bit в секрете имеет вероятность 50% поменять местами каждый bit в выходных данных за счет его воздействия на начальное число.  Это не гарантируется при использовании секрета непосредственно в сценариях "small data", поскольку для небольших данных используются только части секрета. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecretandSeed ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed )
```

Вычисляет 64/128-битовый вариант хэша XXH3 `data.`.

**Native result:** `XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_64bits_withSecretandSeed`](../hash.lm2#L1107):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1942](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1942) · [xxhash.h:1977](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)


<a id="method-capi_01157d8d3937b2a3"></a>
## `XXH3_64bits_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSeed ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

Вычисляет 64-битовый вариант хеша XXH3 `input.`.

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако, если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

примечание:
семя == 0 дает те же результаты, что и `XXH3_64bits`().

Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH3_64bits_withSeed`](../hash.lm2#L1210):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1151](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1151) · [xxhash.h:1175](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)


<a id="method-capi_009908897a03fa16"></a>
## `XXH3_accumulate_512_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_accumulate_512_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова [`XXH3_accumulate_512_avx2`](../hash.lm2#L1858):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5142](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff23e62f65cba257"></a>
## `XXH3_accumulate_512_avx512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_accumulate_512_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова [`XXH3_accumulate_512_avx512`](../hash.lm2#L1871):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5039](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84074c1a3f10fcbd"></a>
## `XXH3_accumulate_512_lasx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_lasx`](../hash.lm2#L1896):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5822](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3990102f9dfc80d"></a>
## `XXH3_accumulate_512_lsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_lsx`](../hash.lm2#L1903):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5758](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b90b02e689959003"></a>
## `XXH3_accumulate_512_neon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

Цикл массовой обработки для NEON и WASM SIMD128..

Путь кода NEON на самом деле частично скалярен при работе на AArch64. Это сделано для оптимизации конвейерной обработки и может обеспечить ускорение до 15% в зависимости от CPU, а также устраняет некоторые проблемы с генерацией кода GCC.

**Native result:** `XXH_FORCE_INLINE void`.

см.: XXH3_NEON_LANES для настройки и подробностей об этой оптимизации.

Длинное умножение 32 на 64-bit NEON использует половину вектора целых чисел 32 вместо других платформ, которые маскируют полные векторы 64-bit, поэтому настройка более сложна, чем просто сдвиг вправо.

Дополнительно есть оптимизация для полос 4, сразу отмеченная ниже.

Поскольку, как уже говорилось, наиболее оптимальное количество дорожек для Cortex — это 6, должны быть *три* версии операции накопления, используемые для оставшихся полос 2.

SIMD128 из WASM использует полифил arm_neon.h от SIMDe, поскольку внутренние функции почти идеально перекрываются.

**Форма вызова [`XXH3_accumulate_512_neon`](../hash.lm2#L1911):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5366](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5366) · [xxhash.h:5391](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)


<a id="method-capi_16f86657219c14ca"></a>
## `XXH3_accumulate_512_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_rvv`](../hash.lm2#L1918):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69c5d7cbfa131357"></a>
## `XXH3_accumulate_512_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

Обрабатывает блок byte данных 64, используя скалярный путь.

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_scalar`](../hash.lm2#L1926):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6068](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6068) · [xxhash.h:6073](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)


<a id="method-capi_ee446b46233021e8"></a>
## `XXH3_accumulate_512_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_accumulate_512_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова [`XXH3_accumulate_512_sse2`](../hash.lm2#L1884):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_486603fd17bff0c3"></a>
## `XXH3_accumulate_512_sve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_sve ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_sve`](../hash.lm2#L1933):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5648](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3316b566f7ea1fc2"></a>
## `XXH3_accumulate_512_vsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_vsx`](../hash.lm2#L1940):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5578](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fdb288837f209c2b"></a>
## `XXH3_accumulate_sve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u64_XXH_RESTRICT_83034c43be` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `nbStripes` | `size_t` | — |

```c
XXH_FORCE_INLINE void XXH3_accumulate_sve ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , size_t nbStripes )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_sve`](../hash.lm2#L2031):**

```lm2
hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_27070425e19cfa8f"></a>
## `XXH3_combine16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | — |
| `h128` | `c.XXH128_hash_t` | — |

```c
XXH_FORCE_INLINE void XXH3_combine16 ( void * dst , XXH128_hash_t h128 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_combine16`](../hash.lm2#L2117):**

```lm2
hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7451](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7984b148d43d0c5"></a>
## `XXH3_consumeStripes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u64_XXH_RESTRICT_83034c43be` | pointer на дорожки аккумулятора 8 |
| `nbStripesSoFarPtr` | `c.lmx_text_hash_extra_xxhash_modern_size_t_XXH_RESTRICT_863a72fae1` | pointer входа/выхода на количество оставшихся полос в блоке* |
| `nbStripesPerBlock` | `size_t` | Количество полос в блоке |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | pointer ввода |
| `nbStripes` | `size_t` | Количество полос для обработки |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | Секретный pointer |
| `secretLimit` | `size_t` | offset последнего блока в `secret` |
| `f_acc` | `c.XXH3_f_accumulate` | pointer на реализацию XXH3_accumulate |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | pointer на реализацию XXH3_scrambleAcc |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

Обрабатывает большой ввод для XXH3_update() и XXH3_digest_long().

В отличие от XXH3_hashLong_internal_loop(), он может обрабатывать данные, перекрывающие блок.

**Результат:** pointer за концом `input` после обработки

**Форма вызова [`XXH3_consumeStripes`](../hash.lm2#L2016):**

```lm2
hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6679) · [xxhash.h:6697](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)


<a id="method-capi_4653973ef0bd52e4"></a>
## `XXH3_copyState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | Состояние, в которое необходимо скопировать. |
| `src_state` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH3_state_t_e8b68b75df` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )
```

Копирует один `XXH3_state_t` в другой.

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

**Native result:** `void`.

предварительно:

**Форма вызова [`XXH3_copyState`](../hash.lm2#L904):**

```lm2
hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1240](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1240) · [xxhash.h:1248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)


<a id="method-capi_1a9533d99101ec50"></a>
## `XXH3_createState`

### Аргументы

Без аргументов.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )
```

**Native result:** `XXH_MALLOCF XXH3_state_t *`.

**Форма вызова [`XXH3_createState`](../hash.lm2#L2248):**

```lm2
hash\xxhash_modern\XXH3_createState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [xxhash.h:1237](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a591be4f0b84629"></a>
## `XXH3_digest_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@c.XXH64_hash_t` | — |
| `state` | `c.lmx_text_hash_extra_xxhash_modern_readonly_XXH3_state_t_198776a194` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_unsigned_char_96da4e3411` | — |

```c
XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_digest_long`](../hash.lm2#L2195):**

```lm2
hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06463f115aee73fc"></a>
## `XXH3_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@c.XXH3_state_t` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_freeState ( XXH3_state_t * statePtr )
```

**Native result:** `XXH_errorcode`.

**Форма вызова [`XXH3_freeState`](../hash.lm2#L2280):**

```lm2
hash\xxhash_modern\XXH3_freeState(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1238](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238) · [xxhash.h:6587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6587)


<a id="method-capi_8cc758caf46133f6"></a>
## `XXH3_generateSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secretBuffer` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_void_1dd09539a9` | Записываемый buffer для производных секретных данных с высокой энтропией. |
| `secretSize` | `size_t` | Размер secretBuffer в byte.  Должно быть >= XXH3_SECRET_SIZE_MIN. |
| `customSeed` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Пользовательский контент. |
| `customSeedSize` | `size_t` | Размер customSeed в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_generateSecret ( XXH_NOESCAPE void * secretBuffer , size_t secretSize , XXH_NOESCAPE const void * customSeed , size_t customSeedSize )
```

Получите секрет с высокой энтропией из любого пользовательского контента с именем customSeed.

XXH3_128bits_reset_withSecret() и `XXH3_64bits_reset_withSecret`() являются частью этого списка. Все они принимают parameter `secret`, который должен быть достаточно большим по соображениям реализации (>= `XXH3_SECRET_SIZE_MIN`)
_and_  имеет очень высокую энтропию (состоит из byte случайного вида).
Эти условия могут быть высокой планкой, поэтому для обеспечения надлежащего качества можно использовать `XXH3_generateSecret`().

customSeed может быть чем угодно. Он может иметь любой размер, даже маленький, а его содержимое может быть каким угодно, даже исходниками "poor entropy" типа связки нулей. Тем не менее, полученный `secret` будет обладать всеми необходимыми качествами.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

Сгенерированный секрет можно использовать в сочетании с function `*_withSecret()`.
Варианты `_withSecret()` полезны для обеспечения более высокого уровня защиты, чем битовое начальное число 64, поскольку внешнему субъекту становится намного сложнее угадать, как повлиять на логику вычислений.

function принимает на вход пользовательское начальное число любой длины и любого содержания и извлекает из него высокоэнтропийный секрет длиной `secretSize` в уже выделенный buffer `secretBuffer.`.

Сгенерированный секрет затем можно использовать с любым вариантом `*_withSecret()`.
function `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

предварительно:
- `secretSize` должно быть >= `XXH3_SECRET_SIZE_MIN`
- Когда `customSeedSize` > 0,  подает NULL как customSeed, это неопределенное поведение.

Пример кода:

**Пример из документации:**

```c
   #include <stdio.h>
   #include <stdlib.h>
   #include <string.h>
   #define XXH_STATIC_LINKING_ONLY // expose unstable API
   #include "xxhash.h"
   // Hashes argv[2] using the entropy from argv[1].
   int main(int argc, char* argv[])
   {
       char secret[XXH3_SECRET_SIZE_MIN];
       if (argv != 3) { return 1; }
       XXH3_generateSecret(secret, sizeof(secret), argv[1], strlen(argv[1]));
       XXH64_hash_t h = XXH3_64bits_withSecret(
            argv[2], strlen(argv[2]),
            secret, sizeof(secret)
       );
       printf("%016llx\n", (unsigned long long) h);
   }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`XXH3_generateSecret`](../hash.lm2#L1272):**

```lm2
hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1837](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1837) · [xxhash.h:1895](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)


<a id="method-capi_5022c866a9fdd82d"></a>
## `XXH3_generateSecret_fromSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secretBuffer` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_void_1dd09539a9` | Записываемый buffer размером `XXH3_SECRET_DEFAULT_SIZE` byte. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования.  Сгенерированный секрет можно использовать в сочетании с вариантами `*_withSecret()` и `_withSecretandSeed()`.  Пример хэш-class C++ `std::string`: |

```c
XXH_PUBLIC_API void XXH3_generateSecret_fromSeed ( XXH_NOESCAPE void * secretBuffer , XXH64_hash_t seed )
```

Создайте тот же секрет, что и варианты _withSeed().

**Native result:** `void`.

**Пример из документации:**

```cpp
   #include <string>
   #define XXH_STATIC_LINKING_ONLY // expose unstable API
   #include "xxhash.h"
   // Slow, seeds each time
   class HashSlow {
       XXH64_hash_t seed;
   public:
       HashSlow(XXH64_hash_t s) : seed{s} {}
       size_t operator()(const std::string& x) const {
           return size_t{XXH3_64bits_withSeed(x.c_str(), x.length(), seed)};
       }
   };
   // Fast, caches the seeded secret for future uses.
   class HashFast {
       unsigned char secret[XXH3_SECRET_DEFAULT_SIZE];
   public:
       HashFast(XXH64_hash_t s) {
           XXH3_generateSecret_fromSeed(secret, seed);
       }
       size_t operator()(const std::string& x) const {
           return size_t{
               XXH3_64bits_withSecret(x.c_str(), x.length(), secret, sizeof(secret))
           };
       }
   };
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`XXH3_generateSecret_fromSeed`](../hash.lm2#L1285):**

```lm2
hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1897](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1897) · [xxhash.h:1935](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)


<a id="method-capi_02d8281e49532d2b"></a>
## `XXH3_hashLong_128b_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretLen` | `size_t` | — |

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_hashLong_128b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

Для производительности важно, чтобы XXH3_hashLong() не был встроенным.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_default`](../hash.lm2#L1343):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7204](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7204) · [xxhash.h:7208](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)


<a id="method-capi_fcd11e7c70ed856a"></a>
## `XXH3_hashLong_128b_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_internal ( const void * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_internal`](../hash.lm2#L1443):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7189](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f263453e6c959d1"></a>
## `XXH3_hashLong_128b_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretLen` | `size_t` | — |

```c
XXH3_WITH_SECRET_INLINE XXH128_hash_t XXH3_hashLong_128b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

Для производительности важно передать compiler `secretLen` (когда он статический), чтобы он мог правильно оптимизировать векторизованный цикл.

Когда размер секрета неизвестен или на GCC 12 , где смесь NO_INLINE и FORCE_INLINE ломается -Ог, это XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSecret`](../hash.lm2#L1325):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7217](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7217) · [xxhash.h:7225](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)


<a id="method-capi_3fb5303517e81f0f"></a>
## `XXH3_hashLong_128b_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretLen` | `size_t` | — |

```c
XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

Для производительности важно, чтобы XXH3_hashLong не был встроенным.

**Native result:** `XXH_NO_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSeed`](../hash.lm2#L1505):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7252](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7252) · [xxhash.h:7256](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)


<a id="method-capi_4ea75fb72662fd0d"></a>
## `XXH3_hashLong_128b_withSeed_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |
| `f_initSec` | `c.XXH3_f_initCustomSecret` | — |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSeed_internal`](../hash.lm2#L1463):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7235](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0846ae7fdf1b4dcf"></a>
## `XXH3_hashLong_64b_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretLen` | `size_t` | — |

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_hashLong_64b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

С точки зрения производительности предпочтительно, чтобы XXH3_hashLong не был встроенным, поскольку это приводит к уменьшению размера function для небольших данных и упрощению кэширования инструкций. Обратите внимание, что внутри этой function no_inline мы встраиваем внутренний цикл и предоставляем статически определенный секретный размер, позволяющий оптимизировать векторный цикл.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_default`](../hash.lm2#L1385):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6382](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6382) · [xxhash.h:6389](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)


<a id="method-capi_19518f19c39acde7"></a>
## `XXH3_hashLong_64b_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `secretSize` | `size_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_internal ( const void * XXH_RESTRICT input , size_t len , const void * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_internal`](../hash.lm2#L1423):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6352](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76e4fd68840a20c2"></a>
## `XXH3_hashLong_64b_withSecret`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed64` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretLen` | `size_t` | — |

```c
XXH3_WITH_SECRET_INLINE XXH64_hash_t XXH3_hashLong_64b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

Для производительности важно передавать размер секрета (когда он статический), чтобы compiler мог правильно оптимизировать векторизованный цикл. Это существенно влияет на производительность ключей "medium" (<1 KB)  при использовании набора инструкций AVX. Когда размер секрета неизвестен или на GCC 12 , где сочетание NO_INLINE и FORCE_INLINE нарушается - да, это XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSecret`](../hash.lm2#L1365):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6367](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6367) · [xxhash.h:6375](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)


<a id="method-capi_4dde472568b38433"></a>
## `XXH3_hashLong_64b_withSeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |
| `len` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretLen` | `size_t` | — |

```c
XXH_NO_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

Для производительности важно, чтобы XXH3_hashLong не был встроенным.

**Native result:** `XXH_NO_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSeed`](../hash.lm2#L1403):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6427](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6427) · [xxhash.h:6431](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)


<a id="method-capi_7f1d4dd4cfe24ed5"></a>
## `XXH3_hashLong_64b_withSeed_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |
| `len` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |
| `f_initSec` | `c.XXH3_f_initCustomSecret` | — |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

Создайте собственный ключ на основе изменения XXH3_kSecret по умолчанию с начальным значением, а затем используйте этот ключ для хеширования в длинном режиме.

Эта операция выполняется достаточно быстро, но, тем не менее, требует немного времени.
Старайтесь избегать этого, когда это возможно (обычно, когда семя == 0).

Для производительности важно, чтобы XXH3_hashLong не был встроенным. Не знаю почему (может быть, cache-память?), но разница большая и легко измеримая.

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSeed_internal`](../hash.lm2#L1527):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6396](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6396) · [xxhash.h:6408](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)


<a id="method-capi_524586ba69016a24"></a>
## `XXH3_hashLong_internal_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u64_XXH_RESTRICT_83034c43be` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |

```c
XXH_FORCE_INLINE void XXH3_hashLong_internal_loop ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_hashLong_internal_loop`](../hash.lm2#L2052):**

```lm2
hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6272](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c812dbc84f99651"></a>
## `XXH3_initCustomSecret_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_initCustomSecret_avx2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова [`XXH3_initCustomSecret_avx2`](../hash.lm2#L1788):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5205](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1033cd4bc5d1d922"></a>
## `XXH3_initCustomSecret_avx512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_initCustomSecret_avx512 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова [`XXH3_initCustomSecret_avx512`](../hash.lm2#L1799):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5112](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77b97ff98d564099"></a>
## `XXH3_initCustomSecret_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_rvv ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_initCustomSecret_rvv`](../hash.lm2#L1809):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5969](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44822593dd8f2a21"></a>
## `XXH3_initCustomSecret_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_scalar ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_initCustomSecret_scalar`](../hash.lm2#L1815):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6131](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff8234e5a59128ac"></a>
## `XXH3_initCustomSecret_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_initCustomSecret_sse2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова [`XXH3_initCustomSecret_sse2`](../hash.lm2#L1777):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5312](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dd0123d5a75a41e"></a>
## `XXH3_len_0to16_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

Допущение: размер `secret` >= XXH3_SECRET_SIZE_MIN.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_0to16_128b`](../hash.lm2#L1698):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7041) · [xxhash.h:7045](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)


<a id="method-capi_1bb641face33291c"></a>
## `XXH3_len_0to16_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_0to16_64b`](../hash.lm2#L1740):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4741](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee8fec7c4c35458e"></a>
## `XXH3_len_129to240_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_len_129to240_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_129to240_128b`](../hash.lm2#L1638):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7120](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83f58f6ceabf9915"></a>
## `XXH3_len_129to240_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_len_129to240_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_129to240_64b`](../hash.lm2#L1611):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4876](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14073a38494508fb"></a>
## `XXH3_len_17to128_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_17to128_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_17to128_128b`](../hash.lm2#L1647):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:7076](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_678646b6106d5e10"></a>
## `XXH3_len_17to128_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secretSize` | `size_t` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_17to128_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

Для ключей среднего диапазона XXH3 использует вариант Mum-hash.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_17to128_64b`](../hash.lm2#L1621):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4838](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4838) · [xxhash.h:4840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)


<a id="method-capi_88193e53ee1f0912"></a>
## `XXH3_len_1to3_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_1to3_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

======================================= XXH3 128 bits (также известный как вариант XXH128) ========================================== XXH3 с bit 128 имеет лучшее смешивание и прочность, чем вариант с bit 64, даже не считая значительно большего размер вывода.

Например, предпринимаются дополнительные шаги для уменьшения коллизий, зависящих от начального числа, во входных данных 17-240 byte (см. XXH3_mix16B и XXH128_mix32B). Обратите внимание, что эти шаги только смягчают, но не устраняют проблему: см. DISCLAIMER над XXH3_mix16B(), чтобы узнать о случаях, когда проблема решается.

Эта сила, естественно, достигается за счет некоторой скорости, особенно на коротких дистанциях. Обратите внимание, что более длинные хэши работают примерно так же быстро, как битовая версия 64, поскольку в ней используется лишь небольшая модификация битового цикла 64.

XXH128 также больше ориентирован на битовые машины 64. Для хэша _128-bit_ на bit 32 это по-прежнему очень быстро (обычно он очищает XXH64).

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_1to3_128b`](../hash.lm2#L1709):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6894) · [xxhash.h:6914](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)


<a id="method-capi_cde1f4dee991ba72"></a>
## `XXH3_len_1to3_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_1to3_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

При очень коротких длинах входных данных недостаточно, чтобы полностью скрыть секреты или использовать весь секрет.

Кроме того, мы можем выполнить лишь ограниченное количество микширований, прежде чем это существенно повлияет на производительность.

Поэтому мы используем разные разделы секрета и всегда смешиваем два секретных образца с XOR. Это не должно влиять на производительность вариантов без семян или withSeed, поскольку все _should_ постоянно сворачивается современными compiler.

Смешение XOR скрывает отдельные части секрета и увеличивает энтропию.

Это добавляет дополнительный уровень прочности для пользовательских секретов.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_1to3_64b`](../hash.lm2#L1749):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4669](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4669) · [xxhash.h:4686](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)


<a id="method-capi_437281d0da59dca0"></a>
## `XXH3_len_4to8_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_4to8_128b`](../hash.lm2#L1717):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6943](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_561892d5a185d67b"></a>
## `XXH3_len_4to8_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_4to8_64b`](../hash.lm2#L1757):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70ecacebdba8189f"></a>
## `XXH3_len_9to16_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_9to16_128b`](../hash.lm2#L1725):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6970](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c48a76a328d1805"></a>
## `XXH3_len_9to16_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `len` | `size_t` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | — |
| `seed` | `c.XXH64_hash_t` | — |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_9to16_64b`](../hash.lm2#L1765):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4724](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c5cf4aec90544bc"></a>
## `XXH3_mix16B`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `seed64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix16B ( const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , xxh_u64 seed64 )
```

DISCLAIMER: путь кода среднего размера, построенный на XXH3_mix16B() (длины от 17 до 240), имеет известные проблемы с коллизиями. XXH3 — это некриптографический хеш: устойчивость к коллизиям не является одной из его гарантий, а начальное число (или пользовательский секрет) только делает преднамеренные коллизии *усложняющими*, но не является границей безопасности. Тем не менее, эти недостатки документированы здесь, чтобы пользователи, полагающиеся на начальное значение низкой вероятности столкновения для каждой пары, знали, чего ожидать.

1) XXH3_mul128_fold64()  не разделяет дополняемые множимые.
По модулю 2^128 и с s = a + b + 1 :
(~a) * (~b) == a*b + s - (s + 1) * 2^64, поэтому младшая половина произведения получает `s`, а старшая половина теряет `s`.
Поскольку цепочки переноса короткие, обе половины довольно часто меняют одни и те же bit, оставляя их xor ("fold") неизменным с вероятностью ~2^-27 вместо идеального 2^-64. Дополнение к одному множимому ведет себя таким же образом.

Следствие для XXH3_64bits(): для любой длины в [32, 240], два сообщения, отличающиеся только дополнением своих первых 8 (или первых 16) byte, конфликтуют с вероятностью ~2^-27 по равномерно случайному секрету. Вариант _withSeed также затрагивается, но вероятность его коллизии зависит от выбранной пары, поскольку битовое начальное число 64 создает структурированный секрет.
Было измерено, что фиксированная пара сталкивается с вероятностью ~ 2^-21 из-за случайных начальных чисел. Это наблюдаемый результат, а не известная верхняя граница.

Последствие для XXH128(): XXH128_mix32B()  смешивает каждый фрагмент byte 16 во второй раз как необработанную сумму bit 64, что обычно нарушает приведенный выше шаблон.
Но эта сумма *также* инвариантна относительно дополнения, когда w0 + w1 == 2^64 - 1, , и при этом дополнительном ограничении обе выходные половины сталкиваются одновременно, опять же с вероятностью ~2^-27 по равномерно случайному секрету. Это также влияет на посеянный вариант, и его точная вероятность также может зависеть от выбранной пары.
Таким образом, битовый вариант 128 невосприимчив к _not_, вопреки тому, что считалось ранее, и его эффективный запас здесь (2^-27 против идеального 2^-128) даже тоньше, чем у битового 64.

Подробный анализ и измерения в
Мультиколлизии, зависящие от https://github.com/Cyan4973/xxHash/issues/1127 .

2) *seed*, из-за умножения на ноль: когда одно из двух множимых ниже равно нулю, весь фрагмент byte 16 перестает участвовать в хеше, поэтому все фрагменты, имеющие это свойство, сталкиваются.
Для случайных входных данных это 1 в 2^63 вероятность отмены последовательных byte 8 в function, вызываемой не более 16 раз за хэш, следовательно, по существу недостижимой случайно. Но он легко доступен злоумышленнику, знающему секрет (т. е. незаданные варианты). Для сравнения, классический UMAC принимает 1 в 2^31, вероятность того, что последовательные byte 4 отменят секрет произвольное количество раз (адресуется для длинных входных данных в XXH3_accumulate_512).

Ничто из вышеперечисленного не может быть исправлено без изменения XXH3_mix16B(), которое изменит каждое значение хеш-function в диапазоне [17, 240] range], а выходные значения XXH3 теперь заморожены. Поэтому, если для вашего варианта использования важна устойчивость к состязательным столкновениям, используйте вместо этого криптографический хэш или MAC.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH3_mix16B`](../hash.lm2#L1593):**

```lm2
hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4751](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4751) · [xxhash.h:4806](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)


<a id="method-capi_c77c83efa63e8677"></a>
## `XXH3_mix2Accs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u64_XXH_RESTRICT_53363e2673` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix2Accs ( const xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH3_mix2Accs`](../hash.lm2#L1575):**

```lm2
hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6305](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6448734258aaab42"></a>
## `XXH3_scalarRound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_void_readonly_XXH_RESTRICT_0bae068627` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_void_readonly_XXH_RESTRICT_0bae068627` | — |
| `lane` | `size_t` | — |

```c
XXH_FORCE_INLINE void XXH3_scalarRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT input , void const * XXH_RESTRICT secret , size_t lane )
```

Скалярный раунд для `XXH3_accumulate_512_scalar`().

Это извлекается в отдельную function, поскольку путь NEON использует комбинацию NEON и скаляра.

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scalarRound`](../hash.lm2#L1844):**

```lm2
hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6042](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6042) · [xxhash.h:5359](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)


<a id="method-capi_98ac6c434c155476"></a>
## `XXH3_scalarScrambleRound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_void_readonly_XXH_RESTRICT_0bae068627` | — |
| `lane` | `size_t` | — |

```c
XXH_FORCE_INLINE void XXH3_scalarScrambleRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT secret , size_t lane )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scalarScrambleRound`](../hash.lm2#L1828):**

```lm2
hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:5363](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de4f1a92b1b8b1e1"></a>
## `XXH3_scrambleAcc_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_scrambleAcc_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова `XXH3_scrambleAcc_avx2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5177](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b727f5634931d72b"></a>
## `XXH3_scrambleAcc_avx512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_scrambleAcc_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

XXH3_scrambleAcc: шифрует аккумуляторы для улучшения смешивания.

Умножение не идеально, как объяснил Google в HighwayHash:

// Умножение смешивает/перемешивает byte 0-7  результата bit 64 в // различной степени. В порядке убывания качества byte // 3 4 2 5 1 6 0 7  имеют качество 228 224 164 160 100 96 36 32.
// Как и ожидалось, верхние и нижние byte намного хуже.

Источник: https://github.com/google/highwayhash/blob/0aaf66b/highwayhash/hh_avx2.h#L291

Поскольку наш алгоритм использует псевдослучайный секрет для добавления некоторой дисперсии в смесь, нам не нужно (или мы не хотим) смешивать так часто или так часто, как это делает HighwayHash.

Это не так сложно, как XXH3_accumulate, но все равно написано в SIMD, чтобы избежать извлечения.

Эту подпрограмму используют как XXH3_64bits, так и XXH3_128bits.

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова `XXH3_scrambleAcc_avx512`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5067](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5067) · [xxhash.h:5089](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)


<a id="method-capi_e30849b89f0144a5"></a>
## `XXH3_scrambleAcc_lasx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_lasx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5856](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1680c2be9980631b"></a>
## `XXH3_scrambleAcc_lsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_lsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5792](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b880b90303149929"></a>
## `XXH3_scrambleAcc_neon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void XXH3_scrambleAcc_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_neon`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5519](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97f4f147cc069c63"></a>
## `XXH3_scrambleAcc_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void XXH3_scrambleAcc_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_rvv`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5939](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31f0167e709bb7ef"></a>
## `XXH3_scrambleAcc_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

Перемешивает аккумуляторы после прочтения большого фрагмента.

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scrambleAcc_scalar`](../hash.lm2#L1952):**

```lm2
hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6117](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6117) · [xxhash.h:6122](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)


<a id="method-capi_d523b2b61a48315e"></a>
## `XXH3_scrambleAcc_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_scrambleAcc_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова `XXH3_scrambleAcc_sse2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5284](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cebb4ceafdbe727"></a>
## `XXH3_scrambleAcc_vsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_void_XXH_RESTRICT_6f5384d012` | — |
| `secret` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_XXH_RESTRICT_0d05ed9d6a` | — |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_vsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [xxhash.h:5614](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e40c7143c800e01"></a>
## `XXH3_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.lmx_text_hash_extra_xxhash_modern_XXH3_state_t_XXH_RESTRICT_const_73b90bd9f1` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_XXH_RESTRICT_71d4e2ea2e` | — |
| `len` | `size_t` | — |
| `f_acc` | `c.XXH3_f_accumulate` | — |
| `f_scramble` | `c.XXH3_f_scrambleAcc` | — |

```c
XXH_FORCE_INLINE XXH_errorcode XXH3_update ( XXH3_state_t * XXH_RESTRICT const state , const xxh_u8 * XXH_RESTRICT input , size_t len , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

Эта function принимает f_acc и f_scramble в качестве function pointer, что позволяет реализовать несколько вариантов с разными этапами ускорения и скремблирования. Это особенно полезно для реализации нескольких вариантов векторов с разными внутренними function.

**Native result:** `XXH_FORCE_INLINE XXH_errorcode`.

**Форма вызова [`XXH3_update`](../hash.lm2#L880):**

```lm2
hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6737](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6737) · [xxhash.h:6742](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)


<a id="method-capi_91f925b5ad5e4c93"></a>
## `XXH3_update_regular`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH3_state_t_431acc694c` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | — |
| `len` | `size_t` | — |

```c
XXH_NO_INLINE XXH_errorcode XXH3_update_regular ( XXH_NOESCAPE XXH3_state_t * state , XXH_NOESCAPE const void * input , size_t len )
```

Эту процедуру используют как XXH3_64bits_update, так и XXH3_128bits_update.

**Native result:** `XXH_NO_INLINE XXH_errorcode`.

**Форма вызова [`XXH3_update_regular`](../hash.lm2#L1021):**

```lm2
hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6821](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6821) · [xxhash.h:6825](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)


<a id="method-capi_9414e22b0fb42608"></a>
## `XXH64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `c.XXH64_hash_t` | Битовое начальное значение 64 для предсказуемого изменения вывода хеша. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64 ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

Вычисляет битовый хэш 64 для `input` с помощью xxHash64.

**Результат:** Вычисленное значение 64-bit xxHash64.

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

**Форма вызова [`XXH64`](../hash.lm2#L1219):**

```lm2
hash\xxhash_modern\XXH64(input_input input_length input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L893) · [xxhash.h:909](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)


<a id="method-capi_500862020779b3c2"></a>
## `XXH64_canonicalFromHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH64_canonical_t_1127ca4a77` | pointer `XXH64_canonical_t`, который необходимо сохранить. |
| `hash` | `c.XXH64_hash_t` | `XXH64_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )
```

Преобразует `XXH64_hash_t` в `XXH64_canonical_t` с прямым порядком байтов.

dst не должен быть `NULL`.

**Native result:** `void`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH64_canonicalFromHash`](../hash.lm2#L1033):**

```lm2
hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1022](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1022) · [xxhash.h:1033](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)


<a id="method-capi_6eb37a2d22285302"></a>
## `XXH64_consumeLong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u64_XXH_RESTRICT_83034c43be` | — |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_xxh_u8_readonly_XXH_RESTRICT_525552151e` | — |
| `len` | `size_t` | — |
| `align` | `c.XXH_alignment` | — |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Потребляет блок данных для XXH64().

**Результат:** конечный pointer ввода.

**Форма вызова [`XXH64_consumeLong`](../hash.lm2#L1988):**

```lm2
hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3557](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3557) · [xxhash.h:3564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)


<a id="method-capi_f50f353f7d790d74"></a>
## `XXH64_copyState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH64_state_t_eadc7d48f4` | Состояние, в которое необходимо скопировать. |
| `src_state` | `c.lmx_text_hash_extra_xxhash_modern_readonly_XXH64_state_t_0a8cf01f33` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

Копирует один `XXH64_state_t` в другой.

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

**Native result:** `void`.

предварительно:

**Форма вызова [`XXH64_copyState`](../hash.lm2#L1075):**

```lm2
hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:946](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L946) · [xxhash.h:954](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)


<a id="method-capi_ad37dd8a3a733aff"></a>
## `XXH64_createState`

### Аргументы

Без аргументов.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )
```

Выделяет `XXH64_state_t`.

**Результат:** Выделенный pointer `XXH64_state_t` в случае успеха.
`NULL` при сбое.

примечание: необходимо освободить с помощью XXH64_freeState().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH64_createState`](../hash.lm2#L2258):**

```lm2
hash\xxhash_modern\XXH64_createState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [xxhash.h:921](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L921) · [xxhash.h:931](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)


<a id="method-capi_0dc543cb77af2d6b"></a>
## `XXH64_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH64_state_t_eebc905978` | Структура состояния, на основе которой вычисляется хэш. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_digest ( XXH_NOESCAPE const XXH64_state_t * statePtr )
```

Возвращает вычисленное значение хеш-функции из `XXH64_state_t`.

statePtr не должен быть `NULL`.

**Результат:** Вычисленное значение 64-bit xxHash64 из этого состояния.

предварительно:
примечание:
Вызов XXH64_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH64_digest`](../hash.lm2#L669):**

```lm2
hash\xxhash_modern\XXH64_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:997](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L997) · [xxhash.h:1013](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)


<a id="method-capi_d215c06bd00a4190"></a>
## `XXH64_endian_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | , len ,seed Передается непосредственно из `XXH64`(). |
| `len` | `size_t` | Передаётся напрямую из `XXH64`(): argument 2 исходной группы `input, len, seed`. |
| `seed` | `c.xxh_u64` | Передаётся напрямую из `XXH64`(): argument 3 исходной группы `input, len, seed`. |
| `align` | `c.XXH_alignment` | Выровнен ли `input`. |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )
```

Реализация `XXH64`().

**Результат:** Рассчитанный хэш.

**Форма вызова [`XXH64_endian_align`](../hash.lm2#L1665):**

```lm2
hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3673](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3673) · [xxhash.h:3682](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682) · [xxhash.h:3677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3677)


<a id="method-capi_6466829dba2afc95"></a>
## `XXH64_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `c.xxh_u64` | Хэш для завершения. |
| `ptr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u8_edb56fbeaa` | pointer на оставшийся ввод. |
| `len` | `size_t` | Оставшаяся длина по модулю 32. |
| `align` | `c.XXH_alignment` | Выровнен ли `ptr`. |

```c
XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )
```

Обрабатывает последние 0-31 byte `ptr.`.

На входе может остаться до 31 byte.
На этом заключительном этапе они будут обработаны, чтобы гарантировать, что все входные byte присутствуют в окончательном миксе.

**Результат:** Окончательный хеш

см.: XXH32_finalize().

**Форма вызова [`XXH64_finalize`](../hash.lm2#L2093):**

```lm2
hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3622](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3622) · [xxhash.h:3638](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)


<a id="method-capi_c6cd13b317a9dea6"></a>
## `XXH64_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@c.XXH64_state_t` | pointer на `XXH64_state_t`, выделенный с помощью `XXH64_createState`(). |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

Освобождает `XXH64_state_t`.

**Результат:** `XXH_OK`.

примечание: `statePtr` должен быть выделен с помощью XXH64_createState().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH64_freeState`](../hash.lm2#L2292):**

```lm2
hash\xxhash_modern\XXH64_freeState(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:933](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L933) · [xxhash.h:944](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)


<a id="method-capi_bb994af40cae9290"></a>
## `XXH64_hashFromCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_XXH64_canonical_t_7293e8857c` | `XXH64_canonical_t` для конвертации. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )
```

Преобразует `XXH64_canonical_t` в собственный `XXH64_hash_t`.

src не должен быть `NULL`.

**Результат:** Преобразованный хеш.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

**Форма вызова [`XXH64_hashFromCanonical`](../hash.lm2#L657):**

```lm2
hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:1035](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1035) · [xxhash.h:1047](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)


<a id="method-capi_7ed2d2c8ea97a947"></a>
## `XXH64_initAccs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@c.xxh_u64` | — |
| `seed` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )
```

Устанавливает начальное состояние аккумулятора для XXH64().

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH64_initAccs`](../hash.lm2#L2219):**

```lm2
hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3543](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3543) · [xxhash.h:3548](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)


<a id="method-capi_b2d79ba51ae27877"></a>
## `XXH64_mergeAccs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.lmx_text_hash_extra_xxhash_modern_readonly_xxh_u64_40217537e2` | — |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )
```

Объединяет дорожки аккумулятора для XXH64().

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u64`.

**Форма вызова [`XXH64_mergeAccs`](../hash.lm2#L770):**

```lm2
hash\xxhash_modern\XXH64_mergeAccs(input_acc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3595](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3595) · [xxhash.h:3600](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)


<a id="method-capi_e70bc7022925e138"></a>
## `XXH64_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH64_state_t_eadc7d48f4` | Структура состояния для сброса. |
| `seed` | `c.XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH64_hash_t seed )
```

Сбрасывает `XXH64_state_t`, чтобы начать новый хэш.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH64_update`().

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH64_reset`](../hash.lm2#L1047):**

```lm2
hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:956](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L956) · [xxhash.h:972](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)


<a id="method-capi_33d0039e2448633a"></a>
## `XXH64_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_XXH64_state_t_eadc7d48f4` | Структура состояния, которую необходимо обновить. |
| `input` | `c.lmx_text_hash_extra_xxhash_modern_XXH_NOESCAPE_readonly_void_b09fc0a443` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

Потребляет блок от `input` до `XXH64_state_t`.

statePtr не должен быть `NULL`.

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

**Форма вызова [`XXH64_update`](../hash.lm2#L1063):**

```lm2
hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:974](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L974) · [xxhash.h:995](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)


<a id="method-capi_fc3a42549028395c"></a>
## `XXH_mult32to64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.xxh_u64` | , y Числа, которые нужно умножить |
| `y` | `c.xxh_u64` | Перемножаемые числа: argument 2 исходной группы `x, y`. |

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64 ( xxh_u64 x , xxh_u64 y )
```

Вычисляет длинное умножение 32 на 64-bit.

Реализовано в виде макроса.

Обертывает `__emulu` на MSVC x86, потому что он имеет тенденцию вызывать `__allmul`, когда в этом нет необходимости (но в любом случае это не обязательно, речь идет об инструкциях 7 для выполнения умножения 64x64...). Поскольку мы знаем, что _always_ выдаст `MULL`, мы используем его вместо обычного method.

Если вы компилируете для таких платформ, как Thumb-1, и у вас нет лучшего варианта, вы также можете написать здесь свою собственную длинную процедуру умножения.

**Результат:** 64-битовое произведение младших bit 32 `x` и `y.`

**Форма вызова [`XXH_mult32to64`](../hash.lm2#L829):**

```lm2
hash\xxhash_modern\XXH_mult32to64(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4433](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4433) · [xxhash.h:4450](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450) · [xxhash.h:4446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4446)


<a id="method-capi_afa73e02fa14ab14"></a>
## `XXH_mult32to64_add64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lhs` | `c.xxh_u64` | — |
| `rhs` | `c.xxh_u64` | — |
| `acc` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64_add64 ( xxh_u64 lhs , xxh_u64 rhs , xxh_u64 acc )
```

В XXH3_scalarRound(), GCC  и Clang есть аналогичная проблема с кодогенерацией, когда они выдают лишнюю mask и полное умножение-сложение 64-bit (MADD X-форма).

Хотя это может показаться не таким уж большим, поскольку AArch64 представляет собой 64-битную архитектуру, только большие проекты Cortex имеют полный 64-битный множитель.

На маленьких ядрах используется меньший множитель 32, а полные множители 64 расширяются до 2-3  в микрокоде. Это имеет серьезный штраф в виде циклов задержки до 4 и циклов остановки 2 в конвейере умножения.

К счастью, AArch64 по-прежнему предоставляет длинное сложение умножения 32 (UMADDL), которое не имеет этого недостатка и автоматически выполняет mask.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_mult32to64_add64`](../hash.lm2#L816):**

```lm2
hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:6012](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6012) · [xxhash.h:6027](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)


<a id="method-capi_07fa92b2f3cf2af4"></a>
## `XXH_readBE32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readBE32`](../hash.lm2#L717):**

```lm2
hash\xxhash_modern\XXH_readBE32(input_memPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:2871](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f5aee7c7a1cd1de"></a>
## `XXH_readBE64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readBE64`](../hash.lm2#L732):**

```lm2
hash\xxhash_modern\XXH_readBE64(input_memPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3436](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e1ac1ea1e2590ef"></a>
## `XXH_readLE32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

Это идеально подходит для старых compiler, которые не встраивают memcpy.

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readLE32`](../hash.lm2#L723):**

```lm2
hash\xxhash_modern\XXH_readLE32(input_memPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:2855](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2855) · [xxhash.h:2862](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)


<a id="method-capi_804afe076de25b07"></a>
## `XXH_readLE32_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |
| `align` | `c.XXH_alignment` | — |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readLE32_align`](../hash.lm2#L1475):**

```lm2
hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:2893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe72815877933aa8"></a>
## `XXH_readLE64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readLE64`](../hash.lm2#L738):**

```lm2
hash\xxhash_modern\XXH_readLE64(input_memPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3420](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3420) · [xxhash.h:3423](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)


<a id="method-capi_2f93d7b29162ead5"></a>
## `XXH_readLE64_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |
| `align` | `c.XXH_alignment` | — |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readLE64_align`](../hash.lm2#L1486):**

```lm2
hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:3462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15cbd2784a41bcd1"></a>
## `XXH_vec_loadu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `c.lmx_text_hash_extra_xxhash_modern_readonly_void_bd66b0370e` | — |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )
```

Выполняет невыровненную векторную загрузку и меняет местами ее byte с прямым порядком byte.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_loadu`](../hash.lm2#L748):**

```lm2
hash\xxhash_modern\XXH_vec_loadu(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4318](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4318) · [xxhash.h:4321](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)


<a id="method-capi_cc39d506f9a17030"></a>
## `XXH_vec_mule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.xxh_u32x4` | — |
| `b` | `c.xxh_u32x4` | — |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mule ( xxh_u32x4 a , xxh_u32x4 b )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_mule`](../hash.lm2#L793):**

```lm2
hash\xxhash_modern\XXH_vec_mule(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4355](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd9e7909556c6d06"></a>
## `XXH_vec_mulo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.xxh_u32x4` | — |
| `b` | `c.xxh_u32x4` | — |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )
```

Адаптировано из https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_mulo`](../hash.lm2#L800):**

```lm2
hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4348](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4348) · [xxhash.h:4349](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)


<a id="method-capi_707a0b2461c70f17"></a>
## `XXH_vec_revb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `c.xxh_u64x2` | — |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )
```

Полифилл для POWER9() из vec_revb().

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_revb`](../hash.lm2#L840):**

```lm2
hash\xxhash_modern\XXH_vec_revb(input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4306](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4306) · [xxhash.h:4309](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)


<a id="method-capi_040781edb2982009"></a>
## `XXH_versionNumber`

### Аргументы

Без аргументов.

```c
XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )
```

Получает версию xxHash.

Это особенно полезно, когда xxHash компилируется как общая библиотека, поскольку возвращаемое значение поступает из библиотеки, а не из файла заголовка.

**Результат:** `XXH_VERSION_NUMBER` вызываемой библиотеки.

**Форма вызова [`XXH_versionNumber`](../hash.lm2#L2230):**

```lm2
hash\xxhash_modern\XXH_versionNumber()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [xxhash.h:555](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L555) · [xxhash.h:563](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)


<a id="method-capi_6dd2b3652beba0d0"></a>
## `XXH_vld1q_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `c.lmx_text_hash_extra_xxhash_modern_void_const_e6a0983c88` | — |

```c
XXH_FORCE_INLINE uint64x2_t XXH_vld1q_u64 ( void const * ptr )
```

`vld1q_u64`, но быстрее и безопаснее для alignment.

В AArch64 невыровненный доступ всегда безопасен, но в ARMv7-a это только
*условно* безопасно (`vld1` имеет bit alignment, такой как `movdq[ua]` в x86).

GCC для AArch64 рассматривает `vld1q_u8` как встроенную функцию, а не как загрузку, поэтому запрещает оптимизацию загрузки и хранения. Поэтому используется прямое разыменование.

В противном случае `vld1q_u8` используется с `vreinterpretq_u8_u64` для безопасной невыровненной нагрузки.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vld1q_u64`](../hash.lm2#L781):**

```lm2
hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4134](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4134) · [xxhash.h:4148](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)


<a id="method-capi_0c78c5dff01fe1c6"></a>
## `XXH_vmlal_high_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.uint64x2_t` | — |
| `lhs` | `c.uint32x4_t` | — |
| `rhs` | `c.uint32x4_t` | — |

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_high_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

XXH_vmlal_low_u32 Предположим, что compiler преобразует это в vmlal_high_u32 на aarch64.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vmlal_high_u32`](../hash.lm2#L2067):**

```lm2
hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4188](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4188) · [xxhash.h:4176](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)


<a id="method-capi_d326d9fed76989a1"></a>
## `XXH_vmlal_low_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `c.uint64x2_t` | — |
| `lhs` | `c.uint32x4_t` | — |
| `rhs` | `c.uint32x4_t` | — |

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_low_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

`vmlal_u32` на нижней и старшей половинах вектора.

Это обходной путь для AArch64 GCC < 11 , который реализовал arm_neon.h с помощью встроенной сборки и поэтому не мог объединить `vget_{low, high}_u32` с `vmlal_u32`.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vmlal_low_u32`](../hash.lm2#L2075):**

```lm2
hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4159](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4159) · [xxhash.h:4169](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)


<a id="method-capi_ae623d17919ef79c"></a>
## `XXH_writeLE64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | — |
| `v64` | `c.xxh_u64` | — |

```c
XXH_FORCE_INLINE void XXH_writeLE64 ( void * dst , xxh_u64 v64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH_writeLE64`](../hash.lm2#L2128):**

```lm2
hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4987](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_158afc6641faedb2"></a>
## `XXH_xorshift64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v64` | `c.xxh_u64` | — |
| `shift` | `int` | — |

```c
XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )
```

Кажется, по какой-то причине код на GCC получается немного лучше.

**Native result:** `XXH_FORCE_INLINE XXH_CONSTF xxh_u64`.

**Форма вызова [`XXH_xorshift64`](../hash.lm2#L2106):**

```lm2
hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xxhash.h:4617](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4617) · [xxhash.h:4618](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)
